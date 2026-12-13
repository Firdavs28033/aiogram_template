# Telegram Mini App flow

1. Bot /start sends an inline WebAppInfo button in a private chat.
2. Telegram loads MINIAPP_URL and supplies window.Telegram.WebApp.initData.
3. Frontend sends the unchanged string in Authorization: tma <initData>.
4. API checks HMAC-SHA256 with the bot token using the WebAppData derivation,
   constant-time comparison, auth_date age (default 3600 seconds), 30-second
   future-clock tolerance and required user fields.
5. Verified Telegram user ID scopes every task operation; requests cannot
   supply owner_id. User records are inserted/updated in PostgreSQL.

Never authorize from initDataUnsafe, a browser-supplied user ID, or photo/name.
Do not put raw initData in a query parameter, analytics or persistent browser
storage: it acts as a bearer credential until expiry. This starter uses it
in memory only and returns no-store for API responses. It does not issue a
second JWT or cookie.

Replaying valid initData within its age window is possible, as with a bearer
token. TLS and careful logging are required. A production app may exchange it
for a short-lived session and add replay controls for sensitive operations.

Default API routes:
- GET /api/me
- GET /api/tasks?limit=50&offset=0 (maximum limit 100)
- POST /api/tasks { "title": "..." }
- PATCH /api/tasks/{id} { "completed": true }
- DELETE /api/tasks/{id}
- GET /healthz (process), GET /readyz (database)

No CORS configuration is required: nginx serves frontend and /api on one origin.
If you split origins later, explicitly allow only the intended frontend origin.

In BotFather, configure a Main Mini App if you also want the profile launch
button. The bot sets its chat menu button automatically. Direct-link launch
setup is separate from the inline button included here.

References:
- https://core.telegram.org/bots/webapps
- https://core.telegram.org/bots/webapps#validating-data-received-via-the-mini-app
