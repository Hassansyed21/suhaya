# Phase 11 — Patient API audit trail

## Implemented

Every authenticated patient API request writes an audit event containing:
- Internal patient account ID
- HTTP method and route template (not the raw URL with path identifiers)
- Optional request correlation ID
- UTC timestamp

The audit event does not store request/response bodies, pregnancy dates, file names, tokens, phone numbers, or symptom descriptions.

## Migration

Alembic migration: `0005_audit_events`.

## Operational requirements still open

- Restrict audit-table access to authorised operators.
- Define retention and deletion rules with privacy/legal counsel.
- Export security events to a protected central log platform without health payloads.
- Add alerting for unusual access patterns and account compromise.
- Verify audit writes and backup retention in PostgreSQL staging.
- Add administrative access auditing before any staff-facing features exist.
