"""Create initial patient account, profile and pregnancy tables."""
from alembic import op
import sqlalchemy as sa

revision = "0001_patient_foundation"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "patient_accounts",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("auth_subject", sa.String(length=255), nullable=False),
        sa.Column("phone_e164", sa.String(length=20), nullable=True),
        sa.Column("phone_verified_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("is_active", sa.Boolean(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("auth_subject"),
        sa.UniqueConstraint("phone_e164"),
    )
    op.create_index("ix_patient_accounts_auth_subject", "patient_accounts", ["auth_subject"], unique=True)

    op.create_table(
        "patient_profiles",
        sa.Column("account_id", sa.Uuid(), nullable=False),
        sa.Column("display_name", sa.String(length=100), nullable=True),
        sa.Column("preferred_language", sa.String(length=16), nullable=False),
        sa.Column("consent_version", sa.String(length=32), nullable=True),
        sa.Column("consent_accepted_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["account_id"], ["patient_accounts.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("account_id"),
    )

    op.create_table(
        "pregnancies",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("account_id", sa.Uuid(), nullable=False),
        sa.Column("lmp_date", sa.Date(), nullable=True),
        sa.Column("due_date", sa.Date(), nullable=False),
        sa.Column("date_basis", sa.String(length=32), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("date_basis IN ('lmp_estimate', 'clinician_confirmed_edd')", name="ck_pregnancy_date_basis"),
        sa.CheckConstraint("status IN ('active', 'completed', 'ended')", name="ck_pregnancy_status"),
        sa.ForeignKeyConstraint(["account_id"], ["patient_accounts.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_pregnancies_account_id", "pregnancies", ["account_id"], unique=False)
    op.create_index("ix_pregnancies_account_status", "pregnancies", ["account_id", "status"], unique=False)
    op.create_index("uq_pregnancies_one_active_per_account", "pregnancies", ["account_id"], unique=True, postgresql_where=sa.text("status = 'active'"), sqlite_where=sa.text("status = 'active'"))


def downgrade() -> None:
    op.drop_index("uq_pregnancies_one_active_per_account", table_name="pregnancies")
    op.drop_index("ix_pregnancies_account_status", table_name="pregnancies")
    op.drop_index("ix_pregnancies_account_id", table_name="pregnancies")
    op.drop_table("pregnancies")
    op.drop_table("patient_profiles")
    op.drop_index("ix_patient_accounts_auth_subject", table_name="patient_accounts")
    op.drop_table("patient_accounts")
