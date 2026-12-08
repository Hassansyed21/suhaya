"""Authenticated, owner-scoped patient profile and pregnancy routes."""
from datetime import date, datetime, timezone
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import get_current_account
from app.database import get_db
from app.domain.pregnancy import calculate_pregnancy_progress
from app.models import PatientAccount, PatientProfile, Pregnancy
from app.schemas import (
    PatientProfileResponse, PatientProfileUpdate, PregnancyCreateRequest,
    PregnancyProgressResponse, PregnancyResponse,
)

router = APIRouter(prefix="/v1", tags=["patient"])


@router.get("/profile/me", response_model=PatientProfileResponse)
def read_my_profile(
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    profile = db.get(PatientProfile, account.id)
    if profile is None:
        return PatientProfileResponse(
            display_name=None, preferred_language="en",
            consent_version=None, consent_accepted_at=None,
        )
    return profile


@router.put("/profile/me", response_model=PatientProfileResponse)
def update_my_profile(
    payload: PatientProfileUpdate,
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    profile = db.get(PatientProfile, account.id)
    if profile is None:
        profile = PatientProfile(account_id=account.id)
        db.add(profile)
    profile.display_name = payload.display_name
    profile.preferred_language = payload.preferred_language
    if payload.consent_accepted:
        if not payload.consent_version:
            raise HTTPException(422, "consent_version is required when accepting consent.")
        profile.consent_version = payload.consent_version
        profile.consent_accepted_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(profile)
    return profile


@router.post("/pregnancies", response_model=PregnancyResponse, status_code=status.HTTP_201_CREATED)
def create_my_pregnancy(
    payload: PregnancyCreateRequest,
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    if (payload.lmp_date is None) == (payload.clinician_confirmed_edd is None):
        raise HTTPException(422, "Provide exactly one of lmp_date or clinician_confirmed_edd.")
    today = date.today()
    if payload.lmp_date:
        if payload.lmp_date > today:
            raise HTTPException(422, "LMP date cannot be in the future.")
        due_date = calculate_pregnancy_progress(payload.lmp_date, today).estimated_due_date
        basis = "lmp_estimate"
    else:
        due_date = payload.clinician_confirmed_edd
        basis = "clinician_confirmed_edd"
        if due_date <= today:
            raise HTTPException(422, "Clinician-confirmed due date must be in the future for an active pregnancy.")
    if due_date <= today:
        raise HTTPException(422, "This due date is in the past. Use the postpartum journey instead of creating an active pregnancy.")

    existing = db.scalar(select(Pregnancy).where(
        Pregnancy.account_id == account.id, Pregnancy.status == "active"
    ))
    if existing:
        raise HTTPException(409, "An active pregnancy already exists. Update or complete it before adding another.")
    pregnancy = Pregnancy(
        account_id=account.id,
        lmp_date=payload.lmp_date,
        due_date=due_date,
        date_basis=basis,
        status="active",
    )
    db.add(pregnancy)
    db.commit()
    db.refresh(pregnancy)
    return pregnancy


def _my_active_pregnancy(db: Session, account_id: UUID) -> Pregnancy:
    pregnancy = db.scalar(select(Pregnancy).where(
        Pregnancy.account_id == account_id, Pregnancy.status == "active"
    ).order_by(Pregnancy.created_at.desc()))
    if pregnancy is None:
        raise HTTPException(404, "No active pregnancy profile was found.")
    return pregnancy


@router.get("/pregnancies/current", response_model=PregnancyResponse)
def read_my_current_pregnancy(
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    return _my_active_pregnancy(db, account.id)


@router.get("/pregnancies/current/progress", response_model=PregnancyProgressResponse)
def read_my_pregnancy_progress(
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    pregnancy = _my_active_pregnancy(db, account.id)
    today = date.today()
    if pregnancy.lmp_date:
        progress = calculate_pregnancy_progress(pregnancy.lmp_date, today)
        weeks, days = progress.gestational_weeks, progress.gestational_days
    else:
        elapsed = 280 - (pregnancy.due_date - today).days
        weeks, days = divmod(max(0, elapsed), 7)
    return PregnancyProgressResponse(
        gestational_weeks=weeks,
        gestational_days=days,
        estimated_due_date=pregnancy.due_date,
        date_basis=pregnancy.date_basis,
    )
