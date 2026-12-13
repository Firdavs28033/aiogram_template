from functools import lru_cache

from pydantic import Field, SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    bot_token: SecretStr
    database_url: SecretStr
    miniapp_url: str = "https://example.com"
    init_data_max_age: int = Field(default=3600, ge=60, le=86400)

    @field_validator("bot_token")
    @classmethod
    def token_required(cls, value: SecretStr) -> SecretStr:
        if not value.get_secret_value().strip() or value.get_secret_value().startswith("replace_"):
            raise ValueError("Provide a real BOT_TOKEN in .env or the environment")
        return value

    @field_validator("miniapp_url")
    @classmethod
    def require_https(cls, value: str) -> str:
        from urllib.parse import urlsplit
        url = urlsplit(value)
        if url.scheme != "https" or not url.hostname or url.username or url.password:
            raise ValueError("MINIAPP_URL must be an HTTPS URL without credentials")
        return value.rstrip("/")


@lru_cache
def get_settings() -> Settings:
    return Settings()
