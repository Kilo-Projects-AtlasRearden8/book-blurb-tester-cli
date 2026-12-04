"""Tests for the OpenAI-compatible client (mock endpoint, no keys)."""

import pytest

from conftest import MockHandler

from blurb_tester.client import BlurbClientError, ChatMessage, OpenAICompatibleClient


def test_chat_returns_assistant_content(client):
    text = client.chat([ChatMessage("user", "Write a blurb about AI gardening")], temperature=0.7)
    assert text == "[mock blurb for: Write a blurb about AI gardening]"


def test_chat_sends_model_messages_temperature(client):
    client.chat(
        [ChatMessage("system", "be brief"), ChatMessage("user", "Write a blurb")],
        temperature=0.9,
    )
    payload = MockHandler.last_payload
    assert payload is not None
    assert payload["model"] == "mock-model"
    assert payload["stream"] is False
    assert payload["temperature"] == 0.9
    assert payload["messages"] == [
        {"role": "system", "content": "be brief"},
        {"role": "user", "content": "Write a blurb"},
    ]


def test_chat_raises_on_http_error(error_endpoint_url):
    client = OpenAICompatibleClient(base_url=error_endpoint_url, model="mock-model", timeout=10.0)
    with pytest.raises(BlurbClientError, match="HTTP 500"):
        client.chat([ChatMessage("user", "x")])


def test_chat_raises_on_connection_error():
    client = OpenAICompatibleClient(base_url="http://127.0.0.1:9", model="mock-model", timeout=2.0)
    with pytest.raises(BlurbClientError, match="could not reach endpoint"):
        client.chat([ChatMessage("user", "x")])


def test_chat_raises_on_invalid_json(client, monkeypatch):
    class FakeResponse:
        def read(self) -> bytes:
            return b"{not json"

        def __enter__(self):
            return self

        def __exit__(self, *args):
            return False

    monkeypatch.setattr(
        "blurb_tester.client.urllib.request.urlopen", lambda *args, **kwargs: FakeResponse()
    )
    with pytest.raises(BlurbClientError, match="invalid JSON"):
        client.chat([ChatMessage("user", "x")])
