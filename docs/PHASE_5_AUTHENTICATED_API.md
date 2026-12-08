# Phase 5 — Authenticated patient API

## Implemented
- OIDC/JWKS bearer-token verification using issuer, audience, signature, expiry and required-claim checks.
- Fail-closed behaviour: patient endpoints return service unavailable until a real identity provider is configured.
- Internal patient account mapping from the verified immutable token subject.
- Owner-scoped profile read/update and pregnancy create/read/progress routes.
- Duplicate active-pregnancy prevention.
- Explicit date provenance for LMP estimate versus clinician-confirmed EDD.
- Synthetic route tests for missing authentication configuration.

## Routes
- `GET /v1/profile/me`
- `PUT /v1/profile/me`
- `POST /v1/pregnancies`
- `GET /v1/pregnancies/current`
- `GET /v1/pregnancies/current/progress`

Every route obtains the patient identity from a verified bearer token. No client-supplied account identifier is used for authorisation.

## Provider setup required
This implementation is provider-neutral and does not send OTP messages itself. Before deployment, select a provider that supports phone verification and OIDC/OAuth2 access tokens, configure `AUTH_ISSUER`, `AUTH_AUDIENCE`, and `AUTH_JWKS_URL`, and validate the provider's phone-verification claims and account-recovery policy. Do not treat an unverified phone claim as proof of identity.

## Remaining production gates
- Add and run Alembic migrations against PostgreSQL.
- Configure and test the selected identity provider and phone OTP flow.
- Add rate limiting at the edge/API gateway, security event audit trail, and account recovery.
- Complete consent wording, data export/deletion, privacy/legal review and threat modelling.
- Add integration tests with a local PostgreSQL service and real test issuer.
- Never enter real patient data into the current frontend preview.
