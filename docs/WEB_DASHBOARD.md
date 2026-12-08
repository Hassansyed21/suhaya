# Patient dashboard — UX and implementation notes

## Current slice

The web prototype provides a responsive patient overview with a pregnancy progress panel, due-date provenance, gentle supportive content, timeline placeholders, and a temporary reminder interaction.

## Date handling

- LMP path uses 280 days as a conventional estimate and calculates elapsed gestational days.
- Clinician-provided EDD path derives an estimated gestational age relative to a 280-day pregnancy length for display only.
- When both dates are supplied, the clinician-provided EDD takes precedence for the due-date display.
- Dates are parsed and formatted in UTC calendar dates to avoid local timezone shifts.
- Invalid/future LMP and past EDD values are rejected in the prototype.
- These calculations are not a clinical assessment. Irregular cycles, assisted conception, uncertain dates, and clinical findings may affect dating; users should follow their clinician's assessment.

## Next engineering work

1. Replace prototype-only state with authenticated patient APIs and server-side persistence.
2. Add consent, account recovery, profile, and language preference flows.
3. Add clinician-confirmed EDD provenance and edit history to the data model.
4. Add secure record vault with private object storage and upload scanning.
5. Replace placeholder milestones with clinically reviewed, versioned content.
6. Add localization and accessibility testing with patients and qualified reviewers.

## Safety review required

Before use with real patients, validate all date logic and copy with qualified obstetric reviewers, complete privacy/security review, and test across supported devices and languages. Do not use this prototype for clinical decisions.
