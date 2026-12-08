# Phase 10 — Web/mobile API client integration foundation

## Delivered

- Typed web API client with request/response models for profile, pregnancy, reminders, newborns and records.
- Typed Flutter HTTP client with a token-provider interface.
- Fresh bearer token requested for each API call; neither client persists access tokens.
- Fail-closed behaviour when no token is supplied.
- Mobile API client tests for bearer header handling and missing-token rejection.
- FastAPI CORS allow-list controlled by server-side `CORS_ORIGINS`.

## Integration contract

The identity provider SDK must provide a verified, fresh access token to the API client. The clients do not implement OTP delivery and do not store tokens in localStorage, sessionStorage or unencrypted preferences.

Set `VITE_API_BASE_URL` for web and configure `CORS_ORIGINS` on the API to the exact deployed app origins. For mobile, configure the API base URL through the app's environment/build configuration.

## Not yet connected to UI

The existing web and Flutter screens remain preview experiences and do not call the patient API. This is intentional until a phone verification provider, consent onboarding and secure session lifecycle are configured. Do not put Firebase/service credentials or backend secrets in client bundles.

## Validation

Web build, backend tests and Flutter widget/API tests are enforced by separate GitHub Actions workflows. Production integration still requires staging identity-provider credentials, PostgreSQL, private object storage, and cross-platform testing.
