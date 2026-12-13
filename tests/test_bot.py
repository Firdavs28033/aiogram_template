import asyncio
from datetime import datetime, timezone
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from aiogram import Dispatcher
from aiogram.types import Message

from apps.bot.main import build_router


def test_private_start_contains_miniapp_url():
    async def check():
        dp = Dispatcher()
        dp.include_router(build_router("https://app.example.com"))
        message = Message(
            message_id=1, date=datetime.now(timezone.utc),
            chat={"id": 1, "type": "private"}, text="/start",
        )
        with patch.object(Message, "answer", new_callable=AsyncMock) as answer:
            await dp.propagate_event("message", message, bot=SimpleNamespace())
        markup = answer.await_args.kwargs["reply_markup"]
        assert markup.inline_keyboard[0][0].web_app.url == "https://app.example.com"
        await dp.storage.close()
    asyncio.run(check())


def test_group_start_has_no_webapp_button():
    async def check():
        dp = Dispatcher()
        dp.include_router(build_router("https://app.example.com"))
        message = Message(
            message_id=1, date=datetime.now(timezone.utc),
            chat={"id": -1, "type": "group"}, text="/start",
        )
        with patch.object(Message, "answer", new_callable=AsyncMock) as answer:
            await dp.propagate_event("message", message, bot=SimpleNamespace())
        assert "reply_markup" not in answer.await_args.kwargs
        await dp.storage.close()
    asyncio.run(check())
