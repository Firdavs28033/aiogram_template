from aiogram.types import Message


async def bot_help(message: Message) -> None:
    await message.answer(
        "/start — botni boshlash\n"
        "/help — yordam\n"
        "/wiki <mavzu> — o‘zbekcha Wikipedia\n"
        "Boshqa matnni yuborsangiz, bot uni qaytaradi."
    )
