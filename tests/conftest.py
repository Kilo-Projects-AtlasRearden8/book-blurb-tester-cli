"""Shared fixtures: a mock OpenAI-compatible chat/completions server."""

from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import pytest

from blurb_tester.client import OpenAICompatibleClient


class MockHandler(BaseHTTPRequestHandler):
    status = 200
    last_payload: dict | None = None

    def do_POST(self) -> None:
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length)
        try:
            MockHandler.last_payload = json.loads(raw)
        except json.JSONDecodeError:
            MockHandler.last_payload = None

        if self.status != 200:
            body = b'{"error": "mock failure"}'
            self.send_response(self.status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return

        payload = MockHandler.last_payload or {}
        messages = payload.get("messages", [])
        last_user = ""
        for message in reversed(messages):
            if message.get("role") == "user":
                last_user = message.get("content", "")
                break
        response = {
            "model": payload.get("model", "mock"),
            "choices": [
                {
                    "index": 0,
                    "message": {
                        "role": "assistant",
                        "content": f"[mock blurb for: {last_user[:40]}]",
                    },
                    "finish_reason": "stop",
                }
            ],
        }
        body = json.dumps(response).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args) -> None:  # noqa: A002
        pass


def _start_server() -> ThreadingHTTPServer:
    server = ThreadingHTTPServer(("127.0.0.1", 0), MockHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


@pytest.fixture
def endpoint_url():
    MockHandler.status = 200
    MockHandler.last_payload = None
    server = _start_server()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()


@pytest.fixture
def error_endpoint_url():
    MockHandler.status = 500
    MockHandler.last_payload = None
    server = _start_server()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()


@pytest.fixture
def client(endpoint_url):
    return OpenAICompatibleClient(base_url=endpoint_url, model="mock-model", timeout=10.0)
