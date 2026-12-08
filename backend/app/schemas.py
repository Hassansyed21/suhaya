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


from typing import Literal


class ReminderCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: str = Field(min_length=1, max_length=120)
    category: Literal["appointment", "personal", "wellbeing", "medication"] = "personal"
    remind_at: datetime

    @field_validator("title")
    @classmethod
    def clean_title(cls, value: str) -> str:
        return value.strip()

    @field_validator("remind_at")
    @classmethod
    def require_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("remind_at must include a timezone offset.")
        return value


class ReminderResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    title: str
    category: str
    remind_at: datetime
    is_completed: bool
    created_at: datetime


class ReminderCompleteRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    is_completed: bool


class NewbornCreateRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    display_name: str | None = Field(default=None, max_length=80)
    date_of_birth: date


class NewbornResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    display_name: str | None
    date_of_birth: date
    created_at: datetime


class DeliveryCompleteRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    delivery_date: date


class PostpartumResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    pregnancy_id: UUID
    delivery_date: date
    created_at: datetime


class RecordUploadIntentRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    file_name: str = Field(min_length=1, max_length=180)
    content_type: str = Field(min_length=3, max_length=80)
    size_bytes: int = Field(gt=0, le=10 * 1024 * 1024)
    record_type: Literal["ultrasound", "lab_report", "prescription", "antenatal", "other"] = "other"


class RecordUploadIntentResponse(BaseModel):
    record_id: UUID
    upload_url: str
    method: str = "PUT"
    expires_in_seconds: int = 300
    required_headers: dict[str, str]


class MedicalRecordResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    record_type: str
    file_name: str
    content_type: str
    size_bytes: int
    status: str
    created_at: datetime


class ClinicalContentResponse(BaseModel):
    slug: str
    category: str
    version: int
    title: str
    body_markdown: str
    source_title: str
    source_url: str | None
    reviewed_at: datetime


class AccountDeletionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    confirmation: Literal["DELETE MY SUHAYA ACCOUNT"]


class AccountDeletionResponse(BaseModel):
    status: str
    patient_data_deleted: bool
    external_identity_deletion_required: bool
    message: str
