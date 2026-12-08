# Clinical content governance

Suhaya must not publish health content simply because copy has been written or translated. Every patient-facing clinical item must have a traceable source, reviewer, review date, version and expiry/review date.

## Publication requirements

An item may be published only when:
- The original source is authoritative and appropriate for the population and jurisdiction.
- A qualified clinical reviewer has approved the content.
- A source title and source URL/reference are recorded.
- The content has a version and review-due date.
- Each language translation has a separate qualified reviewer and approval timestamp.
- The item is retired or hidden when guidance changes or its review period expires.

The API enforces approved source status and approved translation status, and excludes content whose review date has expired. Draft/unreviewed translations are never returned to patients.

## Required reviewer roles

Use qualified obstetric, paediatric, pharmacy, nutrition and public-health reviewers as appropriate to the subject. Translation reviewers must be fluent in the target language and familiar with the health terminology. Clinical reviewers remain accountable for clinical meaning after translation.

## Initial content taxonomy

- Pregnancy journey and antenatal care
- Nutrition and food safety
- Physical activity, sleep and emotional wellbeing
- Warning signs and when to seek urgent care
- Birth preparation
- Postpartum recovery and feeding support
- Newborn care and immunisation information

## Sources to verify before authoring

Use current Indian Ministry of Health and Family Welfare / NHM guidance, current National Immunization Schedule documents, WHO guidance where applicable, and current state-specific public-health instructions. Record exact edition/version and access date. Do not use old or secondary summaries as the sole authority.

No production clinical content is seeded by this repository change. The content API intentionally returns an empty list until properly reviewed content and translations are approved.
