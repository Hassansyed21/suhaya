# Phase 6 — Postpartum, newborn and reminders

## Implemented API capabilities

- Patient-owned reminders with categories for appointment, personal, wellbeing and user-entered medication reminders.
- Reminder list, create, complete/uncomplete and delete operations.
- Newborn profile creation and listing, scoped to the authenticated patient.
- Pregnancy completion flow that records delivery date and transitions the pregnancy to completed.
- Postpartum record retrieval.
- Alembic migration `0002_family_support`.

## Routes

- `POST/GET /v1/reminders`
- `PATCH /v1/reminders/{reminder_id}`
- `DELETE /v1/reminders/{reminder_id}`
- `POST/GET /v1/newborns`
- `POST /v1/pregnancies/current/complete`
- `GET /v1/postpartum/current`

## Safety boundaries

- Reminders are stored but no SMS, push or email delivery service is connected yet.
- Medication reminders are patient-entered prompts only. Suhaya does not generate doses, prescribe, or advise starting/stopping medication.
- No vaccination schedule or clinical newborn growth interpretation is hardcoded. These require current official guidance and clinical review.
- Newborn data is sensitive and remains protected by the same patient account ownership checks.
- Postpartum support content is not yet clinically reviewed.
- All records in the preview remain synthetic; do not use real patient data.

## Before production

Run both Alembic migrations against PostgreSQL, add PostgreSQL integration tests, configure the identity provider, add audit events and rate limits, and complete privacy/legal and clinical governance reviews.
