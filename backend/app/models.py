"""Patient-owned persistence models for Suhaya.

Authentication is delegated to a verified identity provider. Only its stable
subject identifier is stored here; passwords, OTPs, and bearer tokens never
belong in this database model.
"""
import uuid
from datetime import date, datetime, timezone

from sqlalchemy import Boolean, CheckConstraint, Date, DateTime, ForeignKey, Index, String, Text, Uuid, text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class PatientAccount(Base):
    __tablename__ = "patient_accounts"

    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    auth_subject: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    phone_e164: Mapped[str | None] = mapped_column(String(20), unique=True, nullable=True)
    phone_verified_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    profile: Mapped["PatientProfile | None"] = relationship(back_populates="account", uselist=False, cascade="all, delete-orphan")
    pregnancies: Mapped[list["Pregnancy"]] = relationship(back_populates="account", cascade="all, delete-orphan")
    reminders: Mapped[list["PatientReminder"]] = relationship(back_populates="account", cascade="all, delete-orphan")
    newborns: Mapped[list["NewbornProfile"]] = relationship(back_populates="account", cascade="all, delete-orphan")
    postpartum_records: Mapped[list["PostpartumRecord"]] = relationship(back_populates="account", cascade="all, delete-orphan")
    medical_records: Mapped[list["MedicalRecord"]] = relationship(back_populates="account", cascade="all, delete-orphan")


class PatientProfile(Base):
    __tablename__ = "patient_profiles"

    account_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey("patient_accounts.id", ondelete="CASCADE"), primary_key=True)
    display_name: Mapped[str | None] = mapped_column(String(100), nullable=True)
    preferred_language: Mapped[str] = mapped_column(String(16), default="en", nullable=False)
    consent_version: Mapped[str | None] = mapped_column(String(32), nullable=True)
    consent_accepted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, onupdate=utc_now, nullable=False)

    account: Mapped[PatientAccount] = relationship(back_populates="profile")


class Pregnancy(Base):
    __tablename__ = "pregnancies"
    __table_args__ = (
        CheckConstraint("date_basis IN ('lmp_estimate', 'clinician_confirmed_edd')", name="ck_pregnancy_date_basis"),
        CheckConstraint("status IN ('active', 'completed', 'ended')", name="ck_pregnancy_status"),
        Index("ix_pregnancies_account_status", "account_id", "status"),
        Index("uq_pregnancies_one_active_per_account", "account_id", unique=True, postgresql_where=text("status = 'active'"), sqlite_where=text("status = 'active'")),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    account_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey("patient_accounts.id", ondelete="CASCADE"), nullable=False, index=True)
    lmp_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    due_date: Mapped[date] = mapped_column(Date, nullable=False)
    date_basis: Mapped[str] = mapped_column(String(32), nullable=False)
    status: Mapped[str] = mapped_column(String(16), default="active", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, onupdate=utc_now, nullable=False)

    account: Mapped[PatientAccount] = relationship(back_populates="pregnancies")


