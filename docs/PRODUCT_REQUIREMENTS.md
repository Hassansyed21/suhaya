# Suhaya — Product Requirements

## 1. Product goal

Provide a calm, accessible, multilingual companion that helps patients organise information and navigate pregnancy, postpartum recovery, and early newborn care. The product supports informed conversations with qualified healthcare professionals; it does not replace them.

## 2. Users and access model

- Primary user: patient.
- Optional caregiver access may be considered later and must be explicitly invited, scoped, revocable, and auditable by the patient.
- No public patient profiles. No clinician or pharmacy workflow in the MVP.
- Users should be able to access, export, and request deletion of their data, subject to applicable legal obligations.

## 3. Core journeys

### Onboarding
- Phone verification; optional email.
- Preferred language and accessibility settings.
- Select pregnancy, postpartum, or newborn-care journey.
- Capture LMP and/or clinician-provided EDD with source/provenance. Never label an app estimate as clinician-confirmed.
- Collect only necessary information; provide clear purpose-specific notices and consent.

### Pregnancy tracker and dashboard
- Display gestational age in weeks/days, trimester, and estimated due date when supported by inputs.
- Distinguish calculated dates from clinician-confirmed dates.
- Show reviewed milestones, upcoming appointments, personal reminders, recent records, and educational content.
- Allow date correction and explain its effect on estimates.

### Medical-record vault
- Support PDF, JPG, and PNG uploads.
- Categories: ultrasound, laboratory report, prescription, antenatal record, discharge summary, and other.
- Capture date and optional notes; support preview, download, recategorisation, and deletion.
- Use private storage, file validation/scanning, access control, and audit events. Do not diagnose from uploaded documents.

### Nutrition, lifestyle, and education
- Culturally relevant Indian food education, regional foods, and vegetarian/non-vegetarian preferences.
- General hydration, food safety, sleep, wellbeing, and physical-activity education.
- Topics include antenatal care, pregnancy changes, warning signs, birth preparation, breastfeeding, postpartum recovery, and newborn care.
- Complicated pregnancy, allergies, chronic disease, undernutrition, and therapeutic diets require clinician-directed care; the app must not generate treatment diets.
- Each clinical content item needs source, version, intended audience, exclusions, reviewer, approval date, and next review date.

### Reminders and postpartum/newborn
- Appointment, personal, hydration, postpartum follow-up, and newborn vaccination reminders.
- Medication reminders may repeat only a schedule entered by the user or clinician; never generate doses or change a regimen.
- Notification previews must not expose sensitive health details by default.
- Support delivery date, postpartum dashboard, maternal recovery education, breastfeeding information, newborn profile, and reviewed vaccination reminders.

## 4. Localization and accessibility

Architecture must support English and all 22 scheduled Indian languages. Initial pilot: English, Hindi, Kannada, and Tamil. Medical translations require qualified language and clinical review. Support readable typography, screen readers, sufficient contrast, scalable text, simple navigation, and low-bandwidth use. Offline access may be offered for selected non-personal educational content only.

## 5. MVP exclusions

No diagnosis, risk scoring, scan interpretation, automated triage, prescribing, medicine start/stop/dose advice, e-prescriptions, telemedicine, clinician dashboard, or hospital-system integration.

## 6. Success measures

Measure onboarding completion, tracker engagement, reminder engagement, record upload success, language usage, postpartum transition, patient-reported usefulness, content review currency, accessibility defects, and safety/privacy incidents. Analytics must avoid unnecessary health details.

## 7. Release gates

No public pilot until clinical content approval, privacy/legal review, security testing, backup/restore validation, accessibility review, and incident-response procedures are complete.
