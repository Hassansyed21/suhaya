from datetime import datetime, timedelta, timezone

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.pool import StaticPool
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import Session

from app.database import get_db
from app.main import app
from app.models import Base, ClinicalContent, ContentTranslation

client = TestClient(app)


def test_content_api_only_returns_approved_reviewed_translations():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    now = datetime.now(timezone.utc)

    with Session(engine) as session:
        approved = ClinicalContent(
            slug="pregnancy-wellbeing-basics",
            category="wellbeing",
            source_title="Reviewed clinical source",
            source_url="https://example.org/guidance",
            reviewer_name="Clinical Reviewer",
            reviewer_role="Obstetrician",
            reviewed_at=now,
            review_due_at=now + timedelta(days=90),
            version=1,
            status="approved",
        )
        session.add(approved)
        session.flush()
        session.add(ContentTranslation(
            content_id=approved.id,
            language_code="en",
            title="Wellbeing basics",
            body_markdown="Clinically reviewed placeholder copy.",
            reviewer_name="Language Reviewer",
            reviewed_at=now,
            review_status="approved",
        ))
        session.add(ClinicalContent(
            slug="draft-not-for-patients",
            category="pregnancy",
            version=1,
            status="draft",
        ))
        session.commit()

    def override_get_db():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_db] = override_get_db
    try:
        response = client.get("/v1/content?language=en")
    finally:
        app.dependency_overrides.pop(get_db, None)

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 1
    assert body[0]["slug"] == "pregnancy-wellbeing-basics"
    assert body[0]["title"] == "Wellbeing basics"
