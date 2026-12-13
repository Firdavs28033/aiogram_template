from aiogram.types import Message


async def bot_echo(message: Message) -> None:
    if message.text is not None:
        # No global HTML parse mode: user input is sent as plain text.
        await message.answer(message.text)
