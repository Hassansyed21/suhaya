"""API request and response schemas."""
from datetime import date
from pydantic import BaseModel, ConfigDict, Field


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
        "This is an estimate based on the entered LMP, not a clinical assessment. "
        "A clinician-confirmed due date may differ."
    )