class PatientReminder(Base):
    __tablename__ = "patient_reminders"
    __table_args__ = (
        CheckConstraint("category IN ('appointment', 'personal', 'wellbeing', 'medication')", name="ck_reminder_category"),
        Index("ix_reminders_account_due", "account_id", "remind_at"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    account_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey("patient_accounts.id", ondelete="CASCADE"), nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(120), nullable=False)
    category: Mapped[str] = mapped_column(String(20), default="personal", nullable=False)
    remind_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    is_completed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    account: Mapped[PatientAccount] = relationship(back_populates="reminders")


class NewbornProfile(Base):
    __tablename__ = "newborn_profiles"
    __table_args__ = (Index("ix_newborns_account_birth", "account_id", "date_of_birth"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    account_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey("patient_accounts.id", ondelete="CASCADE"), nullable=False, index=True)
    display_name: Mapped[str | None] = mapped_column(String(80), nullable=True)
    date_of_birth: Mapped[date] = mapped_column(Date, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    account: Mapped[PatientAccount] = relationship(back_populates="newborns")


class PostpartumRecord(Base):
    __tablename__ = "postpartum_records"

    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    account_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey("patient_accounts.id", ondelete="CASCADE"), nullable=False, index=True)
    pregnancy_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey("pregnancies.id", ondelete="CASCADE"), unique=True, nullable=False)
    delivery_date: Mapped[date] = mapped_column(Date, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    account: Mapped[PatientAccount] = relationship(back_populates="postpartum_records")


class MedicalRecord(Base):
    __tablename__ = "medical_records"
    __table_args__ = (
        CheckConstraint("record_type IN ('ultrasound', 'lab_report', 'prescription', 'antenatal', 'other')", name="ck_medical_record_type"),
        CheckConstraint("status IN ('pending_upload', 'pending_scan', 'available', 'rejected')", name="ck_medical_record_status"),
        Index("ix_medical_records_account_created", "account_id", "created_at"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    account_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey("patient_accounts.id", ondelete="CASCADE"), nullable=False, index=True)
    record_type: Mapped[str] = mapped_column(String(24), nullable=False)
    file_name: Mapped[str] = mapped_column(String(180), nullable=False)
    object_key: Mapped[str] = mapped_column(String(512), unique=True, nullable=False)
    content_type: Mapped[str] = mapped_column(String(80), nullable=False)
    size_bytes: Mapped[int] = mapped_column(nullable=False)
    status: Mapped[str] = mapped_column(String(24), default="pending_upload", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    account: Mapped[PatientAccount] = relationship(back_populates="medical_records")


class ClinicalContent(Base):
    __tablename__ = "clinical_content"
    __table_args__ = (
        CheckConstraint("status IN ('draft', 'approved', 'retired')", name="ck_content_status"),
        CheckConstraint("status != 'approved' OR (reviewed_at IS NOT NULL AND reviewer_name IS NOT NULL AND source_title IS NOT NULL)", name="ck_content_approval_metadata"),
    )

    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    slug: Mapped[str] = mapped_column(String(140), unique=True, nullable=False)
    category: Mapped[str] = mapped_column(String(40), nullable=False)
    source_title: Mapped[str | None] = mapped_column(String(240), nullable=True)
    source_url: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    reviewer_name: Mapped[str | None] = mapped_column(String(120), nullable=True)
    reviewer_role: Mapped[str | None] = mapped_column(String(120), nullable=True)
    reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    review_due_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    version: Mapped[int] = mapped_column(default=1, nullable=False)
    status: Mapped[str] = mapped_column(String(16), default="draft", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, onupdate=utc_now, nullable=False)


class ContentTranslation(Base):
    __tablename__ = "content_translations"
    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    content_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey("clinical_content.id", ondelete="CASCADE"), nullable=False, index=True)
    language_code: Mapped[str] = mapped_column(String(16), nullable=False)
    title: Mapped[str] = mapped_column(String(240), nullable=False)
    body_markdown: Mapped[str] = mapped_column(Text, nullable=False)
    reviewer_name: Mapped[str | None] = mapped_column(String(120), nullable=True)
    reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    review_status: Mapped[str] = mapped_column(String(16), default="draft", nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)

    __table_args__ = (
        CheckConstraint("review_status IN ('draft', 'approved')", name="ck_translation_review_status"),
        CheckConstraint("review_status != 'approved' OR (reviewed_at IS NOT NULL AND reviewer_name IS NOT NULL)", name="ck_translation_approval_metadata"),
        Index("ix_content_translations_language_status", "language_code", "review_status"),
        Index("uq_content_translation_language", "content_id", "language_code", unique=True),
    )


class AuditEvent(Base):
    __tablename__ = "audit_events"
    __table_args__ = (Index("ix_audit_events_account_time", "account_id", "occurred_at"),)

    id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), primary_key=True, default=uuid.uuid4)
    account_id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True), ForeignKey("patient_accounts.id", ondelete="CASCADE"), nullable=False, index=True)
    event_type: Mapped[str] = mapped_column(String(180), nullable=False)
    request_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    occurred_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=utc_now, nullable=False)
