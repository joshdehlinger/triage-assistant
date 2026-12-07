import pytest

from triage_assistant.llm import DEFAULT_BASE_URL, explain_api_error, load_config


def test_defaults_to_local_ollama(monkeypatch: pytest.MonkeyPatch) -> None:
    for name in ("LLM_BASE_URL", "LLM_API_KEY", "LLM_MODEL"):
        monkeypatch.delenv(name, raising=False)
    config = load_config()
    assert config.base_url == DEFAULT_BASE_URL
    assert config.is_local


def test_remote_service_from_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_BASE_URL", "https://inference.example.org/v1")
    monkeypatch.setenv("LLM_API_KEY", "secret")
    monkeypatch.setenv("LLM_MODEL", "big-open-model")
    config = load_config()
    assert config.model == "big-open-model"
    assert not config.is_local


def test_missing_model_error_tells_you_to_pull() -> None:
    class FakeNotFound(Exception):
        status_code = 404

    message = explain_api_error(FakeNotFound(), "qwen3:4b-instruct", DEFAULT_BASE_URL)
    assert "ollama pull qwen3:4b-instruct" in message
