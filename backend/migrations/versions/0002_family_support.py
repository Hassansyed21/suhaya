"""Add reminders, newborn profiles and postpartum records."""
from alembic import op
import sqlalchemy as sa

revision = "0002_family_support"
down_revision = "0001_patient_foundation"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "patient_reminders",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("account_id", sa.Uuid(), nullable=False),
        sa.Column("title", sa.String(length=120), nullable=False),
        sa.Column("category", sa.String(length=20), nullable=False),
        sa.Column("remind_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("is_completed", sa.Boolean(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("category IN ('appointment', 'personal', 'wellbeing', 'medication')", name="ck_reminder_category"),
        sa.ForeignKeyConstraint(["account_id"], ["patient_accounts.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_patient_reminders_account_id", "patient_reminders", ["account_id"], unique=False)
    op.create_index("ix_reminders_account_due", "patient_reminders", ["account_id", "remind_at"], unique=False)

    op.create_table(
        "newborn_profiles",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("account_id", sa.Uuid(), nullable=False),
        sa.Column("display_name", sa.String(length=80), nullable=True),
        sa.Column("date_of_birth", sa.Date(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["account_id"], ["patient_accounts.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_newborn_profiles_account_id", "newborn_profiles", ["account_id"], unique=False)
    op.create_index("ix_newborns_account_birth", "newborn_profiles", ["account_id", "date_of_birth"], unique=False)

    op.create_table(
        "postpartum_records",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("account_id", sa.Uuid(), nullable=False),
        sa.Column("pregnancy_id", sa.Uuid(), nullable=False),
        sa.Column("delivery_date", sa.Date(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["account_id"], ["patient_accounts.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["pregnancy_id"], ["pregnancies.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("pregnancy_id"),
    )
    op.create_index("ix_postpartum_records_account_id", "postpartum_records", ["account_id"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_postpartum_records_account_id", table_name="postpartum_records")
    op.drop_table("postpartum_records")
    op.drop_index("ix_newborns_account_birth", table_name="newborn_profiles")
    op.drop_index("ix_newborn_profiles_account_id", table_name="newborn_profiles")
    op.drop_table("newborn_profiles")
    op.drop_index("ix_reminders_account_due", table_name="patient_reminders")
    op.drop_index("ix_patient_reminders_account_id", table_name="patient_reminders")
    op.drop_table("patient_reminders")
