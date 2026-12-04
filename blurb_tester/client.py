"""Client for OpenAI-compatible chat/completions endpoints (e.g. Ollama)."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class ChatMessage:
    role: str
    content: str


class BlurbClientError(RuntimeError):
    """Raised when the LLM endpoint is unreachable or returns an invalid response."""


class OpenAICompatibleClient:
    """Thin client over an OpenAI-compatible /chat/completions endpoint.

    Default target is a locally running Ollama server, so no API key or
    network round trip to a vendor is required.
    """

    def __init__(self, base_url: str, model: str, timeout: float = 60.0) -> None:
        self.base_url = base_url.rstrip("/")
        self.model = model
        self.timeout = timeout

    def chat(self, messages: Iterable[ChatMessage], temperature: float = 0.7) -> str:
        payload = {
            "model": self.model,
            "messages": [{"role": m.role, "content": m.content} for m in messages],
            "temperature": temperature,
            "stream": False,
        }
        data = json.dumps(payload).encode("utf-8")
        request = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=self.timeout) as response:
                body = response.read()
        except urllib.error.HTTPError as exc:
            raise BlurbClientError(
                f"endpoint returned HTTP {exc.code}: {exc.read().decode('utf-8', 'replace')}"
            ) from exc
        except urllib.error.URLError as exc:
            raise BlurbClientError(f"could not reach endpoint {self.base_url}: {exc}") from exc

        try:
            parsed = json.loads(body)
        except json.JSONDecodeError as exc:
            raise BlurbClientError(f"invalid JSON from endpoint: {exc}") from exc

        try:
            return parsed["choices"][0]["message"]["content"]
        except (KeyError, IndexError, TypeError) as exc:
            raise BlurbClientError(f"unexpected response shape: {parsed!r}") from exc
