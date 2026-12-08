# Suhaya — Technical Architecture

## 1. Goals

Patient privacy, separation of concerns, safe record handling, localization, reliability, and an architecture that does not prematurely introduce AI or complex clinical decision support.

## 2. Proposed stack

- Mobile: Flutter for Android and iOS.
- Web: React + TypeScript + Vite + Tailwind CSS (patient web preview).
- API: Python FastAPI with versioned REST endpoints.
- Database: PostgreSQL.
- Files: private encrypted object storage with short-lived authorised access.
- Notifications: Firebase Cloud Messaging and Apple Push Notification service.
- Edge/web: Cloudflare for public web delivery, DNS, and edge protection. Do not expose private medical objects through public buckets or public cache rules.
- Authentication: managed identity provider or a carefully reviewed implementation with secure phone verification, short-lived access tokens, refresh-token rotation, and account recovery controls.

These are proposed choices, not evidence of an existing implementation.

## 3. Backend modules

Authentication/session management; patient profile and consent; pregnancy/events; medical records/file metadata; measurements; reminders/notifications; clinical content/translations; postpartum; newborn/vaccination reminders; audit events; data export/deletion.

## 4. Suggested data entities

`users`, `patient_profiles`, `pregnancies`, `pregnancy_events`, `medical_records`, `health_measurements`, `reminders`, `nutrition_logs`, `content_items`, `content_translations`, `content_reviews`, `postpartum_records`, `newborn_profiles`, `vaccination_reminders`, `consent_records`, and `audit_logs`.

Every patient-owned record needs an owner relationship and server-side authorisation. Avoid duplicating sensitive fields across services.

## 5. Illustrative API surface

All routes require authentication, validation, authorisation, rate limits, and audit coverage:

- OIDC/JWKS token verification is implemented as a provider-neutral backend boundary; OTP delivery and provider configuration remain external setup tasks.
- `GET/PATCH /v1/profile/me`
- `POST /v1/pregnancies`, `GET /v1/pregnancies/current`, `GET /v1/pregnancies/current/progress`
- `POST /v1/records/upload-intents`, `POST /v1/records/{record_id}/complete`, `GET/DELETE /v1/records`
- `POST/GET/PATCH/DELETE /v1/reminders`, `GET /v1/content` (approved translations only)
- `POST /v1/newborns`, `GET /v1/postpartum`

## 6. Security boundaries

- Enforce ownership and authorisation in the API, never only in the client.
- Use TLS in transit and encryption at rest.
- Keep uploaded records private; issue narrowly scoped, short-lived access.
- Validate actual file type, size, and content; scan uploads before availability.
- Keep secrets out of source control and client bundles.
- Redact health information and tokens from logs.
- Apply rate limits, audit logging, tested backup/restore, and separate dev/staging/prod environments.

## 7. Repository layout

```text
apps/mobile/              Flutter client
apps/web/                 React + TypeScript + Vite + Tailwind client
backend/                  FastAPI service
clinical-content/pregnancy/
clinical-content/nutrition/
clinical-content/postpartum/
clinical-content/newborn/
clinical-content/translations/
docs/
infrastructure/
```

## 8. Implementation order

Establish conventions, environment examples, API health endpoint, migrations, authentication/authorisation, and automated tests. Implement pregnancy date calculations only after date provenance and clinical review requirements are agreed. Use synthetic data only.
