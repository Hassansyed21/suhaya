"""Patient-facing endpoint for approved and in-date reviewed content only."""
from datetime import datetime, timezone

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import ClinicalContent, ContentTranslation
from app.schemas import ClinicalContentResponse

router = APIRouter(prefix="/v1/content", tags=["content"])


@router.get("", response_model=list[ClinicalContentResponse])
def list_approved_content(
    language: str = Query(default="en", min_length=2, max_length=16),
    category: str | None = Query(default=None, max_length=40),
    db: Session = Depends(get_db),
):
    """Return content only when both the source and translation are approved."""
    now = datetime.now(timezone.utc)
    statement = (
        select(ClinicalContent, ContentTranslation)
        .join(ContentTranslation, ContentTranslation.content_id == ClinicalContent.id)
        .where(
            ClinicalContent.status == "approved",
            ContentTranslation.review_status == "approved",
            ContentTranslation.language_code == language.lower(),
            or_(ClinicalContent.review_due_at.is_(None), ClinicalContent.review_due_at >= now),
        )
        .order_by(ClinicalContent.category.asc(), ClinicalContent.slug.asc())
    )
    if category:
        statement = statement.where(ClinicalContent.category == category)
    rows = db.execute(statement).all()
    return [
        ClinicalContentResponse(
            slug=item.slug,
            category=item.category,
            version=item.version,
            title=translation.title,
            body_markdown=translation.body_markdown,
            source_title=item.source_title or "",
            source_url=item.source_url,
            reviewed_at=translation.reviewed_at,
        )
        for item, translation in rows
    ]
