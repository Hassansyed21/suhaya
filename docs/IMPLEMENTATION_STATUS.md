# Suhaya implementation status

Last updated: 2026-12-09

## Repository state

- PR #3 (Phase 3 patient data foundation), PR #4 (web experience), PR #5 (authenticated patient API), and consolidated PR #14 are merged into `main`.
- Phase PRs #6–#13 were closed as superseded by the consolidated PR #14.
- The default branch now contains the integrated work through Phase 13.

## Implemented foundations

### Web
- React + TypeScript + Vite + Tailwind patient preview.
- Full-screen photographic Suhaya introduction with a pointer spotlight, glass navigation and warm editorial visual system.
- Patient dashboard, journey, learn, records and profile views.
- English, Hindi, Kannada and Tamil UI copy; the remaining 19 listed language options are registered but disabled pending translation/review.

### Mobile
- Flutter Android/iOS patient preview.
- Home, Journey, Learn, Records and Profile tabs.
- Widget tests and a token-provider based API transport.
- Flutter web build target for CI.

### Backend
- FastAPI and SQLAlchemy models.
- Alembic migrations 0001–0005: patient foundation, family support, medical records, clinical content and audit events.
- OIDC/JWKS token verification boundary that fails closed until configured.
- Owner-scoped profile, pregnancy, reminders, newborn, postpartum and medical-record metadata APIs.
- Private S3-compatible upload intent and quarantine flow.
- Approved-content-only publishing endpoint.
- Patient JSON export and explicit account deactivation/data deletion endpoint.
- Privacy-minimised access audit trail.

### Deployment
- Non-root API Docker image.
- Docker Compose PostgreSQL + API local stack.
- Cloudflare Pages deploy workflow for the React web client.

## CI evidence

The following GitHub Actions runs completed successfully on the merged release commit or its exact implementation branches:

- Web production build: run 48136909893.
- Flutter analysis, widget tests and Flutter web release build: run 48137257499.
- Backend tests plus full Alembic migration chain against SQLite: run 48138712368.
- Docker Compose configuration validation and API image build: run 48139112575.

These checks do not replace live PostgreSQL, object-storage, identity-provider, Android/iOS device, accessibility, security or clinical validation.

## Not production-ready yet

1. Select/configure a real phone OTP identity provider and verify its tokens against the backend.
2. Configure production PostgreSQL, backups, restore drills and secret management.
3. Configure a private S3/R2 bucket and test presigned uploads.
4. Add malware scanning and a safe quarantine-to-available workflow before enabling downloads.
5. Add notification delivery (FCM/APNs) and a scheduler for reminders.
6. Integrate provider-side identity deletion with account deletion.
7. Add clinical content, source references, clinician approval and language-by-language clinical translation review.
8. Complete all 22 languages, including Urdu/Kashmiri RTL layout.
9. Complete Indian privacy/legal review, threat modelling, penetration testing and incident response.
10. Configure Cloudflare account/project/domain and deploy; build/sign/test Android and iOS releases.

Cloudflare deployment was attempted automatically after the merge. The React build succeeded, but deployment stopped because the repository variable `CLOUDFLARE_PAGES_PROJECT` and Cloudflare credentials are not configured. Set the documented GitHub Actions secrets/variables and rerun the workflow to publish the web preview.

No real patient information should be used in the current preview.
