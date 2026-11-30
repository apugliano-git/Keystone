from functools import partial
import http.client
from http.server import HTTPServer
import json
import threading
import unittest
from unittest.mock import Mock

from live import Handler


class HTTPTests(unittest.TestCase):
    def setUp(self):
        self.lab = Mock(resource="synthetic-resource", uncertain=True)
        self.server = HTTPServer(("127.0.0.1", 0), partial(Handler, lab=self.lab))
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        self.authority = f"127.0.0.1:{self.server.server_port}"

    def tearDown(self):
        self.server.shutdown()
        self.thread.join()
        self.server.server_close()

    def request(self, method, path, body=None, headers=None):
        connection = http.client.HTTPConnection(self.authority)
        connection.request(method, path, body, headers or {})
        response = connection.getresponse()
        status, data = response.status, response.read()
        connection.close()
        return status, data

    def test_capability_is_read_only_and_requires_same_host_and_custom_header(self):
        self.assertEqual(self.request("GET", "/lab/state")[0], 403)
        self.assertEqual(self.request("GET", "/lab/state", headers={"Host": "other", "X-Keystone-Read": "1"})[0], 403)
        status, body = self.request("GET", "/lab/state", headers={"X-Keystone-Read": "1"})
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body), {"live": True, "resource_id": "synthetic-resource", "uncertain": True})
        self.lab.operate.assert_not_called()
        self.lab.metrics.assert_not_called()

    def test_cross_origin_and_invalid_actions_cannot_reach_services(self):
        headers = {"Origin": "https://example.invalid", "Content-Type": "application/json"}
        self.assertEqual(self.request("POST", "/lab/operation", '{"action":"reserve","actor":"A"}', headers)[0], 403)
        headers["Origin"] = f"http://{self.authority}"
        self.assertEqual(self.request("POST", "/lab/operation", '{"action":"delete","actor":"A"}', headers)[0], 400)
        self.lab.operate.assert_not_called()

    def test_root_serves_portfolio_home(self):
        status, body = self.request("GET", "/")
        self.assertEqual(status, 200)
        self.assertIn(b'<h2 id="cases-title">', body)

    def test_invalid_metrics_are_reported_as_error(self):
        self.lab.metrics.side_effect = TypeError("bad snapshot")
        status, body = self.request("GET", "/lab/metrics", headers={"X-Keystone-Read": "1"})
        self.assertEqual(status, 200)
        self.assertEqual(json.loads(body)["state"], "error")
