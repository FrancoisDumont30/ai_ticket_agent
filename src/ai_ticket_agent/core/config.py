from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

# PROJECT_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # .env
    app_env: Literal["dev", "test", "prod"] = "dev"
    log_level: Literal["INFO", "DEBUG", "WARNING", "ERROR", "CRITICAL"] = "INFO"
    llm_api_key: SecretStr | None = None

    # other
    knowledge_folder: Path = Path("data/knowledge_base")
    qdrant_path: Path = Path("data/qdrant_storage")
    qdrant_collection: str = "knowledge_base"
    embedding_model: str = "gemini-embedding-001"


@lru_cache
def get_settings() -> Settings:
    return Settings()
