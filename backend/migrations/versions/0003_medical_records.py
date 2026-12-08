"""Add private medical-record metadata."""
from alembic import op
import sqlalchemy as sa

revision = "0003_medical_records"
down_revision = "0002_family_support"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "medical_records",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("account_id", sa.Uuid(), nullable=False),
        sa.Column("record_type", sa.String(length=24), nullable=False),
        sa.Column("file_name", sa.String(length=180), nullable=False),
        sa.Column("object_key", sa.String(length=512), nullable=False),
        sa.Column("content_type", sa.String(length=80), nullable=False),
        sa.Column("size_bytes", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(length=24), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("record_type IN ('ultrasound', 'lab_report', 'prescription', 'antenatal', 'other')", name="ck_medical_record_type"),
        sa.CheckConstraint("status IN ('pending_upload', 'pending_scan', 'available', 'rejected')", name="ck_medical_record_status"),
        sa.ForeignKeyConstraint(["account_id"], ["patient_accounts.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("object_key"),
    )
    op.create_index("ix_medical_records_account_id", "medical_records", ["account_id"], unique=False)
    op.create_index("ix_medical_records_account_created", "medical_records", ["account_id", "created_at"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_medical_records_account_created", table_name="medical_records")
    op.drop_index("ix_medical_records_account_id", table_name="medical_records")
    op.drop_table("medical_records")
