# Telegram Bot + Mini App Starter

[![Tests](https://github.com/Firdavs28033/aiogram_template/actions/workflows/tests.yml/badge.svg)](https://github.com/Firdavs28033/aiogram_template/actions/workflows/tests.yml)
![License: MIT](https://img.shields.io/badge/license-MIT-green)

A working **Aiogram 3 + React + FastAPI + PostgreSQL** starter. A Telegram user
opens a private task workspace from the bot, signs requests with Telegram
`initData`, and creates, completes and deletes tasks stored in PostgreSQL.

[**Create your own repository →**](https://github.com/Firdavs28033/aiogram_template/generate)

## Included

- Aiogram 3.34 bot: /start, /help, private-chat Mini App button and menu button.
- React 19 + TypeScript + Vite: mobile layout, Telegram light/dark theme and safe
  areas, profile, progress, task filters, pagination and error/loading states.
- FastAPI: signed Telegram authentication with expiry, user upsert and owner-scoped CRUD.
- PostgreSQL 17 + SQLAlchemy 2 + reversible Alembic migration.
- Docker Compose: database health check → migration → API → bot/frontend.
- CI: Python 3.11–3.13, PostgreSQL integration, frontend type/build checks,
  Chromium end-to-end tests and container smoke test.
- MIT license and contribution/security documentation.

## Quick start — Docker

Requires Docker Engine/Desktop with Compose v2. Use a **new development bot**
from [BotFather](https://t.me/BotFather).

1. Create a repository with the template button above and clone **your** repository.
2. Copy `.env.example` to `.env`.
3. Set:
   - `BOT_TOKEN`: your new BotFather token.
   - `POSTGRES_PASSWORD`: a random URL-safe password (letters/numbers/-/_).
   - `MINIAPP_URL`: public **HTTPS** origin for the frontend **and** `/api`.
     For local testing, expose `http://localhost:8080` through an HTTPS tunnel.
4. Run from the repository root:

```sh
docker compose up --build -d
docker compose logs -f api bot
```

Open a private chat with the bot, send `/start`, then select **Open workspace**.
The menu button also opens it. Create a task, mark it complete, close and reopen
the Mini App: your data should remain. A normal browser shows a read-only preview;
there is no development authentication bypass.

If your tunnel URL changes, update `MINIAPP_URL` and recreate the bot:

```sh
docker compose up -d --force-recreate bot
```

Only the web service is published, on **127.0.0.1:8080**. API/database stay on
the Compose network. PostgreSQL data is stored in a named volume.
`docker compose down` preserves it; `down -v` destroys it.

## Structure

```text
apps/
  bot/main.py           # bot entry point, menu and launch button
  api/auth.py           # Telegram HMAC validation and expiry
  api/main.py           # profile + task API
  miniapp/              # React UI, nginx proxy, browser tests
packages/shared/
  config.py             # environment settings, secret values
  db.py                 # connection pool and request sessions
  models.py             # users and tasks
migrations/             # Alembic schema revisions
tests/                  # auth, configuration, bot and PostgreSQL tests
docs/                   # setup, auth flow, deployment
compose.yaml
```

This version replaces the earlier bot-only layout. `python app.py` remains a
bot entry point, but the old Wikipedia example, global loader and ADMINS setting
are removed. Previous versions remain in Git history.

## Develop, verify, extend

See [local development](docs/development.md), [Mini App authentication](docs/miniapp.md)
and [deployment](docs/deployment.md).

Add Python dependencies to `pyproject.toml`; add frontend dependencies to
`apps/miniapp/package.json`. Add a new Alembic revision for schema changes,
not a runtime `create_all()`. Keep authorization close to every data query.

## Security and limitations

The bot token never goes to the frontend. The API verifies the **raw initData**
on every request, rejects invalid/expired/future signatures, and derives the
owner from the verified user, never a submitted user ID. Reopen the Mini App
when its one-hour authentication window expires.

This is a starter, not a managed hosting service. Before production, configure
HTTPS, backups, edge rate limiting, observability and dependency updates.
Built-in task listing is paginated; the UI progress counts loaded tasks.
There are no payments, admin dashboard, webhook mode or persistent bot FSM yet.

**Older commits tracked .env. Regenerate any token exposed there in BotFather.**
Do not put secrets in Git, browser VITE_* variables or logs.

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT license](LICENSE)
