import hashlib
import hmac
import json
import os
import time
from urllib.parse import urlencode

import pytest

TEST_TOKEN = "123456789:TEST_TOKEN_NOT_FOR_TELEGRAM"


def signed_data(user_id=101, auth_date=None, token=TEST_TOKEN):
    fields = {
        "auth_date": str(int(time.time()) if auth_date is None else auth_date),
        "query_id": "test-query",
        "user": json.dumps({"id": user_id, "first_name": "Test", "username": "tester"}),
    }
    check = "\n".join(f"{key}={value}" for key, value in sorted(fields.items()))
    secret = hmac.new(b"WebAppData", token.encode(), hashlib.sha256).digest()
    fields["hash"] = hmac.new(secret, check.encode(), hashlib.sha256).hexdigest()
    return urlencode(fields)


@pytest.fixture
def client(monkeypatch):
    from fastapi.testclient import TestClient
    from sqlalchemy import text
    from packages.shared.config import get_settings
    from packages.shared.db import get_engine
    database_url = os.environ.get("TEST_DATABASE_URL", "")
    if not database_url:
        pytest.skip("TEST_DATABASE_URL is required for PostgreSQL integration tests")
    from sqlalchemy.engine import make_url
    if not (make_url(database_url).database or "").endswith("_test"):
        pytest.fail("Use a dedicated database ending in _test")
    monkeypatch.setenv("BOT_TOKEN", TEST_TOKEN)
    monkeypatch.setenv("DATABASE_URL", database_url)
    get_settings.cache_clear()
    get_engine.cache_clear()
    engine = get_engine()
    with engine.begin() as connection:
        connection.execute(text("TRUNCATE tasks, users RESTART IDENTITY CASCADE"))
    from apps.api.main import app
    with TestClient(app) as test_client:
        yield test_client
    engine.dispose()
    get_engine.cache_clear()
    get_settings.cache_clear()


def headers(user_id=101):
    return {"Authorization": "tma " + signed_data(user_id)}
