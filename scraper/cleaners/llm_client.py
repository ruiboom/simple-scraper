"""LLM provider abstraction for cleaner-spec derivation.

Two providers:
- `anthropic`: Anthropic SDK. Reads ANTHROPIC_API_KEY from env. Uses Sonnet 4.6
  (good fit for structured-output JSON tasks; cheaper than Opus 4.7).
- `ollama`: local Ollama instance. Default endpoint `http://localhost:11434`.

Both expose a single method: `complete(system, user, max_tokens) -> str`.
"""

from __future__ import annotations

import os
from typing import Optional, Protocol

# Default models — overridable per call.
ANTHROPIC_DEFAULT_MODEL = "claude-sonnet-4-6"
OLLAMA_DEFAULT_MODEL = "llama3.2"


class LLMClient(Protocol):
    name: str
    model: str

    def complete(self, system: str, user: str, *, max_tokens: int = 1000) -> str:
        ...


class AnthropicClient:
    """Anthropic Messages API. ANTHROPIC_API_KEY must be set in env."""

    name = "anthropic"

    def __init__(self, model: Optional[str] = None):
        from anthropic import Anthropic

        self.model = model or ANTHROPIC_DEFAULT_MODEL
        self._client = Anthropic()  # picks up ANTHROPIC_API_KEY

    def complete(self, system: str, user: str, *, max_tokens: int = 1000) -> str:
        # `cache_control` on the system block costs nothing if the prefix is
        # under the model's caching threshold — it'll just silently not cache.
        # Included so growth in the system prompt automatically benefits from cache.
        resp = self._client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            system=[
                {"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}
            ],
            messages=[{"role": "user", "content": user}],
        )
        # Concatenate any text blocks (Sonnet 4.6 typically returns one).
        return "".join(b.text for b in resp.content if getattr(b, "type", None) == "text")


class OllamaClient:
    """Local Ollama. Reads OLLAMA_HOST from env if set."""

    name = "ollama"

    def __init__(self, model: Optional[str] = None, host: Optional[str] = None):
        from ollama import Client

        self.model = model or OLLAMA_DEFAULT_MODEL
        self._client = Client(host=host or os.environ.get("OLLAMA_HOST", "http://localhost:11434"))

    def complete(self, system: str, user: str, *, max_tokens: int = 1000) -> str:
        r = self._client.chat(
            model=self.model,
            messages=[
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            options={"num_predict": max_tokens, "temperature": 0.0},
        )
        return r["message"]["content"]


def make_client(provider: str, *, model: Optional[str] = None) -> LLMClient:
    if provider == "anthropic":
        return AnthropicClient(model=model)
    if provider == "ollama":
        return OllamaClient(model=model)
    raise ValueError(f"Unknown LLM provider: {provider!r} (expected 'anthropic' or 'ollama')")
