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

```bash
# Local development only; production must provide REPORTFORGE_SECRET_KEY.
export REPORTFORGE_ENV=development
docker compose up --build
```

Open `http://localhost:8000`.

## Production security

The application defaults to production mode and refuses to start without a valid `REPORTFORGE_SECRET_KEY`. Generate a URL-safe Fernet key once with `python -c 'import base64,secrets; print(base64.urlsafe_b64encode(secrets.token_bytes(32)).decode())'`, store it in your deployment secret manager, and keep the same key across restarts. Do not regenerate it after external database passwords have been encrypted. The deterministic development key is available only when `REPORTFORGE_ENV=development` is explicitly set; never use that mode with production data.

**Existing-data migration:** Do not assume saved `password_enc` rows were encrypted with the historical no-key fallback. The pre-change fallback is not a valid Fernet key and, under the normal startup path, cannot encrypt rows; the application would fail while constructing `Fernet`. Preserve the existing configured `REPORTFORGE_SECRET_KEY` if one was used. Before changing keys, establish from deployment configuration and history which valid key encrypted the stored rows. If a different valid key was used, perform a controlled offline re-encryption against a restricted backup and verify each saved connection before deploying. If key provenance is uncertain, stop and resolve it; do not rotate keys or delete saved connections based only on this fallback assumption. Keep keys and plaintext out of source control and logs.

For the controlled manual update and rollback procedure, see `UPDATE.md`. Unattended updates are intentionally not enabled while the application is still maturing its release and rollback channel.
