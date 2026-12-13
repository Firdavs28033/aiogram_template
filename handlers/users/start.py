from aiogram.types import Message


async def bot_start(message: Message) -> None:
    name = message.from_user.full_name if message.from_user else "friend"
    await message.answer(
        f"Salom, {name}! /help — buyruqlar. /wiki Toshkent — Wikipedia qidiruvi."
    )
