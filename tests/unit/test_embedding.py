from ai_ticket_agent.core.config import get_settings
from ai_ticket_agent.genai.embedding import build_embedding_model

# @pytest.fixture
# def clean_env(monkeypatch: pytest.MonkeyPatch) -> None:
#     for var in ("APP_ENV", "LOG_LEVEL", "LLM_API_KEY"):
#         monkeypatch.delenv(var, raising=False)


# def test_embedding_without_api_key(clean_env):
#     get_settings.cache_clear()

#     with pytest.raises(RuntimeError, match="llm_api_key"):
#         build_embedding_model(api_key=None)

#     get_settings.cache_clear()


def test_embedding_uses_settings_fallback(monkeypatch, tmp_path):
    called = {}

    class FakeEmbeddings:
        def __init__(self, model, google_api_key):
            called["model"] = model
            called["key"] = google_api_key

    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("LLM_API_KEY", "secret-from-env")
    monkeypatch.setenv("EMBEDDING_MODEL", "text-embedding-test")
    monkeypatch.setattr(
        "ai_ticket_agent.genai.embedding.GoogleGenerativeAIEmbeddings", FakeEmbeddings
    )

    get_settings.cache_clear()

    build_embedding_model()
    assert called == {"model": "text-embedding-test", "key": "secret-from-env"}
    get_settings.cache_clear()
