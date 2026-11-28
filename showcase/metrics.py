"""Bounded projection of the local bridge snapshot; no inferred final metrics."""
from datetime import datetime, timezone


def summarize_metrics(snapshot, resource, expected=None):
    waiting = {"state": "pending", "message": "Waiting for committed Nexa results."}
    if not snapshot or snapshot.get("resource_id") != resource:
        return waiting
    observed = datetime.fromisoformat(snapshot["observed_at"])
    if (datetime.now(timezone.utc) - observed).total_seconds() > 60:
        return {"state": "stale", "message": "Nexa has not refreshed this snapshot recently."}
    events = snapshot["accepted_events"]
    rows = snapshot["rows"]
    if not events and not rows and snapshot["bronze_records"] == 0 and not any((expected or {}).values()):
        return {"state": "empty", "message": "Nexa observed this resource with no events or windows yet."}
    totals = {}
    for field in ("created_count", "rejected_count", "released_count", "confirmed_count", "expired_count", "attempt_count"):
        counts = [row[field] for row in rows]
        if any(type(n) is not int or n < 0 for n in counts):
            raise ValueError("Invalid metric count")
        totals[field] = sum(counts)
    accepted_types = [event["eventType"] for event in events]
    mapping = {"RESERVATION_HOLD_CREATED": "created_count", "RESERVATION_REJECTED": "rejected_count",
               "RESERVATION_RELEASED": "released_count", "RESERVATION_CONFIRMED": "confirmed_count",
               "RESERVATION_EXPIRED": "expired_count"}
    complete = bool(events and rows) and all(totals[field] == accepted_types.count(kind) for kind, field in mapping.items())
    if expected is not None:
        complete = complete and all(totals[key] == value for key, value in expected.items())
    return {"state": "finalized" if complete else "pending",
            "message": "Committed windows match the accepted events." if complete else "Events are arriving; target windows are not all finalized.",
            "bronze_records": snapshot["bronze_records"], "accepted_events": len(events),
            "rows": rows, "totals": totals if rows else None,
            "table_version": snapshot["table_version"], "table_commit_time": snapshot["table_commit_time"],
            "observed_at": snapshot["observed_at"]}
