"""Suhaya FastAPI application entry point."""
import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.domain.pregnancy import calculate_pregnancy_progress
from app.patient_routes import router as patient_router
from app.content_routes import router as content_router
from app.account_routes import router as account_router
from app.schemas import PregnancyProgressRequest, PregnancyProgressResponse

app = FastAPI(
    title="Suhaya API",
    version="0.2.0",
    description=(
        "Patient-first maternal and newborn wellness companion API. "
        "Protected patient routes require a configured OIDC identity provider."
    ),
)
app.include_router(patient_router)
app.include_router(content_router)
app.include_router(account_router)

allowed_origins = [origin.strip() for origin in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",") if origin.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type", "Accept"],
)


@app.get("/health", tags=["system"])
def health_check() -> dict[str, str]:
    return {"status": "ok"}


@app.post(
    "/v1/pregnancy/progress",
    response_model=PregnancyProgressResponse,
    tags=["pregnancy"],
    summary="Calculate estimated pregnancy progress from LMP",
)
def pregnancy_progress(payload: PregnancyProgressRequest) -> PregnancyProgressResponse:
    try:
        progress = calculate_pregnancy_progress(payload.lmp_date, payload.as_of_date)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc

    return PregnancyProgressResponse(
        gestational_weeks=progress.gestational_weeks,
        gestational_days=progress.gestational_days,
        estimated_due_date=progress.estimated_due_date,
        date_basis=progress.date_basis,
    )
