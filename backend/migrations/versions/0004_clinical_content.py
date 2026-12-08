"""Add clinically reviewed content and translations."""
from alembic import op
import sqlalchemy as sa

revision = "0004_clinical_content"
down_revision = "0003_medical_records"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "clinical_content",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("slug", sa.String(length=140), nullable=False),
        sa.Column("category", sa.String(length=40), nullable=False),
        sa.Column("source_title", sa.String(length=240), nullable=True),
        sa.Column("source_url", sa.String(length=1000), nullable=True),
        sa.Column("reviewer_name", sa.String(length=120), nullable=True),
        sa.Column("reviewer_role", sa.String(length=120), nullable=True),
        sa.Column("reviewed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("review_due_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("version", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(length=16), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("status IN ('draft', 'approved', 'retired')", name="ck_content_status"),
        sa.CheckConstraint("status != 'approved' OR (reviewed_at IS NOT NULL AND reviewer_name IS NOT NULL AND source_title IS NOT NULL)", name="ck_content_approval_metadata"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("slug"),
    )

    op.create_table(
        "content_translations",
        sa.Column("id", sa.Uuid(), nullable=False),
        sa.Column("content_id", sa.Uuid(), nullable=False),
        sa.Column("language_code", sa.String(length=16), nullable=False),
        sa.Column("title", sa.String(length=240), nullable=False),
        sa.Column("body_markdown", sa.Text(), nullable=False),
        sa.Column("reviewer_name", sa.String(length=120), nullable=True),
        sa.Column("reviewed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("review_status", sa.String(length=16), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("review_status IN ('draft', 'approved')", name="ck_translation_review_status"),
        sa.CheckConstraint("review_status != 'approved' OR (reviewed_at IS NOT NULL AND reviewer_name IS NOT NULL)", name="ck_translation_approval_metadata"),
        sa.ForeignKeyConstraint(["content_id"], ["clinical_content.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("content_id", "language_code", name="uq_content_translation_language"),
    )
    op.create_index("ix_content_translations_content_id", "content_translations", ["content_id"], unique=False)
    op.create_index("ix_content_translations_language_status", "content_translations", ["language_code", "review_status"], unique=False)


def downgrade() -> None:
    op.drop_index("ix_content_translations_language_status", table_name="content_translations")
    op.drop_index("ix_content_translations_content_id", table_name="content_translations")
    op.drop_table("content_translations")
    op.drop_table("clinical_content")
