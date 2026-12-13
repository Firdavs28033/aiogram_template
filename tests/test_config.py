import pytest
from pydantic import ValidationError

from packages.shared.config import Settings


def test_secrets_are_not_in_repr():
    settings = Settings(_env_file=None, bot_token="secret-token",
                        database_url="postgresql+psycopg://secret")
    assert "secret-token" not in repr(settings)
    assert "postgresql+psycopg://secret" not in repr(settings)


@pytest.mark.parametrize("url", ["http://example.com", "https://user:pass@example.com", "file:///tmp"])
def test_miniapp_requires_https(url):
    with pytest.raises(ValidationError):
        Settings(_env_file=None, bot_token="test", database_url="test", miniapp_url=url)
