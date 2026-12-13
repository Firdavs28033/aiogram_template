import pytest
from aiogram.utils.web_app import safe_parse_webapp_init_data

from apps.api.auth import validate_init_data
from conftest import TEST_TOKEN, signed_data


def test_valid_data_matches_aiogram():
    raw = signed_data(auth_date=1000)
    user = validate_init_data(raw, TEST_TOKEN, 3600, now=1001)
    assert user.id == safe_parse_webapp_init_data(TEST_TOKEN, raw).user.id == 101


@pytest.mark.parametrize("raw", [
    "", "user=x", "auth_date=1&auth_date=2&hash=x", "hash=x",
    "a=" + "x" * 9000,
])
def test_rejects_malformed_data(raw):
    with pytest.raises(ValueError):
        validate_init_data(raw, TEST_TOKEN, 3600, now=1001)


def test_rejects_forged_user():
    raw = signed_data().replace("tester", "intruder")
    with pytest.raises(ValueError):
        validate_init_data(raw, TEST_TOKEN, 3600)


def test_rejects_wrong_bot_token():
    with pytest.raises(ValueError):
        validate_init_data(signed_data(), "another-token", 3600)


@pytest.mark.parametrize("auth_date,now", [(1000, 4601), (2000, 1000)])
def test_rejects_expired_and_future_dates(auth_date, now):
    with pytest.raises(ValueError):
        validate_init_data(signed_data(auth_date=auth_date), TEST_TOKEN, 3600, now=now)
