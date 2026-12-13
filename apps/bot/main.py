import asyncio
import logging

from aiogram import Bot, Dispatcher, F, Router
from aiogram.enums import ChatType
from aiogram.filters import Command, CommandStart
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import (
    BotCommand, InlineKeyboardButton, InlineKeyboardMarkup,
    MenuButtonWebApp, Message, WebAppInfo,
)

from packages.shared.config import get_settings


def build_router(miniapp_url: str) -> Router:
    router = Router(name="starter")

    @router.message(CommandStart(), F.chat.type == ChatType.PRIVATE)
    async def start(message: Message):
        await message.answer(
            "Welcome! Open your workspace to manage tasks.",
            reply_markup=InlineKeyboardMarkup(inline_keyboard=[[
                InlineKeyboardButton(text="Open workspace", web_app=WebAppInfo(url=miniapp_url))
            ]]),
        )

    @router.message(Command("help"))
    async def help_command(message: Message):
        await message.answer(
            "/start — open the Mini App in a private chat\n"
            "/help — help\n"
            "Your tasks are private to your Telegram account."
        )

    @router.message(CommandStart())
    async def group_start(message: Message):
        await message.answer("Open a private chat with this bot to launch the Mini App.")

    return router


async def main():
    settings = get_settings()
    logging.basicConfig(level=logging.INFO)
    bot = Bot(settings.bot_token.get_secret_value())
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(build_router(settings.miniapp_url))
    try:
        await bot.set_my_commands([
            BotCommand(command="start", description="Open workspace"),
            BotCommand(command="help", description="Help"),
        ])
        await bot.set_chat_menu_button(menu_button=MenuButtonWebApp(
            text="Workspace", web_app=WebAppInfo(url=settings.miniapp_url)
        ))
        await bot.delete_webhook(drop_pending_updates=False)
        await dp.start_polling(bot, close_bot_session=False)
    finally:
        await dp.storage.close()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
