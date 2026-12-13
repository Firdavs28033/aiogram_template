# Aiogram Telegram Bot Template

A small, reusable **Aiogram 3** starter for Telegram bots, with English setup
instructions and Uzbek example responses.

- Python **3.11–3.13**
- Aiogram **3.34.0**, routers and long polling
- `/start`, `/help`, plain-text echo and an isolated `/wiki` example
- Environment-based settings; optional admin startup notifications
- Offline unit tests and a GitHub Actions Python matrix
- MIT license

> This is a breaking migration from the original Aiogram 2 Wikibot.
> Old imports from `loader`, decorator registration and Aiogram 2 middleware
> must be ported to Aiogram 3. Previous code remains in Git history.

## Quick start

Create a repository from this template using **Use this template** (when enabled),
or fork/clone it:

```sh
git clone https://github.com/Firdavs28033/aiogram_template.git
cd aiogram_template
python -m venv .venv
```

Use a Python version listed above when creating the environment.

**Windows PowerShell**

```powershell
.\.venv\Scripts\Activate.ps1
Copy-Item .env.example .env
```

**Linux / macOS**

```sh
source .venv/bin/activate
cp .env.example .env
```

Install dependencies:

```sh
python -m pip install -r requirements.txt
```

Create a bot with [BotFather](https://t.me/BotFather), then edit your local `.env`:

```dotenv
BOT_TOKEN=your_own_bot_token
ADMINS=
```

`BOT_TOKEN` is required. `ADMINS` is optional; use comma-separated integer
Telegram user IDs. Each admin must start the bot before it can notify them.
Existing environment variables take priority over `.env`. The old `ip` key
is no longer used.

```sh
python app.py
```

Open your bot in Telegram and try `/start`, `/help`, a text message and
`/wiki Toshkent`. Stop it with Ctrl+C. Only one polling instance should run
for a given token. Startup removes an existing webhook without dropping pending
updates.

## Extend the bot

Add an async handler and register it inside `build_users_router()` in
`handlers/users/__init__.py` before
the final echo handler:

```python
from aiogram.filters import Command

async def ping(message):
    await message.answer("pong")

router.message.register(ping, Command("ping"))
```

The existing `router.message.register(bot_echo, F.text)` line must remain last.
For larger bots, create separate Router modules and include them in
`handlers.build_router()`.

No global HTML parsing is enabled, so names and echo messages remain literal
text. Explicitly choose a parse mode and escape untrusted text when adding
formatted messages.

## Layout

```text
app.py                   # explicit startup and resource cleanup
data/config.py           # settings without import-time token requirements
handlers/users/          # start, help, wiki, text fallback
tests/test_bot.py        # no real Telegram/Wikipedia calls
.github/workflows/       # Python 3.11, 3.12, 3.13 checks
```

The Wikipedia example only runs for `/wiki`, handles missing/ambiguous results,
and moves synchronous requests to a worker thread. Its timeout does not forcibly
cancel that thread; add bounded concurrency/rate limits before exposing it to
heavy public traffic. Remove the wiki handler registration and its dependencies
if you do not need it.

## Verify

```sh
python -m pip check
python -m unittest discover -s tests -v
```

Tests cover configuration, plain-text echo, wiki arguments/results and routing
order. A real Telegram smoke test requires your own token and is separate from
these offline tests.

## Deployment notes

Use a persistent process runner or container with outbound HTTPS and inject
`BOT_TOKEN` through the platform's secret settings. MemoryStorage loses FSM
state on restart and is not shared between processes; choose a persistent
Aiogram storage when your bot needs durable conversation state. This starter
does not include a database, webhook deployment or production rate limiter.

## Token safety

Never commit `.env`. It and virtual environments are ignored in this version.
The original repository tracked `.env`: removing it here does **not** erase
old commits. Regenerate any real token that appeared in old versions using
BotFather. Never paste tokens in issues, screenshots or test logs.

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).
Released under the [MIT license](LICENSE), copyright Firdavs Abdurasulov.
