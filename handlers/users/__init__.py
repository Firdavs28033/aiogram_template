from aiogram import F, Router
from aiogram.filters import Command, CommandStart

from .start import bot_start
from .help import bot_help
from .wikijon import wiki_search
from .echo import bot_echo


def build_users_router() -> Router:
    router = Router(name="users")
    # Register specific commands before the text fallback.
    router.message.register(bot_start, CommandStart())
    router.message.register(bot_help, Command("help"))
    router.message.register(wiki_search, Command("wiki"))
    router.message.register(bot_echo, F.text)
    return router
