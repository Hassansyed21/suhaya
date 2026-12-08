from datetime import date, timedelta
import uuid

from fastapi import Depends
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.auth import get_current_account
from app.database import get_db
from app.main import app
from app.models import Base, PatientAccount, Pregnancy

client = TestClient(app)


def test_clinician_confirmed_edd_takes_precedence_and_keeps_lmp():
    engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
    Base.metadata.create_all(engine)
    account_id = uuid.uuid4()
    today = date.today()
    lmp = today - timedelta(days=80)
    confirmed_edd = today + timedelta(days=150)
    with Session(engine) as session:
        session.add(PatientAccount(id=account_id, auth_subject="edd-provenance-test"))
        session.commit()

    def override_db():
        with Session(engine) as session:
            yield session

    def override_account(db: Session = Depends(get_db)):
        return db.get(PatientAccount, account_id)

    app.dependency_overrides[get_db] = override_db
    app.dependency_overrides[get_current_account] = override_account
    try:
        response = client.post("/v1/pregnancies", json={
            "lmp_date": lmp.isoformat(),
            "clinician_confirmed_edd": confirmed_edd.isoformat(),
        })
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 201
    assert response.json()["due_date"] == confirmed_edd.isoformat()
    assert response.json()["lmp_date"] == lmp.isoformat()
    assert response.json()["date_basis"] == "clinician_confirmed_edd"
