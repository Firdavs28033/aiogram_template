# Deployment

Use a Linux host with Docker/Compose and an HTTPS reverse proxy. Set a public
MINIAPP_URL, token and URL-safe PostgreSQL password in the server's private .env.
The frontend bundle contains no secrets and calls the same origin's /api.

Run docker compose up --build -d. The database must become healthy, then the
one-shot migration must succeed, then API becomes healthy before web/bot start.
Only web publishes 127.0.0.1:8080. Point your host reverse proxy at it and obtain
a trusted TLS certificate. Forward both / and /api, without logging the
Authorization header. Review nginx/proxy defaults for your hosting platform.
Do not add X-Frame-Options: DENY: Telegram embeds the Mini App.

## Checks

- docker compose ps: db/api healthy, migrate exited 0.
- Open the HTTPS URL directly: preview loads.
- Open from Telegram: profile loads, tasks persist after close/reopen.
- Confirm another Telegram account cannot see the first account's tasks.
- Revoke/replace exposed tokens before reusing this repository's history.

## Operations

Keep one polling bot instance per token. The API can run independently;
database connections are bounded per process. MemoryStorage is not durable
and must be replaced before building persistent conversation FSM.

Back up the PostgreSQL named volume using pg_dump and test restoring it.
docker compose down preserves the volume; never run down -v on real data
without an intentional, verified backup. Apply migrations before rolling out
new API versions. A downgrade can delete data; review each revision first.

Add reverse-proxy request/rate limits, monitoring, dependency scanning and a
private security-report channel before serving production traffic. Authenticated
users can create tasks without a built-in quota in this starter. Names/usernames
are personal data: document retention/deletion policies for your deployment.
External Telegram SDK and optional Google Fonts requests originate in the browser.
Do not use this example for payments or privileged admin operations unchanged.
