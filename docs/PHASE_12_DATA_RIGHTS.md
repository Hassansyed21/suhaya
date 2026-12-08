# Phase 12 — Patient data export and deletion

## Data export

`GET /v1/account/export` returns a portable JSON snapshot of the authenticated patient's profile, pregnancy records, reminders, newborn profiles, postpartum records and medical-record metadata. It does not expose object-storage keys, signed URLs, tokens or medical file contents.

## Account deletion

`DELETE /v1/account/me` requires the exact confirmation phrase `DELETE MY SUHAYA ACCOUNT`.

The endpoint:
1. Deletes patient-owned objects from private storage first.
2. If object deletion fails, leaves database rows intact and returns an error so the patient/support team can retry.
3. Removes patient-owned profile, pregnancy, reminder, newborn, postpartum and medical-record metadata.
4. Deactivates the internal account so a still-valid identity token cannot recreate access.
5. Retains a minimal access audit event.

## External identity-provider action

The external phone/identity-provider account is not deleted by this API. The response explicitly reports that provider-side deletion is still required. Configure a trusted deletion worker or provider administrative integration before launch. Do not claim full account erasure until both the application data and identity-provider record have been deleted and verified.

## Legal and operational review

Retention of minimal security audit events, backups, statutory retention exceptions, deletion timelines, and the user-facing notice require review by qualified privacy/legal counsel under applicable Indian law and rules. This implementation is a technical foundation, not a compliance certification.
