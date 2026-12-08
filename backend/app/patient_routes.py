"""Authenticated, owner-scoped patient profile and pregnancy routes."""
from datetime import date, datetime, timezone
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import get_current_account
from app.database import get_db
from app.domain.pregnancy import calculate_pregnancy_progress
from app.models import NewbornProfile, PatientAccount, PatientProfile, PatientReminder, Pregnancy, PostpartumRecord
from app.schemas import (
    PatientProfileResponse, PatientProfileUpdate, PregnancyCreateRequest,
    PregnancyProgressResponse, PregnancyResponse, ReminderCreateRequest, ReminderResponse,\n    ReminderCompleteRequest, NewbornCreateRequest, NewbornResponse,\n    DeliveryCompleteRequest, PostpartumResponse,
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



@router.post("/reminders", response_model=ReminderResponse, status_code=status.HTTP_201_CREATED)
def create_my_reminder(
    payload: ReminderCreateRequest,
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    reminder = PatientReminder(
        account_id=account.id,
        title=payload.title,
        category=payload.category,
        remind_at=payload.remind_at,
    )
    db.add(reminder)
    db.commit()
    db.refresh(reminder)
    return reminder


@router.get("/reminders", response_model=list[ReminderResponse])
def list_my_reminders(
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    return list(db.scalars(
        select(PatientReminder)
        .where(PatientReminder.account_id == account.id)
        .order_by(PatientReminder.remind_at.asc())
    ))


@router.patch("/reminders/{reminder_id}", response_model=ReminderResponse)
def update_my_reminder(
    reminder_id: UUID,
    payload: ReminderCompleteRequest,
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    reminder = db.scalar(select(PatientReminder).where(
        PatientReminder.id == reminder_id,
        PatientReminder.account_id == account.id,
    ))
    if reminder is None:
        raise HTTPException(404, "Reminder not found.")
    reminder.is_completed = payload.is_completed
    db.commit()
    db.refresh(reminder)
    return reminder


@router.delete("/reminders/{reminder_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_my_reminder(
    reminder_id: UUID,
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    reminder = db.scalar(select(PatientReminder).where(
        PatientReminder.id == reminder_id,
        PatientReminder.account_id == account.id,
    ))
    if reminder is None:
        raise HTTPException(404, "Reminder not found.")
    db.delete(reminder)
    db.commit()


@router.post("/newborns", response_model=NewbornResponse, status_code=status.HTTP_201_CREATED)
def create_my_newborn(
    payload: NewbornCreateRequest,
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    if payload.date_of_birth > date.today():
        raise HTTPException(422, "Date of birth cannot be in the future.")
    newborn = NewbornProfile(
        account_id=account.id,
        display_name=payload.display_name,
        date_of_birth=payload.date_of_birth,
    )
    db.add(newborn)
    db.commit()
    db.refresh(newborn)
    return newborn


@router.get("/newborns", response_model=list[NewbornResponse])
def list_my_newborns(
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    return list(db.scalars(
        select(NewbornProfile)
        .where(NewbornProfile.account_id == account.id)
        .order_by(NewbornProfile.date_of_birth.desc())
    ))


@router.post("/pregnancies/current/complete", response_model=PostpartumResponse, status_code=status.HTTP_201_CREATED)
def complete_my_pregnancy(
    payload: DeliveryCompleteRequest,
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    if payload.delivery_date > date.today():
        raise HTTPException(422, "Delivery date cannot be in the future.")
    pregnancy = _my_active_pregnancy(db, account.id)
    if pregnancy.lmp_date and payload.delivery_date < pregnancy.lmp_date:
        raise HTTPException(422, "Delivery date cannot be before the recorded LMP.")
    pregnancy.status = "completed"
    postpartum = PostpartumRecord(
        account_id=account.id,
        pregnancy_id=pregnancy.id,
        delivery_date=payload.delivery_date,
    )
    db.add(postpartum)
    db.commit()
    db.refresh(postpartum)
    return postpartum


@router.get("/postpartum/current", response_model=PostpartumResponse)
def read_my_postpartum(
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    postpartum = db.scalar(select(PostpartumRecord).where(
        PostpartumRecord.account_id == account.id
    ).order_by(PostpartumRecord.delivery_date.desc()))
    if postpartum is None:
        raise HTTPException(404, "No postpartum record was found.")
    return postpartum
