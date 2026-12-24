from pathlib import Path

import pytest
from pydantic import ValidationError

from ai_ticket_agent.core.config import Settings, get_settings


@pytest.fixture
def clean_env(monkeypatch: pytest.MonkeyPatch) -> None:
    for var in ("APP_ENV", "LOG_LEVEL", "LLM_API_KEY"):
        monkeypatch.delenv(var, raising=False)


def test_settings_defaults(clean_env) -> None:
    cfg = Settings(_env_file=None)

    assert cfg.app_env == "dev"
    assert cfg.log_level == "INFO"
    assert cfg.llm_api_key is None
    assert cfg.knowledge_folder == Path("data/knowledge_base")
    assert cfg.qdrant_path == Path("data/qdrant_storage")
    assert cfg.qdrant_collection == "knowledge_base"
    assert cfg.embedding_model == "gemini-embedding-001"


def test_replace_settings_value(clean_env, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("APP_ENV", "prod")
    monkeypatch.setenv("LOG_LEVEL", "ERROR")

    cfg = Settings(_env_file=None)

    assert cfg.app_env == "prod"
    assert cfg.log_level == "ERROR"


def test_wrong_log_level(clean_env, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LOG_LEVEL", "BANANE")

    with pytest.raises(ValidationError, match="log_level"):
        Settings(_env_file=None)


def test_hidden_api_key(clean_env, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("LLM_API_KEY", "1234")
    cfg = Settings(_env_file=None)

    assert "1234" not in repr(cfg.llm_api_key)
    assert "1234" not in repr(cfg)

    assert cfg.llm_api_key is not None
    assert cfg.llm_api_key.get_secret_value() == "1234"


def test_several_cfg_calls(clean_env) -> None:
    get_settings.cache_clear()

    cfg1 = get_settings()
    cfg2 = get_settings()

    assert cfg1 is cfg2

    get_settings.cache_clear()
