# Suhaya API

## Local setup

Use Python 3.11 or newer.

```powershell
cd backend
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Health check: `GET http://127.0.0.1:8000/health`

Interactive API docs: `http://127.0.0.1:8000/docs`

## Database migrations

Set `DATABASE_URL` in your environment to a PostgreSQL database, then run:

```powershell
alembic upgrade head
```

The API's SQLAlchemy engine uses SQLite by default only for local development/test convenience. Production must use managed PostgreSQL, migrations, backups and restore tests. Do not call `Base.metadata.create_all` in production.

## Authentication configuration

Patient routes fail closed until a verified OIDC provider is configured. Set these server-side environment variables from the selected provider:

- `AUTH_ISSUER`
- `AUTH_AUDIENCE`
- `AUTH_JWKS_URL`

The API validates signed JWTs using the provider JWKS, issuer, audience, expiry and subject. The application maps the immutable verified `sub` claim to an internal patient account. This service does not send OTP messages; choose and configure a phone-verification provider that issues the expected OIDC-compatible tokens. Validate phone verification and account recovery with that provider before a pilot.

## Patient routes

- `GET /v1/profile/me`
- `PUT /v1/profile/me`
- `POST /v1/pregnancies` — provide `lmp_date` or `clinician_confirmed_edd`; if both are supplied, the clinician-confirmed EDD takes precedence and the LMP is retained
- `GET /v1/pregnancies/current`
- `GET /v1/pregnancies/current/progress`
- `POST/GET /v1/reminders`, `PATCH/DELETE /v1/reminders/{reminder_id}`
- `POST/GET /v1/newborns`
- `POST /v1/pregnancies/current/complete`, `GET /v1/postpartum/current`
- `POST /v1/records/upload-intents`, `POST /v1/records/{record_id}/complete`, `GET/DELETE /v1/records`

Every patient route derives ownership from the verified token. The client cannot select an arbitrary account ID.

## Existing estimate endpoint

`POST /v1/pregnancy/progress` calculates an LMP-based estimate from explicit dates. It is not a clinical assessment and does not persist patient information.

## Tests

```powershell
pip install -r requirements.txt
$env:PYTHONPATH = "."
pytest
```

Use synthetic data only. Never commit real patient information, tokens, secrets, or production database exports.


## Private medical record storage

The record vault uses an S3-compatible private bucket. Configure `S3_ENDPOINT_URL`, `S3_REGION`, `S3_BUCKET`, `S3_ACCESS_KEY_ID`, and `S3_SECRET_ACCESS_KEY` on the server only. Keep public access blocked and configure provider-managed encryption, CORS restricted to the deployed web/mobile origins, lifecycle controls and backups.

Uploads are limited to PDF/JPEG/PNG and 10 MB. The API issues five-minute presigned PUT URLs and verifies declared size, content type and file signature after upload. Uploaded objects remain in `pending_scan`; no download endpoint is available until a malware scanner has approved the file. Do not bypass this quarantine.


## Patient data rights

- `GET /v1/account/export` exports profile, pregnancy, reminder, newborn, postpartum and record metadata as JSON.
- `DELETE /v1/account/me` requires the exact confirmation phrase `DELETE MY SUHAYA ACCOUNT`, deletes patient-owned data and deactivates app access.

The deletion endpoint does not delete the external identity-provider account. Its response explicitly flags that remaining action. Production must add and verify provider-side account deletion, backup retention handling, and legally reviewed audit retention before claiming complete erasure.
