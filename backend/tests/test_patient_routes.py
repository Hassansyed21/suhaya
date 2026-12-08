"""Route-level safety tests: protected routes fail closed without auth setup."""
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_patient_profile_requires_configured_authentication(monkeypatch):
    monkeypatch.delenv("AUTH_ISSUER", raising=False)
    monkeypatch.delenv("AUTH_AUDIENCE", raising=False)
    monkeypatch.delenv("AUTH_JWKS_URL", raising=False)
    response = client.get("/v1/profile/me")
    assert response.status_code == 503
    assert "authentication is not configured" in response.json()["detail"]


def test_patient_pregnancy_route_requires_configured_authentication(monkeypatch):
    monkeypatch.delenv("AUTH_ISSUER", raising=False)
    monkeypatch.delenv("AUTH_AUDIENCE", raising=False)
    monkeypatch.delenv("AUTH_JWKS_URL", raising=False)
    response = client.get("/v1/pregnancies/current")
    assert response.status_code == 503


def test_reminders_are_protected_when_auth_is_not_configured(monkeypatch):
    monkeypatch.delenv("AUTH_ISSUER", raising=False)
    monkeypatch.delenv("AUTH_AUDIENCE", raising=False)
    monkeypatch.delenv("AUTH_JWKS_URL", raising=False)
    response = client.get("/v1/reminders")
    assert response.status_code == 503


def test_newborns_are_protected_when_auth_is_not_configured(monkeypatch):
    monkeypatch.delenv("AUTH_ISSUER", raising=False)
    monkeypatch.delenv("AUTH_AUDIENCE", raising=False)
    monkeypatch.delenv("AUTH_JWKS_URL", raising=False)
    response = client.get("/v1/newborns")
    assert response.status_code == 503


def test_medical_records_require_authentication(monkeypatch):
    monkeypatch.delenv("AUTH_ISSUER", raising=False)
    monkeypatch.delenv("AUTH_AUDIENCE", raising=False)
    monkeypatch.delenv("AUTH_JWKS_URL", raising=False)
    response = client.get("/v1/records")
    assert response.status_code == 503

# Integrated release validation includes this protected-route regression suite.
