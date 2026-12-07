"""One place to decide which model server the app talks to.

By default everything goes to the local Ollama server. Any OpenAI-compatible
service (for example a NAIRR inference allocation) works by setting three
environment variables, usually from an env file that is never committed:

    LLM_BASE_URL   e.g. http://localhost:11434/v1   (default: local Ollama)
    LLM_API_KEY    the service's key or token        (default: "ollama")
    LLM_MODEL      the model name on that service    (default: qwen3:4b)

    uv run --env-file .env.nrp scripts/hello_ollama.py
"""

import os
from dataclasses import dataclass

from openai import APIConnectionError, OpenAI

DEFAULT_BASE_URL = "http://localhost:11434/v1"
DEFAULT_API_KEY = "ollama"  # Ollama ignores the key, but the client requires one
DEFAULT_MODEL = "qwen3:4b-instruct"


@dataclass(frozen=True)
class LLMConfig:
    base_url: str
    api_key: str
    model: str

    @property
    def is_local(self) -> bool:
        return "localhost" in self.base_url or "127.0.0.1" in self.base_url


def load_config() -> LLMConfig:
    """Read the model server settings from the environment, defaulting to local Ollama."""
    return LLMConfig(
        base_url=os.environ.get("LLM_BASE_URL", DEFAULT_BASE_URL),
        api_key=os.environ.get("LLM_API_KEY", DEFAULT_API_KEY),
        model=os.environ.get("LLM_MODEL", DEFAULT_MODEL),
    )


def make_client(config: LLMConfig) -> OpenAI:
    return OpenAI(base_url=config.base_url, api_key=config.api_key)


def explain_api_error(err: Exception, model: str, base_url: str) -> str:
    """Turn common connection and model errors into a one-line fix for students."""
    if isinstance(err, APIConnectionError):
        return (f"Can't reach the model server at {base_url}. "
                "Is Ollama running? Start the Ollama app, or open http://localhost:11434 to check.")
    status = getattr(err, "status_code", None)
    if status == 404:
        return (f"Model '{model}' not found. Pull it first: ollama pull {model}   "
                "(see what you have with: ollama list)")
    if status in (401, 403):
        return "The server rejected the API key. Check LLM_API_KEY in your env file."
    return f"{type(err).__name__}: {err}"
