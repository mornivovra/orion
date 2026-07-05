from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration for the Orion API service."""

    model_config = SettingsConfigDict(env_prefix="ORION_", env_file=".env", extra="ignore")

    env: str = "development"
    database_url: str = "sqlite+pysqlite:///:memory:"
    redis_url: str = "redis://localhost:6379/0"
    jwt_secret: str = Field(default="development-only", min_length=8)
    token_encryption_key: str = Field(default="development-only", min_length=8)


@lru_cache
def get_settings() -> Settings:
    return Settings()
