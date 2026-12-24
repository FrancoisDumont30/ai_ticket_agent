from unittest.mock import Mock

import pytest

from ai_ticket_agent.core.config import Settings
from ai_ticket_agent.genai import client


def test_genai_client_uses_configured_api_key(monkeypatch):
    monkeypatch.setenv("LLM_API_KEY", "test-key")
    monkeypatch.setattr(client, "get_settings", lambda: Settings(_env_file=None))
    build_client = Mock()
    monkeypatch.setattr(client.genai, "Client", build_client)

    assert client.get_genai_client() is build_client.return_value
    build_client.assert_called_once_with(api_key="test-key")


def test_genai_client_requires_api_key(monkeypatch):
    monkeypatch.delenv("LLM_API_KEY", raising=False)
    monkeypatch.setattr(client, "get_settings", lambda: Settings(_env_file=None))
    build_client = Mock()
    monkeypatch.setattr(client.genai, "Client", build_client)

    with pytest.raises(RuntimeError, match="LLM_API_KEY"):
        client.get_genai_client()

    build_client.assert_not_called()
