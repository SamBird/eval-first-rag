"""Application configuration module."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    app_name: str = "eval-first-rag"
    environment: str = "dev"

    model_config = SettingsConfigDict(env_prefix="EVAL_RAG_")


settings = Settings()
