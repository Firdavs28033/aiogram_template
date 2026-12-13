"""Optional Wikipedia example, isolated from the echo fallback."""
import asyncio

import requests
import wikipedia
from aiogram.filters import CommandObject
from aiogram.types import Message

wikipedia.set_lang("uz")


def lookup_summary(query: str) -> str:
    return wikipedia.summary(query, sentences=3, auto_suggest=False)


async def wiki_search(message: Message, command: CommandObject) -> None:
    query = (command.args or "").strip()
    if not query:
        await message.answer("Misol: /wiki Toshkent")
        return
    try:
        # wikipedia is synchronous; keep its network calls off the event loop.
        summary = await asyncio.wait_for(
            asyncio.to_thread(lookup_summary, query), timeout=15
        )
    except wikipedia.exceptions.DisambiguationError:
        await message.answer("Bir nechta mavzu topildi. Aniqroq nom kiriting.")
        return
    except wikipedia.exceptions.PageError:
        await message.answer("Bu mavzuga oid maqola topilmadi.")
        return
    except (requests.RequestException, wikipedia.exceptions.WikipediaException, TimeoutError):
        await message.answer("Wikipedia hozir javob bermayapti. Keyinroq urinib ko‘ring.")
        return
    await message.answer(summary[:4000])
