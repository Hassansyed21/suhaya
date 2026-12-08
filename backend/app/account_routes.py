"""Patient data export and explicit account deactivation/deletion flow."""
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import delete
from sqlalchemy.orm import Session

from app.auth import get_current_account
from app.database import get_db
from app.models import (
    AuditEvent, MedicalRecord, NewbornProfile, PatientAccount, PatientProfile,
    PatientReminder, Pregnancy, PostpartumRecord,
)
from app.schemas import AccountDeletionRequest, AccountDeletionResponse
from app.storage import delete_object

router = APIRouter(prefix="/v1/account", tags=["account"])


@router.get("/export")
def export_my_data(
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    """Return a portable JSON export of patient-entered account data."""
    profile = db.get(PatientProfile, account.id)
    pregnancies = list(db.scalars(
        __import__("sqlalchemy").select(Pregnancy).where(Pregnancy.account_id == account.id)
    ))
    reminders = list(db.scalars(
        __import__("sqlalchemy").select(PatientReminder).where(PatientReminder.account_id == account.id)
    ))
    newborns = list(db.scalars(
        __import__("sqlalchemy").select(NewbornProfile).where(NewbornProfile.account_id == account.id)
    ))
    postpartum = list(db.scalars(
        __import__("sqlalchemy").select(PostpartumRecord).where(PostpartumRecord.account_id == account.id)
    ))
    records = list(db.scalars(
        __import__("sqlalchemy").select(MedicalRecord).where(MedicalRecord.account_id == account.id)
    ))
    return {
        "exported_at": datetime.now(timezone.utc).isoformat(),
        "format_version": "1.0",
        "profile": None if profile is None else {
            "display_name": profile.display_name,
            "preferred_language": profile.preferred_language,
            "consent_version": profile.consent_version,
            "consent_accepted_at": profile.consent_accepted_at.isoformat() if profile.consent_accepted_at else None,
        },
        "pregnancies": [{
            "id": str(item.id), "lmp_date": item.lmp_date.isoformat() if item.lmp_date else None,
            "due_date": item.due_date.isoformat(), "date_basis": item.date_basis,
            "status": item.status,
        } for item in pregnancies],
        "reminders": [{
            "id": str(item.id), "title": item.title, "category": item.category,
            "remind_at": item.remind_at.isoformat(), "is_completed": item.is_completed,
        } for item in reminders],
        "newborns": [{
            "id": str(item.id), "display_name": item.display_name,
            "date_of_birth": item.date_of_birth.isoformat(),
        } for item in newborns],
        "postpartum_records": [{
            "id": str(item.id), "pregnancy_id": str(item.pregnancy_id),
            "delivery_date": item.delivery_date.isoformat(),
        } for item in postpartum],
        "medical_record_metadata": [{
            "id": str(item.id), "record_type": item.record_type,
            "file_name": item.file_name, "content_type": item.content_type,
            "size_bytes": item.size_bytes, "status": item.status,
        } for item in records],
        "medical_file_contents_included": False,
    }


@router.delete("/me", response_model=AccountDeletionResponse)
def delete_my_account(
    payload: AccountDeletionRequest,
    account: PatientAccount = Depends(get_current_account),
    db: Session = Depends(get_db),
):
    """Delete patient-owned app data and deactivate the internal account.

    External identity-provider deletion is a separate administrative/provider
    operation and is explicitly reported to the caller.
    """
    records = list(db.scalars(
        __import__("sqlalchemy").select(MedicalRecord).where(MedicalRecord.account_id == account.id)
    ))
    # Remove private objects first. If storage is unavailable, leave database
    # rows intact so the operation can be retried safely.
    try:
        for record in records:
            delete_object(record.object_key)
    except Exception as exc:
        raise HTTPException(503, "Private file deletion could not be completed. Please retry or contact support.") from exc

    account_id = account.id
    db.execute(delete(PostpartumRecord).where(PostpartumRecord.account_id == account_id))
    db.execute(delete(MedicalRecord).where(MedicalRecord.account_id == account_id))
    db.execute(delete(NewbornProfile).where(NewbornProfile.account_id == account_id))
    db.execute(delete(PatientReminder).where(PatientReminder.account_id == account_id))
    db.execute(delete(PatientProfile).where(PatientProfile.account_id == account_id))
    db.execute(delete(Pregnancy).where(Pregnancy.account_id == account_id))
    account.is_active = False
    db.add(AuditEvent(account_id=account_id, event_type="DELETE /v1/account/me"))
    db.commit()

    return AccountDeletionResponse(
        status="deactivated",
        patient_data_deleted=True,
        external_identity_deletion_required=True,
        message="Suhaya patient data has been deleted and app access deactivated. The external sign-in provider account still needs deletion.",
    )
