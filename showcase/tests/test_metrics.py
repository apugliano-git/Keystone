import unittest
from datetime import datetime, timezone, timedelta
from metrics import summarize_metrics


class MetricsTests(unittest.TestCase):
    def snapshot(self):
        fields = ("created_count", "rejected_count", "released_count", "confirmed_count", "expired_count", "attempt_count")
        return {"resource_id": "target", "observed_at": datetime.now(timezone.utc).isoformat(),
                "accepted_events": [{"eventType": kind} for kind in ("RESERVATION_HOLD_CREATED", "RESERVATION_REJECTED", "RESERVATION_RELEASED")],
                "rows": [dict(zip(fields, (1, 1, 1, 0, 0, 2)))], "bronze_records": 4,
                "table_version": 3, "table_commit_time": "now"}

    def test_empty_and_wrong_resource_are_incomplete(self):
        self.assertEqual(summarize_metrics(None, "target")["state"], "pending")
        self.assertEqual(summarize_metrics(self.snapshot(), "other")["state"], "pending")

    def test_committed_counts_match_without_counting_bronze_duplicates(self):
        result = summarize_metrics(self.snapshot(), "target")
        self.assertEqual(result["state"], "finalized")
        self.assertEqual(result["totals"]["attempt_count"], 2)

    def test_observed_empty_resource_differs_from_a_missing_snapshot(self):
        snapshot = dict(self.snapshot(), accepted_events=[], rows=[], bronze_records=0)
        self.assertEqual(summarize_metrics(snapshot, "target")["state"], "empty")
        self.assertEqual(summarize_metrics(snapshot, "target", {"created_count": 1})["state"], "pending")

    def test_partial_windows_do_not_pass(self):
        data = self.snapshot()
        data["rows"][0]["released_count"] = 0
        self.assertEqual(summarize_metrics(data, "target")["state"], "pending")

    def test_new_action_invalidates_old_finalized_snapshot(self):
        expected = dict(created_count=2, rejected_count=1, released_count=1,
                        confirmed_count=0, expired_count=0, attempt_count=3)
        self.assertEqual(summarize_metrics(self.snapshot(), "target", expected)["state"], "pending")

    def test_stale_snapshot_does_not_pass(self):
        data = self.snapshot()
        data["observed_at"] = (datetime.now(timezone.utc) - timedelta(minutes=5)).isoformat()
        self.assertEqual(summarize_metrics(data, "target")["state"], "stale")

    def test_absent_windows_are_not_zero_filled(self):
        data = self.snapshot()
        data["rows"] = []
        self.assertIsNone(summarize_metrics(data, "target")["totals"])


if __name__ == "__main__":
    unittest.main()
