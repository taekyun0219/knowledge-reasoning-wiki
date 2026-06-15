from __future__ import annotations

import json
import threading
import unittest
from pathlib import Path
from urllib.request import Request, urlopen

from krwiki.server import WikiHTTPServer


ROOT = Path(__file__).resolve().parents[1]


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.server = WikiHTTPServer(("127.0.0.1", 0), ROOT)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls) -> None:
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)

    def get_json(self, path: str) -> dict:
        with urlopen(self.base_url + path, timeout=5) as response:
            return json.load(response)

    def test_status(self) -> None:
        status = self.get_json("/api/status")
        self.assertEqual(status["page_count"], 78)
        self.assertTrue(status["validation_ok"])

    def test_ask(self) -> None:
        request = Request(
            self.base_url + "/api/ask",
            data=json.dumps({"question": "KGQA"}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urlopen(request, timeout=5) as response:
            result = json.load(response)
        self.assertTrue(result["evidence"])
        self.assertIn(result["mode"], {"local-grounded", "openai-responses"})


if __name__ == "__main__":
    unittest.main()
