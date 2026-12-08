"""Pure pregnancy date calculations.

These calculations are estimates based on a patient-entered last menstrual
period (LMP). They are not a clinical assessment and must not override a
clinician-confirmed estimated due date (EDD).
"""
from dataclasses import dataclass
from datetime import date, timedelta


@dataclass(frozen=True)
class PregnancyProgress:
    gestational_weeks: int
    gestational_days: int
    estimated_due_date: date
    date_basis: str = "lmp_estimate"


def calculate_pregnancy_progress(lmp_date: date, as_of_date: date) -> PregnancyProgress:
    """Calculate gestational age and estimated due date from an LMP.

    Gestational age is elapsed calendar days from LMP. The conventional
    280-day estimate is used for EDD. The caller must provide an explicit
    as_of_date so results are deterministic and timezone-independent.
    """
    if lmp_date > as_of_date:
        raise ValueError("LMP date cannot be after the calculation date.")

    elapsed_days = (as_of_date - lmp_date).days
    weeks, days = divmod(elapsed_days, 7)
    return PregnancyProgress(
        gestational_weeks=weeks,
        gestational_days=days,
        estimated_due_date=lmp_date + timedelta(days=280),
    )
