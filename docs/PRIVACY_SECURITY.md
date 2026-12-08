# Suhaya — Privacy and Security Baseline

## Privacy by design

Maternal and newborn health information is highly sensitive. Collect only what is necessary for a stated feature, explain why it is needed, and provide meaningful patient control over access, correction, export, and deletion subject to applicable legal obligations.

## India-specific legal review

Obtain qualified advice on the Digital Personal Data Protection Act, 2023, the rules and notifications in force at launch, applicable commencement timelines, and other relevant health, consumer, information-technology, and child-data requirements. A generic consent screen does not establish compliance.

## Minimum controls

- Clear purpose-specific notices and consent records.
- Secure authentication, session expiry, recovery protections, and rate limits.
- Server-side patient ownership checks for every read/write operation.
- TLS in transit and encryption at rest with managed key controls.
- Private object storage and short-lived authorised file access.
- File type/size validation and malware scanning.
- Audit logs for sensitive access and administrative actions.
- Data minimisation and retention/deletion schedules.
- Data export and account deletion workflows.
- Tested backups, restore procedures, incident response, and access reviews.
- Redaction of health information, phone numbers, tokens, and document names from logs/analytics.
- No sensitive health details in public URLs, advertising systems, or notification previews by default.

## Development rules

Use synthetic data only in development, CI, demos, and screenshots. Never commit patient data, credentials, private keys, production exports, or API keys. Keep secrets in an approved secret manager. Separate environment credentials/storage. Require review for changes to authentication, permissions, file handling, consent, and deletion. Test cross-user access denial and unauthorised file retrieval.

## Threat model

Consider account takeover, insecure direct object references, lost devices, caregiver misuse, malicious uploads, leaked signed URLs, notification disclosure, backup exposure, insider access, supply-chain compromise, and denial-of-service.

## Launch checklist

- [ ] Data inventory and purpose mapping approved.
- [ ] Privacy notice and consent language legally reviewed.
- [ ] Retention, export, correction, and deletion tested.
- [ ] Access-control and tenant-isolation tests pass.
- [ ] Upload scanning and private storage verified.
- [ ] Encryption/key-management review complete.
- [ ] Logging and analytics privacy review complete.
- [ ] Backup restore and incident-response exercises complete.
- [ ] Vulnerability assessment / penetration test complete.
- [ ] Applicable regulatory and institutional approvals confirmed.
