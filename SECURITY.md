# Security

Do not report credentials or private data in public issues. For non-secret bugs,
open an issue with a minimal, sanitized reproduction. A private reporting channel
has not yet been configured; do not publish a sensitive vulnerability before
agreeing on a private channel with the maintainer.

If a Telegram token is exposed, revoke/regenerate it with BotFather immediately.
Removing .env from the latest tree does not remove it from Git history.
Existing tokens from older commits must be treated as potentially exposed.

This starter uses in-memory FSM storage and long polling. Before production,
review persistent/shared storage, rate limiting, dependency updates and deployment
access. The Wikipedia example runs synchronous calls in a thread; its async timeout
does not stop the underlying worker thread. It is a teaching example, not an
unbounded public-search service.
