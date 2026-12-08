# Phase 7 — Private medical record vault

## Implemented

- Patient-owned medical record metadata model.
- S3-compatible private object-storage adapter for AWS S3 or Cloudflare R2.
- Short-lived (5-minute) presigned upload URLs bound to object key, content type and expected content length.
- Accepted types: PDF, JPEG and PNG, with a 10 MB limit.
- Upload completion checks object size, content type and file signature.
- Patient-owned record listing and deletion.
- Alembic migration `0003_medical_records`.

## Routes

- `POST /v1/records/upload-intents`
- `POST /v1/records/{record_id}/complete`
- `GET /v1/records`
- `DELETE /v1/records/{record_id}`

The API never returns public object URLs or direct download links.

## Quarantine is intentional

A completed upload is marked `pending_scan`. No download endpoint is exposed and no record is marked available because a malware-scanning service has not yet been connected. This prevents an uploaded file from being treated as safe before scanning. Add a scanner (for example, an isolated ClamAV worker or managed malware-scanning service), a private event-driven processing queue, and a trusted status transition before enabling preview/download.

## Storage configuration

Configure `S3_ENDPOINT_URL`, `S3_REGION`, `S3_BUCKET`, `S3_ACCESS_KEY_ID`, and `S3_SECRET_ACCESS_KEY` only in server-side secrets. The bucket must be private, block public access, enforce encryption at rest, use TLS, and have lifecycle/backup controls. Configure CORS to allow only the deployed app origins and required PUT headers. Never place credentials in the browser bundle.

## Still required before real patient files

- Malware scanning and quarantine worker.
- Verified authentication provider and PostgreSQL migration deployment.
- Short-lived authenticated download endpoint after scan approval.
- File-retention and deletion policy, audit trail, backup/restore test.
- Security assessment and privacy/legal approval.
- Test signed uploads, size enforcement, content signatures, ownership isolation and deletion against a staging bucket.
