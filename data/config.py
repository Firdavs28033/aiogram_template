"""Configuration is loaded explicitly, never during module import."""
import os
from dataclasses import dataclass
from pathlib import Path
from collections.abc import Mapping

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    bot_token: str
    admin_ids: tuple[int, ...] = ()


def load_settings(environ: Mapping[str, str] | None = None) -> Settings:
    if environ is None:
        load_dotenv(Path(__file__).resolve().parents[1] / ".env")
        environ = os.environ
    token = environ.get("BOT_TOKEN", "").strip()
    if not token or token == "replace_with_your_bot_token":
        raise ValueError("Set BOT_TOKEN in your environment or .env file.")
    try:
        admin_ids = tuple(
            int(value.strip())
            for value in environ.get("ADMINS", "").split(",")
            if value.strip()
        )
    except ValueError:
        raise ValueError("ADMINS must contain comma-separated integer IDs.") from None
    return Settings(bot_token=token, admin_ids=admin_ids)
