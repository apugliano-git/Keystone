"""Observe a fresh running synthetic lab from the first reserve until committed Gold."""
from datetime import datetime, timezone
import argparse
import json
from pathlib import Path
import time
from urllib.request import Request, urlopen

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("port", type=int)
parser.add_argument("output", type=Path)
args = parser.parse_args()
base = f"http://127.0.0.1:{args.port}"
evidence = {"start_utc": datetime.now(timezone.utc).isoformat(), "operations": [], "samples": []}
start = time.monotonic()
wall = time.time()


def read(path, action=None, actor=None):
    body = json.dumps({"action": action, "actor": actor}).encode() if action else None
    headers = {"Origin": base, "Content-Type": "application/json", "X-Keystone-Read": "1"}
    with urlopen(Request(base + path, body, headers), timeout=20) as response:
        return json.load(response)


def persist():
    args.output.write_text(json.dumps(evidence, indent=2) + "\n")


for action, actor, status in (("reserve", "A", 200), ("reserve", "B", 409),
                             ("release", "B", 403), ("release", "A", 200)):
    result = read("/lab/operation", action, actor)
    evidence["operations"].append({"action": action, **result})
    persist()
    assert result.get("status") == status, result
    if status == 409:
        assert result["code"] == "INSUFFICIENT_AVAILABILITY"

while time.monotonic() - start < 900:
    metrics = read("/lab/metrics")
    sample = {"elapsed_s": round(time.monotonic() - start, 2), "wall_s": round(time.time() - wall, 2),
              "state": metrics["state"], "bronze": metrics.get("bronze_records"),
              "silver": metrics.get("accepted_events"), "version": metrics.get("table_version")}
    evidence["samples"].append(sample)
    persist()
    print(sample, flush=True)
    if metrics["state"] == "finalized":
        assert metrics["totals"] == dict(created_count=1, rejected_count=1, released_count=1,
                                         confirmed_count=0, expired_count=0, attempt_count=2)
        assert max(sample["elapsed_s"], sample["wall_s"]) <= 900
        evidence["final"] = metrics
        persist()
        break
    if metrics["state"] in ("error", "unknown", "timeout", "unavailable"):
        raise RuntimeError(metrics["message"])
    time.sleep(15)
else:
    raise SystemExit("Observation deadline elapsed")
