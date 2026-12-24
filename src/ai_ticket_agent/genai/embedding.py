from typing import Protocol

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from pydantic import SecretStr

from ai_ticket_agent.core.config import get_settings


class EmbeddingModel(Protocol):
    def embed_documents(self, texts: list[str]) -> list[list[float]]: ...
    def embed_query(self, text: str) -> list[float]: ...


def build_embedding_model(
    api_key: SecretStr | str | None = None,
    model: str | None = None,
) -> GoogleGenerativeAIEmbeddings:
    cfg = get_settings()
    resolved_key = api_key if api_key is not None else cfg.llm_api_key

    if resolved_key is None:
        raise RuntimeError("llm_api_key manquante dans Settings / .env")

    key_str = (
        resolved_key.get_secret_value() if isinstance(resolved_key, SecretStr) else resolved_key
    )
    return GoogleGenerativeAIEmbeddings(
        model=model or cfg.embedding_model,
        google_api_key=key_str,
    )
