from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    app_name: str = "AI Assistant Platform"
    app_version: str = "0.1.0"
    app_env: Literal["development", "testing", "production"] = "development"

    llm_provider: Literal["mock", "ollama"] = "mock"
    llm_model: str = "mock-model"
    llm_base_url: str = "http://127.0.0.1:11434/v1/"
    llm_timeout: float = Field(default=120.0, gt=0)
    llm_max_output_tokens: int = Field(default=512, gt=0)
    llm_temperature: float = Field(default=0.3, ge=0, le=2)

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()