"""mcp_call.py must follow the SellerSprite MCP v2 handshake (no network, no key)."""

import json
import os
import subprocess
import sys
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "SKILLS/skills/sellersprite-amazon-research/scripts/mcp_call.py"


class FakeServer(BaseHTTPRequestHandler):
    seen: list = []

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        method = body["method"]
        session = self.headers.get("Mcp-Session-Id")
        type(self).seen.append((method, session, body.get("params")))
        if self.headers.get("secret-key") != "good":
            return self._send(401, {"error": {"message": "INVALID_SECRET"}})
        if method == "initialize":
            return self._send(200, {"id": body["id"], "result": {"serverInfo": {"name": "fake"}}}, session="s1")
        if session != "s1":
            return self._send(400, {"error": {"message": "missing session"}})
        if method == "notifications/initialized":
            return self._send(202, {})
        payload = {"items": [1], "billing": {"chargedUnits": 1, "remainingUnits": 9}}
        msg = {"id": body["id"], "result": {"isError": False, "structuredContent": payload}}
        self._send(200, msg, sse=True)

    def _send(self, code, obj, session=None, sse=False):
        raw = json.dumps(obj)
        raw = f"event: message\ndata: {raw}\n\n" if sse else raw
        self.send_response(code)
        if session:
            self.send_header("Mcp-Session-Id", session)
        self.end_headers()
        self.wfile.write(raw.encode())

    def log_message(self, *args):
        pass


@pytest.fixture
def server():
    FakeServer.seen = []
    httpd = HTTPServer(("127.0.0.1", 0), FakeServer)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{httpd.server_port}/v2/mcp"
    httpd.shutdown()
    httpd.server_close()


def run(url, key):
    env = {**os.environ, "SELLERSPRITE_MCP_URL": url, "SELLERSPRITE_SECRET_KEY": key, "PYTHONUTF8": "1"}
    return subprocess.run(
        [sys.executable, str(SCRIPT), "keyword_trend", '{"marketplace": "US"}'],
        capture_output=True, text=True, encoding="utf-8", env=env, timeout=30,
    )


def test_handshake_runs_before_the_tool_call_and_billing_is_reported(server):
    result = run(server, "good")
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["items"] == [1]
    assert "剩餘 9" in result.stderr
    assert [(m, s) for m, s, _ in FakeServer.seen] == [
        ("initialize", None), ("notifications/initialized", "s1"), ("tools/call", "s1"),
    ]


def test_rejected_key_gives_a_readable_error(server):
    result = run(server, "bad")
    assert result.returncode != 0
    assert "HTTP 401" in result.stderr and "INVALID_SECRET" in result.stderr
    assert "Traceback" not in result.stderr


def test_missing_key_stops_before_any_request(server):
    result = run(server, "")
    assert result.returncode != 0
    assert FakeServer.seen == []
