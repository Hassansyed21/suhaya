from datetime import date
import uuid

from fastapi import Depends
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, func, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.auth import get_current_account
from app.database import get_db
from app.main import app
from app.models import AuditEvent, Base, PatientAccount, PatientProfile, Pregnancy

client = TestClient(app)


def _configure_test_db(engine, account_id):
    def override_db():
        with Session(engine) as session:
            yield session

    def override_account(db: Session = Depends(get_db)):
        return db.get(PatientAccount, account_id)

    app.dependency_overrides[get_db] = override_db
    app.dependency_overrides[get_current_account] = override_account


def test_account_export_returns_patient_owned_data():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    account_id = uuid.uuid4()
    with Session(engine) as session:
        account = PatientAccount(id=account_id, auth_subject="export-test-user")
        account.profile = PatientProfile(display_name="Demo", preferred_language="kn")
        session.add(account)
        session.commit()

    _configure_test_db(engine, account_id)
    try:
        response = client.get("/v1/account/export")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json()["profile"]["preferred_language"] == "kn"
    assert response.json()["medical_file_contents_included"] is False


def test_account_deletion_requires_confirmation_and_removes_patient_data():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    account_id = uuid.uuid4()
    with Session(engine) as session:
        account = PatientAccount(id=account_id, auth_subject="delete-test-user")
        account.profile = PatientProfile(display_name="Demo", preferred_language="en")
        account.pregnancies.append(Pregnancy(
            lmp_date=date(2026, 1, 1), due_date=date(2026, 10, 8),
            date_basis="lmp_estimate", status="active",
        ))
        session.add(account)
        session.commit()

    _configure_test_db(engine, account_id)
    try:
        response = client.request(
            "DELETE", "/v1/account/me",
            json={"confirmation": "DELETE MY SUHAYA ACCOUNT"},
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json()["patient_data_deleted"] is True
    assert response.json()["external_identity_deletion_required"] is True
    with Session(engine) as session:
        account = session.get(PatientAccount, account_id)
        assert account is not None and account.is_active is False
        assert session.scalar(select(func.count()).select_from(PatientProfile)) == 0
        assert session.scalar(select(func.count()).select_from(Pregnancy)) == 0
        assert session.scalar(select(func.count()).select_from(AuditEvent)) == 1
