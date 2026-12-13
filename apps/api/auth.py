"""Validate the original Telegram initData string, not initDataUnsafe."""
import hashlib
import hmac
import json
import time
from urllib.parse import parse_qsl

from fastapi import Depends, Header, HTTPException
from pydantic import BaseModel, ConfigDict, Field, ValidationError

from packages.shared.config import Settings, get_settings


class TelegramUser(BaseModel):
    model_config = ConfigDict(strict=True)
    id: int = Field(gt=0)
    first_name: str = Field(max_length=256)
    username: str | None = Field(default=None, max_length=64)


def validate_init_data(raw: str, token: str, max_age: int, now: int | None = None) -> TelegramUser:
    if not raw or len(raw) > 8192:
        raise ValueError("Invalid authentication")
    try:
        pairs = parse_qsl(raw, keep_blank_values=True, strict_parsing=True, max_num_fields=32)
        fields = dict(pairs)
        if len(fields) != len(pairs):
            raise ValueError("Duplicate fields")
        supplied_hash = fields.pop("hash")
        check_string = "\n".join(f"{key}={value}" for key, value in sorted(fields.items()))
        secret = hmac.new(b"WebAppData", token.encode(), hashlib.sha256).digest()
        expected = hmac.new(secret, check_string.encode(), hashlib.sha256).hexdigest()
        if not hmac.compare_digest(expected, supplied_hash):
            raise ValueError("Invalid signature")
        auth_date = int(fields["auth_date"])
        current_time = int(time.time()) if now is None else now
        if current_time - auth_date > max_age or auth_date > current_time + 30:
            raise ValueError("Expired authentication")
        return TelegramUser.model_validate(json.loads(fields["user"]))
    except (KeyError, TypeError, ValueError, ValidationError) as exc:
        raise ValueError("Invalid authentication") from exc


def get_identity(
    authorization: str | None = Header(default=None),
    settings: Settings = Depends(get_settings),
) -> TelegramUser:
    if not authorization or not authorization.startswith("tma "):
        raise HTTPException(status_code=401, detail="Open this app from Telegram.")
    try:
        return validate_init_data(
            authorization[4:], settings.bot_token.get_secret_value(), settings.init_data_max_age
        )
    except ValueError:
        raise HTTPException(status_code=401, detail="Session expired. Reopen the app in Telegram.") from None
