# Suhaya Web — preview client

A responsive React + TypeScript + Vite + Tailwind CSS patient experience prototype.

## Run locally

```bash
cd apps/web
npm install
npm run dev
```

Production build:

```bash
npm run build
npm run preview
```

## Current experience

- Responsive patient navigation and mobile menu.
- Warm, editorial wellness visual system.
- Sample pregnancy journey dashboard and timeline.
- Learn/library page, records landing page, profile preferences.
- Browser-session reminder interaction and daily checklist.
- Language selector preview (English, Hindi, Kannada, Tamil).

## Preview limitations

This is a front-end prototype. The profile, pregnancy progress, reminders, content and records use sample/static content or browser-session state. No account authentication, patient API integration, secure file upload, persistent database, push notifications, or clinical content approval is connected. Do not enter real patient information. Language selection changes the preference control only; full translation catalogues and clinical translation review are not yet integrated.

## Safety

The displayed week and profile are clearly sample data, not patient-specific health information. The app does not diagnose, assess symptoms, interpret scans, or provide treatment recommendations.


## Localization preview

The language catalogue registers English and all 22 Eighth Schedule languages. UI copy is currently translated for English, Hindi, Kannada and Tamil. Other languages remain disabled and labelled as coming soon; do not represent them as complete translations. Full screen-by-screen and clinical-content translation requires native-language and qualified clinical review.

## Content publication

The backend content endpoint returns only content with an approved source record and an approved translation whose review window has not expired. The repository contains no published clinical articles by default. The current dashboard cards are illustrative preview content, not reviewed medical guidance.


## API client integration boundary

A typed client is available at `src/lib/api.ts`. An identity SDK must call `configureSuhayaApi(async () => freshAccessToken)` after successful sign-in. The client requests a fresh token for each call and does not store tokens in browser storage. Set `VITE_API_BASE_URL` to the API origin. The current UI remains a sample preview until a real identity provider and consent onboarding are configured.
