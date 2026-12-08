from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from app.models import AuditEvent, Base, PatientAccount


def test_audit_event_stores_route_template_without_health_payload():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    with Session(engine) as session:
        account = PatientAccount(auth_subject="test-provider|audit-user-001")
        session.add(account)
        session.flush()
        session.add(AuditEvent(
            account_id=account.id,
            event_type="GET /v1/profile/me",
            request_id="test-request-001",
        ))
        session.commit()
        event = session.scalar(select(AuditEvent))
        assert event is not None
        assert event.event_type == "GET /v1/profile/me"
        assert event.request_id == "test-request-001"
