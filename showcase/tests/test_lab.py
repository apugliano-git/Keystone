import time
import unittest
from unittest.mock import patch
from live import Lab


class LabTests(unittest.TestCase):
    def lab(self):
        lab = Lab.__new__(Lab)
        lab.cypher, lab.ratchet = 1, 2
        lab.secret = "synthetic"
        lab.users = {"A": {}}
        lab.tokens = {}
        lab.resource = "resource"
        lab.hold = None
        lab.uncertain = False
        lab.bridge = object()
        lab.started_at = time.monotonic()
        lab.expected = dict(created_count=0, rejected_count=0, released_count=0,
                            expired_count=0, confirmed_count=0, attempt_count=0)
        return lab

    def test_malformed_success_does_not_permit_retry(self):
        for response in (None, [], {}):
            with self.subTest(response=response):
                lab = self.lab()
                with patch("live.request", side_effect=[(200, {"access_token": "test", "expires_in": 900}), (200, response)]):
                    self.assertTrue(lab.operate("reserve", "A")["uncertain"])
                    self.assertTrue(lab.uncertain)
                    self.assertTrue(lab.operate("reserve", "A")["uncertain"])

    def test_malformed_error_code_does_not_hide_unknown_result(self):
        lab = self.lab()
        with patch("live.request", side_effect=[(200, {"access_token": "test", "expires_in": 900}), (500, {"code": []})]):
            self.assertTrue(lab.operate("reserve", "A")["uncertain"])
        self.assertTrue(lab.uncertain)

    def test_reuses_token_and_renews_before_expiry(self):
        lab = self.lab()
        with patch("live.time.monotonic", return_value=100):
            with patch("live.request", return_value=(200, {"access_token": "one", "expires_in": 900})) as login:
                lab.authenticate("A")
                lab.authenticate("A")
                self.assertEqual(login.call_count, 1)
        with patch("live.time.monotonic", return_value=701):
            with patch("live.request", return_value=(200, {"access_token": "two", "expires_in": 900})) as login:
                self.assertEqual(lab.authenticate("A")[1]["access_token"], "two")
                self.assertEqual(login.call_count, 1)

    def test_wall_clock_advance_after_suspend_expires_cache(self):
        lab = self.lab()
        with patch("live.time.monotonic", return_value=100), patch("live.time.time", return_value=1000):
            with patch("live.request", return_value=(200, {"access_token": "before", "expires_in": 900})):
                lab.authenticate("A")
        with patch("live.time.monotonic", return_value=101), patch("live.time.time", return_value=2000):
            with patch("live.request", return_value=(200, {"access_token": "after", "expires_in": 900})) as login:
                self.assertEqual(lab.authenticate("A")[1]["access_token"], "after")
                self.assertEqual(login.call_count, 1)

    def test_does_not_cache_invalid_authentication(self):
        for payload in (None, {}, {"access_token": "one", "expires_in": True}):
            lab = self.lab()
            with patch("live.request", return_value=(200, payload)):
                with self.assertRaises(ValueError):
                    lab.authenticate("A")
            self.assertEqual(lab.tokens, {})

    def test_budget_exhaustion_is_terminal_incomplete(self):
        lab = self.lab()
        lab.started_at -= 901
        self.assertEqual(lab.metrics()["state"], "timeout")

    def test_successful_creation_is_expected_in_gold(self):
        lab = self.lab()
        with patch("live.request", side_effect=[(200, {"access_token": "test", "expires_in": 900}), (200, {"holdId": "00000000-0000-4000-8000-000000000001"})]):
            self.assertEqual(lab.operate("reserve", "A")["status"], 200)
        self.assertEqual(lab.expected["created_count"], 1)
        self.assertEqual(lab.expected["attempt_count"], 1)

    def test_rejected_cached_token_is_renewed_on_next_explicit_action(self):
        lab = self.lab()
        with patch("live.request", side_effect=[
            (200, {"access_token": "old", "expires_in": 900}), (401, {}),
            (200, {"access_token": "new", "expires_in": 900}),
            (200, {"holdId": "00000000-0000-4000-8000-000000000001"}),
        ]):
            self.assertEqual(lab.operate("reserve", "A")["status"], 401)
            self.assertNotIn("A", lab.tokens)
            self.assertEqual(lab.operate("reserve", "A")["status"], 200)

    def test_authentication_transport_failure_does_not_send_reservation(self):
        lab = self.lab()
        with patch("live.request", side_effect=OSError("offline")) as request:
            result = lab.operate("reserve", "A")
        self.assertEqual(result["service"], "Cypher")
        self.assertFalse(lab.uncertain)
        self.assertEqual(request.call_count, 1)

    def test_transport_failure_blocks_target_until_fresh_resource(self):
        lab = self.lab()
        with patch("live.request", side_effect=[(200, {"access_token": "test", "expires_in": 900}), OSError("offline")]) as request:
            self.assertTrue(lab.operate("reserve", "A")["uncertain"])
            self.assertTrue(lab.operate("release", "B")["uncertain"])
            self.assertEqual(request.call_count, 2)
        lab.bridge = None
        with patch("live.request", return_value=(200, {"id": "00000000-0000-4000-8000-000000000002"})):
            self.assertTrue(lab.operate("reset", "A")["ready"])
        self.assertFalse(lab.uncertain)
        self.assertEqual(lab.expected["attempt_count"], 0)

    def test_operation_does_not_restart_resource_observation_budget(self):
        lab = self.lab()
        started_at = lab.started_at
        with patch("live.time.monotonic", return_value=started_at + 800), patch("live.request", side_effect=[
            (200, {"access_token": "test", "expires_in": 900}), (409, {"code": "INSUFFICIENT_AVAILABILITY"}),
        ]):
            lab.operate("reserve", "A")
        self.assertEqual(lab.started_at, started_at)

    def test_invalid_hold_identifier_has_unknown_outcome(self):
        lab = self.lab()
        with patch("live.request", side_effect=[(200, {"access_token": "test", "expires_in": 900}), (200, {"holdId": []})]):
            self.assertTrue(lab.operate("reserve", "A")["uncertain"])

    def test_reorder_and_repeated_release_preserve_current_hold(self):
        lab = self.lab()
        with patch("live.request") as request:
            self.assertIn("No hold", lab.operate("release", "B")["message"])
            request.assert_not_called()
        hold = "00000000-0000-4000-8000-000000000001"
        with patch("live.request", side_effect=[
            (200, {"access_token": "test", "expires_in": 900}), (200, {"holdId": hold}),
            (409, {"code": "INSUFFICIENT_AVAILABILITY"}), (403, {}), (200, {}),
        ]):
            self.assertEqual(lab.operate("reserve", "A")["status"], 200)
            self.assertEqual(lab.operate("reserve", "A")["status"], 409)
            self.assertEqual(lab.hold, hold)
            self.assertEqual(lab.operate("release", "A")["status"], 403)
            self.assertEqual(lab.hold, hold)
            self.assertEqual(lab.operate("release", "A")["status"], 200)
        self.assertIsNone(lab.hold)
        self.assertIn("No hold", lab.operate("release", "A")["message"])
        self.assertEqual(lab.expected["released_count"], 1)
