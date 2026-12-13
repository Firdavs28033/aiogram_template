import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

from aiogram import Dispatcher
from aiogram.filters import CommandObject
from aiogram.types import Message
from datetime import datetime, timezone

from data.config import load_settings
from handlers import build_router
from handlers.users.echo import bot_echo
from handlers.users.wikijon import wiki_search


class SettingsTests(unittest.TestCase):
    def test_missing_token_is_actionable(self):
        with self.assertRaisesRegex(ValueError, "BOT_TOKEN"):
            load_settings({})

    def test_admins_are_optional(self):
        self.assertEqual(load_settings({"BOT_TOKEN": "test"}).admin_ids, ())

    def test_admin_ids_are_parsed(self):
        self.assertEqual(
            load_settings({"BOT_TOKEN": "test", "ADMINS": "12, ,34"}).admin_ids,
            (12, 34),
        )

    def test_invalid_admin_does_not_leak_input(self):
        with self.assertRaisesRegex(ValueError, "^ADMINS must contain"):
            load_settings({"BOT_TOKEN": "test", "ADMINS": "private-value"})


class HandlerTests(unittest.IsolatedAsyncioTestCase):
    async def test_echo_sends_literal_text(self):
        message = SimpleNamespace(text="<b>literal</b>", answer=AsyncMock())
        await bot_echo(message)
        message.answer.assert_awaited_once_with("<b>literal</b>")

    async def test_wiki_requires_query_without_network(self):
        message = SimpleNamespace(answer=AsyncMock())
        with patch("handlers.users.wikijon.lookup_summary") as lookup:
            await wiki_search(message, CommandObject(command="wiki"))
            lookup.assert_not_called()
        message.answer.assert_awaited_once_with("Misol: /wiki Toshkent")

    async def test_wiki_success(self):
        message = SimpleNamespace(answer=AsyncMock())
        with patch("handlers.users.wikijon.lookup_summary", return_value="Summary"):
            await wiki_search(message, CommandObject(command="wiki", args="Toshkent"))
        message.answer.assert_awaited_once_with("Summary")

    async def test_help_is_not_swallowed_by_echo(self):
        dp = Dispatcher()
        dp.include_router(build_router())
        message = Message(
            message_id=1, date=datetime.now(timezone.utc),
            chat={"id": 1, "type": "private"}, text="/help",
        )
        with patch.object(Message, "answer", new_callable=AsyncMock) as answer:
            await dp.propagate_event("message", message, bot=SimpleNamespace())
        self.assertIn("/wiki <mavzu>", answer.await_args.args[0])
        await dp.storage.close()

    async def test_routers_can_be_built_independently(self):
        first, second = build_router(), build_router()
        self.assertIsNot(first.sub_routers[0], second.sub_routers[0])
