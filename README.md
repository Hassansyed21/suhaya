# Suhaya

**Growing together, every step.**

Suhaya is a patient-first, multilingual maternal and newborn wellness companion designed for the journey from pregnancy through postpartum recovery and early newborn care.

> **Clinical safety notice:** Suhaya is an educational and organisational companion, not a diagnostic tool or a replacement for an obstetrician, paediatrician, pharmacist, emergency service, or other qualified clinician. It must not diagnose conditions, interpret scans, prescribe treatment, or recommend starting, stopping, or changing medicines.

## Product direction

- **Audience:** pregnant and postpartum patients.
- **Platforms:** Android, iOS, and web.
- **Language ambition:** support for English and India's 22 scheduled languages. Initial pilot languages: English, Hindi, Kannada, and Tamil, subject to qualified translation and clinical review.
- **Core experience:** pregnancy tracking, personal medical-record organisation, reviewed education, nutrition and lifestyle guidance, reminders, postpartum support, and a basic newborn profile.
- **Principles:** patient control, privacy by default, low-bandwidth usability, accessibility, cultural relevance, and transparent clinical limitations.

## Repository status

This repository contains the product foundation and an early patient-facing web preview. It is **not yet a deployed, authenticated, or clinically validated healthcare product**. Use synthetic data only; never commit real patient information.

## Planned structure

```text
apps/mobile/          Flutter Android/iOS client (planned)
apps/web/             React + TypeScript + Vite + Tailwind web client (preview)
backend/              Python FastAPI service (planned)
clinical-content/     Reviewed content and translation workflow
docs/                 Product, architecture, safety, privacy and delivery docs
infrastructure/       Deployment configuration (planned)
```

## MVP scope

1. Patient onboarding, consent, and language preference.
2. Pregnancy tracker with gestational age, trimester, and clearly labelled estimated/clinician-confirmed dates.
3. Patient dashboard and appointment/personal reminders.
4. Private medical-record vault for PDFs and images.
5. Reviewed pregnancy education and culturally relevant nutrition/lifestyle information.
6. Postpartum transition and a basic newborn profile with reminder support.

AI diagnosis, automated risk prediction, scan interpretation, prescribing, telemedicine, clinician dashboards, and e-prescriptions are out of the first MVP.

## Proposed technology

- Flutter (Android/iOS), React + TypeScript + Vite + Tailwind (web preview), Python + FastAPI (API), PostgreSQL (structured data).
- Private encrypted object storage for uploaded records.
- Firebase Cloud Messaging / APNs for notifications.
- Cloudflare for public web DNS/CDN/edge protection; sensitive medical files must remain in appropriately secured private storage.

These choices are proposals and must be validated before production.

## Documentation

- [Product requirements](docs/PRODUCT_REQUIREMENTS.md)
- [Technical architecture](docs/ARCHITECTURE.md)
- [Clinical safety and content governance](docs/CLINICAL_SAFETY.md)
- [Privacy and security baseline](docs/PRIVACY_SECURITY.md)
- [Development roadmap](docs/ROADMAP.md)\n- [Localization workflow](docs/LOCALIZATION.md)\n- [Deployment guide](docs/DEPLOYMENT.md)
- [Implementation status and launch blockers](docs/IMPLEMENTATION_STATUS.md)

## Local development

Run the API and PostgreSQL locally with Docker Compose: `docker compose up --build`. See [deployment guide](docs/DEPLOYMENT.md) for setup and required provider configuration.

## Before any real-world pilot

Complete clinical review, usability/accessibility testing, security assessment, privacy/legal review (including applicable Indian data-protection requirements), incident-response planning, and any required institutional/ethics review.