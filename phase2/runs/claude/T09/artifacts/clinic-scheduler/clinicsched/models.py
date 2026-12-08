"""Core data types for the clinic scheduler."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Optional


@dataclass
class Patient:
    id: int
    mrn: str
    first_name: str
    last_name: str
    dob: date
    phone: str = ''
    language: str = 'en'

    @property
    def full_name(self) -> str:
        return f'{self.first_name} {self.last_name}'


@dataclass
class Provider:
    id: int
    name: str
    clinic_id: str
    max_overbook: int = 2
    active: bool = True


@dataclass
class Clinic:
    id: str
    name: str
    tz: str = 'America/New_York'
    open_hour: int = 8
    close_hour: int = 17
    slot_minutes: int = 20
    urgent: bool = False


@dataclass
class Appointment:
    id: Optional[int]
    patient_id: int
    provider_id: int
    clinic_id: str
    start_utc: datetime
    end_utc: datetime
    visit_type: str = 'return'
    status: str = 'booked'
    overbook: bool = False
    local_date: Optional[str] = None
    cancelled_at: Optional[datetime] = None
    cancelled_by: Optional[str] = None
    late_fee: float = 0.0


@dataclass
class Slot:
    provider_id: int
    clinic_id: str
    start_utc: datetime
    end_utc: datetime
    tags: list = field(default_factory=list)


def age_in_years(dob: date, on: date) -> int:
    """Whole years of age on the given date. A year is complete on the birthday itself, not before."""
    years = on.year - dob.year
    if (on.month, on.day) < (dob.month, dob.day):
        years -= 1
    return years


def age_in_months(dob: date, on: date) -> int:
    """Whole months of age on the given date (used for infant scheduling rules).

    A month is complete on the same day of the month as the birth date, not before. When that day does not exist
    in a shorter month, the month completes on the 1st of the following month (born Jan 31: one month old on Mar 1).
    """
    months = (on.year - dob.year) * 12 + (on.month - dob.month)
    if on.day < dob.day:
        months -= 1
    return months


def new_patient_minutes(dob: date, on: date, default: int = 20) -> int:
    """Infants under 24 months get a 40-minute new-patient visit; everyone else gets the clinic default."""
    if age_in_months(dob, on) < 24:
        return 40
    return default
