"""Run the example bot with python app.py."""
import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.exceptions import TelegramAPIError
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import BotCommand

from data.config import load_settings
from handlers import build_router


async def main() -> None:
    settings = load_settings()
    logging.basicConfig(level=logging.INFO)
    # Do not enable HTTP debug logging: request URLs may contain the token.
    bot = Bot(token=settings.bot_token)
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(build_router())
    try:
        await bot.set_my_commands([
            BotCommand(command="start", description="Start the bot"),
            BotCommand(command="help", description="Show available commands"),
            BotCommand(command="wiki", description="Search Uzbek Wikipedia"),
        ])
        for admin_id in settings.admin_ids:
            try:
                await bot.send_message(admin_id, "Bot started.")
            except TelegramAPIError:
                logging.warning("Could not notify admin %s", admin_id)
        # Polling cannot run while a webhook is configured. Preserve pending updates.
        await bot.delete_webhook(drop_pending_updates=False)
        await dp.start_polling(bot, close_bot_session=False)
    finally:
        await dp.storage.close()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
