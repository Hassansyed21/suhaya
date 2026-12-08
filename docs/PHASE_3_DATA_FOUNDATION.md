# Phase 3 — Patient data foundation

## Delivered in this phase

- SQLAlchemy models for patient accounts, patient profiles, and pregnancy records.
- Stable external identity-provider subject mapping; the application database does not store passwords, OTPs, or access tokens.
- Owner relationships and cascading deletion at the account boundary.
- Explicit pregnancy date provenance: `lmp_estimate` versus `clinician_confirmed_edd`.
- Database constraints for accepted provenance and pregnancy status.
- Environment-based database configuration, PostgreSQL-ready and SQLite-compatible for isolated tests.
- Synthetic-data persistence tests.

## Important security boundary

These models are not, by themselves, a secure patient API. Patient-facing read/write routes must not be exposed until a verified phone-authentication provider is configured and every route derives the account identity from a validated server-side token. Never accept an account ID from the client as proof of ownership. Do not log tokens, phone numbers, pregnancy dates, or other health information.

The current API still exposes only the original non-persistent pregnancy calculation endpoint. That endpoint accepts dates for calculation and does not save them.

## Next implementation gate

1. Select and configure a phone OTP identity provider for India.
2. Validate provider tokens server-side and map the immutable provider subject to `PatientAccount.auth_subject`.
3. Add authenticated profile and pregnancy endpoints with owner-scoped queries.
4. Add Alembic migrations and PostgreSQL integration tests.
5. Complete threat modelling, consent copy review, rate limiting, audit events, and privacy/legal review before any pilot.

## UI direction

The patient experience should feel like a calm, premium wellness companion rather than a hospital administration system: warm ivory and sage surfaces, soft terracotta accents, large editorial typography, atmospheric nature/maternal imagery, and restrained frosted-glass navigation. Motion and imagery must remain lightweight, accessible, and respectful; critical pregnancy information must never rely on animation or low-contrast overlays.
