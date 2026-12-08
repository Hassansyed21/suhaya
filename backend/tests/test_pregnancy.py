from datetime import date

import pytest
from fastapi.testclient import TestClient

from app.domain.pregnancy import calculate_pregnancy_progress
from app.main import app

client = TestClient(app)


def test_calculates_zero_days_on_lmp():
    result = calculate_pregnancy_progress(date(2026, 1, 1), date(2026, 1, 1))
    assert (result.gestational_weeks, result.gestational_days) == (0, 0)
    assert result.estimated_due_date == date(2026, 10, 8)


def test_calculates_weeks_and_remaining_days():
    result = calculate_pregnancy_progress(date(2026, 1, 1), date(2026, 1, 18))
    assert (result.gestational_weeks, result.gestational_days) == (2, 3)


def test_leap_year_edd_calculation():
    result = calculate_pregnancy_progress(date(2024, 2, 1), date(2024, 3, 1))
    assert result.estimated_due_date == date(2024, 11, 7)


def test_rejects_lmp_after_calculation_date():
    with pytest.raises(ValueError):
        calculate_pregnancy_progress(date(2026, 2, 1), date(2026, 1, 31))


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_pregnancy_endpoint_returns_estimate_label():
    response = client.post(
        "/v1/pregnancy/progress",
        json={"lmp_date": "2026-01-01", "as_of_date": "2026-01-18"},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["gestational_weeks"] == 2
    assert body["gestational_days"] == 3
    assert body["estimated_due_date"] == "2026-10-08"
    assert body["date_basis"] == "lmp_estimate"
    assert "not a clinical assessment" in body["disclaimer"]


def test_pregnancy_endpoint_rejects_future_lmp():
    response = client.post(
        "/v1/pregnancy/progress",
        json={"lmp_date": "2026-02-01", "as_of_date": "2026-01-31"},
    )
    assert response.status_code == 422
