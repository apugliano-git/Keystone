"""Run existing Nexa functions against a disposable broker; export safe snapshots."""
from contextlib import ExitStack
from datetime import datetime, timezone
import json
from pathlib import Path
import sys
import time

from delta.tables import DeltaTable
from pyspark.sql import SparkSession
from pyspark.sql.functions import col
from bronze_ingest import to_bronze
from silver_ingest import SILVER_COLUMNS, _validation_schema, start_event_silver_query
from window_metrics import _resolve_starting_version, start_window_metrics_query
from gold_report import read_report

SHARED = Path("/bridge")
ROOT = "/tmp/keystone-nexa"


def save(name, data):
    path = SHARED / name
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(data, default=str))
    temporary.replace(path)


def main():
    spark = (SparkSession.builder.appName("keystone-nexa")
             .config("spark.sql.session.timeZone", "UTC")
             .config("spark.sql.shuffle.partitions", "2").getOrCreate())
    spark.sparkContext.setLogLevel("ERROR")
    with ExitStack() as stack:
        stack.callback(spark.stop)
        bronze, silver, quarantine, windows = [ROOT + "/" + s for s in ("bronze", "silver", "quarantine", "windows")]
        kafka = (spark.readStream.format("kafka").option("kafka.bootstrap.servers", sys.argv[1])
                 .option("subscribe", "reservation.events.v1").option("startingOffsets", "earliest").load())
        source = to_bronze(kafka)
        spark.createDataFrame([], source.schema).write.format("delta").save(bronze)
        spark.createDataFrame([], _validation_schema()).select(*SILVER_COLUMNS).write.format("delta").save(silver)
        boundary = _resolve_starting_version(spark, silver, ROOT + "/checkpoint/windows")
        bq = (source.writeStream.format("delta").option("checkpointLocation", ROOT + "/checkpoint/bronze").start(bronze))
        stack.callback(bq.stop)
        sq = start_event_silver_query(spark, bronze, silver, quarantine, ROOT + "/checkpoint/silver")
        stack.callback(sq.stop)
        save("ready.json", {"starting_version": boundary})
        mq = start_window_metrics_query(spark, silver, windows, ROOT + "/checkpoint/windows")
        stack.callback(mq.stop)
        while True:
            for query in (bq, sq, mq):
                if query.exception():
                    raise RuntimeError("Nexa streaming query failed")
            target_file = SHARED / "target.json"
            if target_file.exists():
                resource = json.loads(target_file.read_text())["resource_id"]
                accepted = spark.read.format("delta").load(silver).filter(col("resourceId") == resource)
                events = [row.asDict() for row in accepted.select("eventId", "eventType", "topic", "partition", "offset").collect()]
                rows, version, commit = [], None, None
                if DeltaTable.isDeltaTable(spark, windows):
                    table = DeltaTable.forPath(spark, windows)
                    head = table.history(1).select("version", "timestamp").first()
                    version, commit = head.version, str(head.timestamp)
                    # Use the existing report's business rule, without reimplementing it.
                    rows = [row.asDict() for row in read_report(spark, windows).filter(col("resource_id") == resource).collect()]
                    if table.history(1).select("version").first().version != version:
                        continue
                raw_count = spark.read.format("delta").load(bronze).filter(col("key") == resource).count()
                save("metrics.json", {"resource_id": resource, "observed_at": datetime.now(timezone.utc).isoformat(),
                     "bronze_records": raw_count, "accepted_events": events, "rows": rows,
                     "table_version": version, "table_commit_time": commit,
                     "starting_version": boundary})
            time.sleep(5)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        save("error.json", {"error": "Nexa verification failed; inspect the private local log."})
        raise
