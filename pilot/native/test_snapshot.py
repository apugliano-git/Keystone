import unittest

from snapshot import summarize_snapshot


class SummarizeSnapshotTests(unittest.TestCase):
    def test_summarizes_counts_and_rejection_rate(self):
        self.assertEqual(
            summarize_snapshot({"schemaVersion": 1, "synthetic": True, "created": 4, "rejected": 1}),
            {"observedAttempts": 5, "rejectionRate": 0.2},
        )

    def test_zero_attempts_has_no_rate(self):
        self.assertEqual(
            summarize_snapshot({"schemaVersion": 1, "synthetic": True, "created": 0, "rejected": 0}),
            {"observedAttempts": 0, "rejectionRate": None},
        )

    def test_all_attempts_rejected(self):
        self.assertEqual(
            summarize_snapshot({"schemaVersion": 1, "synthetic": True, "created": 0, "rejected": 3}),
            {"observedAttempts": 3, "rejectionRate": 1.0},
        )

    def test_ignores_additional_fields_without_mutation(self):
        snapshot = {"schemaVersion": 1, "synthetic": True, "created": 2, "rejected": 1, "note": "pilot"}
        original = snapshot.copy()
        summarize_snapshot(snapshot)
        self.assertEqual(snapshot, original)

    def test_rejects_missing_fields(self):
        for snapshot in (
            {"synthetic": True, "created": 1, "rejected": 0},
            {"schemaVersion": 1, "created": 1, "rejected": 0},
            {"schemaVersion": 1, "synthetic": True, "rejected": 0},
            {"schemaVersion": 1, "synthetic": True, "created": 1},
        ):
            with self.subTest(snapshot=snapshot), self.assertRaises(ValueError):
                summarize_snapshot(snapshot)

    def test_rejects_string_schema_version(self):
        with self.assertRaises(ValueError):
            summarize_snapshot({"schemaVersion": "1", "synthetic": True, "created": 4, "rejected": 1})

    def test_rejects_invalid_version_marker_and_counts(self):
        invalid = (
            {"schemaVersion": True, "synthetic": True, "created": 0, "rejected": 0},
            {"schemaVersion": 2, "synthetic": True, "created": 0, "rejected": 0},
            {"schemaVersion": 1, "synthetic": 1, "created": 0, "rejected": 0},
            {"schemaVersion": 1, "synthetic": False, "created": 0, "rejected": 0},
            {"schemaVersion": 1, "synthetic": True, "created": True, "rejected": 0},
            {"schemaVersion": 1, "synthetic": True, "created": 0, "rejected": False},
            {"schemaVersion": 1, "synthetic": True, "created": -1, "rejected": 0},
            {"schemaVersion": 1, "synthetic": True, "created": 0, "rejected": -1},
            {"schemaVersion": 1, "synthetic": True, "created": 1.0, "rejected": 0},
            {"schemaVersion": 1, "synthetic": True, "created": "1", "rejected": 0},
        )
        for snapshot in invalid:
            with self.subTest(snapshot=snapshot), self.assertRaises(ValueError):
                summarize_snapshot(snapshot)

    def test_rejects_non_dictionary_input(self):
        for snapshot in (None, [], "snapshot"):
            with self.subTest(snapshot=snapshot), self.assertRaises(ValueError):
                summarize_snapshot(snapshot)


if __name__ == "__main__":
    unittest.main()
