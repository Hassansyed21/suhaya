"""Authenticated, owner-scoped patient profile and pregnancy routes."""
from datetime import date, datetime, timezone
from pathlib import Path
import uuid
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.auth import get_current_account
from app.database import get_db
from app.domain.pregnancy import calculate_pregnancy_progress
from app.models import MedicalRecord, NewbornProfile, PatientAccount, PatientProfile, PatientReminder, Pregnancy, PostpartumRecord
from app.storage import create_upload_url, delete_object, validate_upload, verify_uploaded_object
from app.schemas import (
    PatientProfileResponse, PatientProfileUpdate, PregnancyCreateRequest,
    PregnancyProgressResponse, PregnancyResponse, ReminderCreateRequest,
    ReminderResponse, ReminderCompleteRequest, NewbornCreateRequest,
    NewbornResponse, DeliveryCompleteRequest, PostpartumResponse,
    RecordUploadIntentRequest, RecordUploadIntentResponse, MedicalRecordResponse,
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
    today = date.today()
    if payload.lmp_date and payload.lmp_date > today:
        raise HTTPException(422, "LMP date cannot be in the future.")
    if payload.clinician_confirmed_edd is not None:
        # A clinician-confirmed EDD takes precedence; retain an optional LMP
        # for provenance and patient context without replacing the confirmed date.
        due_date = payload.clinician_confirmed_edd
        basis = "clinician_confirmed_edd"
        if due_date <= today:
            raise HTTPException(422, "Clinician-confirmed due date must be in the future for an active pregnancy.")
    elif payload.lmp_date is not None:
        due_date = calculate_pregnancy_progress(payload.lmp_date, today).estimated_due_date
        basis = "lmp_estimate"
    else:
        raise HTTPException(422, "Provide an LMP date or a clinician-confirmed due date.")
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



@router.post("/records/upload-intents", response_model=RecordUploadIntentResponse, status_code=status.HTTP_201_CREATED)
def create_record_upload_intent(
    payload: RecordUploadIntentRequest,
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    file_name = Path(payload.file_name).name.strip()
    if not file_name or file_name in {".", ".."}:
        raise HTTPException(422, "A valid file name is required.")
    suffix, _magic = validate_upload(file_name, payload.content_type, payload.size_bytes)
    record_id = uuid.uuid4()
    object_key = f"patients/{account.id}/records/{record_id}{suffix}"
    upload_url = create_upload_url(object_key, payload.content_type, payload.size_bytes)
    record = MedicalRecord(
        id=record_id,
        account_id=account.id,
        record_type=payload.record_type,
        file_name=file_name,
        object_key=object_key,
        content_type=payload.content_type,
        size_bytes=payload.size_bytes,
        status="pending_upload",
    )
    db.add(record)
    db.commit()
    return RecordUploadIntentResponse(
        record_id=record_id,
        upload_url=upload_url,
        required_headers={"Content-Type": payload.content_type},
    )


@router.post("/records/{record_id}/complete", response_model=MedicalRecordResponse)
def complete_record_upload(
    record_id: UUID,
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    record = db.scalar(select(MedicalRecord).where(
        MedicalRecord.id == record_id,
        MedicalRecord.account_id == account.id,
    ))
    if record is None:
        raise HTTPException(404, "Medical record not found.")
    if record.status != "pending_upload":
        raise HTTPException(409, "This upload is not awaiting completion.")
    _suffix, magic = validate_upload(record.file_name, record.content_type, record.size_bytes)
    try:
        valid = verify_uploaded_object(record.object_key, record.content_type, record.size_bytes, magic)
    except Exception as exc:
        raise HTTPException(409, "The uploaded file is not available or could not be verified yet.") from exc
    if not valid:
        delete_object(record.object_key)
        record.status = "rejected"
        db.commit()
        raise HTTPException(422, "Uploaded file did not match its declared type or size.")
    # Quarantine until a malware scanner has been integrated and has cleared it.
    record.status = "pending_scan"
    db.commit()
    db.refresh(record)
    return record


@router.get("/records", response_model=list[MedicalRecordResponse])
def list_my_records(
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    return list(db.scalars(
        select(MedicalRecord)
        .where(MedicalRecord.account_id == account.id)
        .order_by(MedicalRecord.created_at.desc())
    ))


@router.delete("/records/{record_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_my_record(
    record_id: UUID,
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    record = db.scalar(select(MedicalRecord).where(
        MedicalRecord.id == record_id,
        MedicalRecord.account_id == account.id,
    ))
    if record is None:
        raise HTTPException(404, "Medical record not found.")
    delete_object(record.object_key)
    db.delete(record)
    db.commit()
