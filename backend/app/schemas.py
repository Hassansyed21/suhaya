"""Strict API request and response schemas."""
from datetime import date, datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class PregnancyProgressRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    lmp_date: date = Field(description="Patient-entered first day of last menstrual period")
    as_of_date: date = Field(description="Date for which gestational age is calculated")


class PregnancyProgressResponse(BaseModel):
    gestational_weeks: int
    gestational_days: int
    estimated_due_date: date
    date_basis: str = "lmp_estimate"
    disclaimer: str = (
        "This is an informational date estimate, not a clinical assessment. "
        "Follow the due date confirmed by your maternity care team."
    )


class PatientProfileUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    display_name: str | None = Field(default=None, max_length=100)
    preferred_language: str = Field(default="en", min_length=2, max_length=16)
    consent_version: str | None = Field(default=None, max_length=32)
    consent_accepted: bool = False

    @field_validator("preferred_language")
    @classmethod
    def normalise_language(cls, value: str) -> str:
        return value.strip().lower()


class PatientProfileResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    display_name: str | None
    preferred_language: str
    consent_version: str | None
    consent_accepted_at: datetime | None


class PregnancyCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    lmp_date: date | None = None
    clinician_confirmed_edd: date | None = None


class PregnancyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    lmp_date: date | None
    due_date: date
    date_basis: str
    status: str
    created_at: datetime
    updated_at: datetime
