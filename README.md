# Dynamic Report Engine

A fully dynamic, database-driven SQL reporting platform.

## Features
- Unlimited nested menus
- Dynamic reports configured from Settings
- SQL editor and query testing
- Responsive animated UI
- Read-only SQL validation
- Dynamic result tables
- GitHub update checking
- Docker deployment

## Start

For a fresh installation only, create and securely store a valid Fernet key (32 random bytes encoded with URL-safe Base64). For an existing deployment reuse the original key, never regenerate it.

```bash
# New deployment only; save this value securely outside Git and reuse on every start.
export REPORTFORGE_SECRET_KEY="$(python3 -c 'import base64,secrets; print(base64.urlsafe_b64encode(secrets.token_bytes(32)).decode())')"
docker compose up --build
```

Open `http://localhost:8000`.

## Production security

Set a strong, persistent `REPORTFORGE_SECRET_KEY` in the deployment environment before storing external database credentials. Compose requires this key and passes it to the container. Do not rely on the development fallback, or rotate an existing key without a migration and tested backup.

For the controlled manual update and rollback procedure, see `UPDATE.md`. Unattended updates are intentionally not enabled while the application is still maturing its release and rollback channel.


External database connection tests and report execution return generic failure messages rather than raw driver details; they dispose their temporary SQLAlchemy engines on success and failure. This is only one security control. Do not expose this early-stage service publicly or use production database identities until the authentication, database-enforced read-only and TLS gates in [the implementation roadmap](docs/IMPLEMENTATION-ROADMAP.md) are satisfied.
