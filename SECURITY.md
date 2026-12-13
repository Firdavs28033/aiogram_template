# Security

Do not publish secrets or sensitive vulnerabilities in public issues.
A private reporting channel is not configured yet; agree on one with the owner
before sharing sensitive details.

Older commits included .env. Removing the file does not erase history.
Regenerate any exposed real token in BotFather.

The API validates Telegram initData signatures and expiry and scopes database
queries to the verified user. initData is a bearer credential within its expiry
window; do not log it. There is no authentication bypass for browser previews.
CI signs fixtures with a public, nonfunctional test token, never a live token.

Production deployments need HTTPS, rate limits, data retention, tested backups,
dependency updates and a private reporting channel. Do not expose database/API
ports publicly. See docs/deployment.md for the operational boundary.
