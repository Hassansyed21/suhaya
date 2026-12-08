# Phase 8 — Clinical content and localization foundation

## Content governance and API

- Clinical source items include source citation, reviewer, reviewer role, version, review timestamp and review-due timestamp.
- Translations are versioned separately by language and require their own reviewer and approval timestamp.
- The patient API returns only source-approved and translation-approved content.
- Expired review windows are excluded from patient results.
- No clinical content is seeded or published by this phase.

## API

- `GET /v1/content?language=en`
- Optional category filter: `GET /v1/content?language=kn&category=nutrition`

The API is intentionally empty until clinical source content and translations are reviewed and approved.

## Localization

- All 22 Eighth Schedule language options are registered in the web client.
- English, Hindi, Kannada and Tamil have initial translated UI copy.
- Other languages are disabled and clearly labelled as coming soon.
- Full translation requires native-language review, script and accessibility testing, date/number formatting, and clinical review for health content.
- RTL layout support for Urdu and Kashmiri still needs dedicated design and testing.

## Governance references

See `clinical-content/README.md` and `docs/LOCALIZATION.md`. Do not publish clinical advice from unreviewed drafts or automated translations.
