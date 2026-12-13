# Contributing

Use a fork or template copy and a focused branch. Explain behavior changes and
validation in each PR. See docs/development.md for Python, frontend and database
setup. Run ruff, backend tests, frontend build and Playwright before submitting.

Keep tests network-independent from Telegram. PostgreSQL integration fixtures
must use a disposable database ending in _test. Add authorization tests whenever
you add a data endpoint. Add a migration for schema changes.

Never include tokens, raw initData, private chats or .env files in issues,
screenshots or tests. Be respectful and constructive in discussions.
