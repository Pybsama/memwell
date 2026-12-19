# Security policy

Please do not report security problems in public issues.

Report them privately through GitHub: open the **Security** tab of this repository and click
**Report a vulnerability**. We will acknowledge the report, keep you updated, and credit you
in the fix unless you ask us not to.

Only the latest release on `main` receives fixes.

Deployment notes: memwell has no authentication unless `MEMWELL_API_KEY` is set, and it binds
to `127.0.0.1` by default. Set an API key and put it behind TLS before exposing it to a network.
