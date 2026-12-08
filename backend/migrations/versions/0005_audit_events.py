"""Add privacy-minimised patient API audit events."""
from alembic import op
import sqlalchemy as sa

revision = "0005_audit_events"
down_revision = "0004_clinical_content"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "audit_events",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("account_id", sa.Uuid(), nullable=False),
        sa.Column("event_type", sa.String(length=180), nullable=False),
        sa.Column("request_id", sa.String(length=64), nullable=True),
        sa.Column("occurred_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["account_id"], ["patient_accounts.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_audit_events_account_id", "audit_events", ["account_id"], unique=False)
    op.create_index("ix_audit_events_account_time", "audit_events", ["account_id", "occurred_at"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_audit_events_account_time", table_name="audit_events")
    op.drop_index("ix_audit_events_account_id", table_name="audit_events")
    op.drop_table("audit_events")
