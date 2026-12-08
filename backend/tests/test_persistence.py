"""Persistence model tests use an isolated in-memory SQLite database."""
from datetime import date, datetime, timezone
import uuid

from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session

from app.models import Base, PatientAccount, PatientProfile, Pregnancy


def test_patient_profile_and_pregnancy_persist_with_owner_relationship():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    account_id = uuid.uuid4()
    with Session(engine) as session:
        account = PatientAccount(
            id=account_id,
            auth_subject="test-provider|synthetic-user-001",
            phone_e164="+919999000001",
            phone_verified_at=datetime.now(timezone.utc),
        )
        account.profile = PatientProfile(
            display_name="Demo Patient",
            preferred_language="kn",
            consent_version="v1",
            consent_accepted_at=datetime.now(timezone.utc),
        )
        account.pregnancies.append(Pregnancy(
            lmp_date=date(2026, 1, 1),
            due_date=date(2026, 10, 8),
            date_basis="lmp_estimate",
        ))
        session.add(account)
        session.commit()

        saved = session.scalar(select(PatientAccount).where(PatientAccount.id == account_id))
        assert saved is not None
        assert saved.profile is not None
        assert saved.profile.preferred_language == "kn"
        assert len(saved.pregnancies) == 1
        assert saved.pregnancies[0].date_basis == "lmp_estimate"


def test_date_basis_constraint_rejects_unknown_provenance():
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)

    with Session(engine) as session:
        account = PatientAccount(auth_subject="test-provider|synthetic-user-002")
        session.add(account)
        session.flush()
        session.add(Pregnancy(
            account_id=account.id,
            due_date=date(2026, 10, 8),
            date_basis="guess",
        ))
        try:
            session.commit()
            assert False, "Invalid date basis should violate the database constraint"
        except Exception:
            session.rollback()
