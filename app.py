"""Compatibility entry point. Prefer python -m apps.bot.main."""
import asyncio
from apps.bot.main import main

if __name__ == "__main__":
    asyncio.run(main())
