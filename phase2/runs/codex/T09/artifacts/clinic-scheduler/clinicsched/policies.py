"""Cancellation policy. See docs/cancellation_policy.md."""
from __future__ import annotations

from datetime import datetime, timedelta

from .timeutil import as_utc

LATE_CANCEL_HOURS = 24
LATE_FEE = 25.00
EXEMPT_VISIT_TYPES = {'urgent'}


def late_cancellation_fee(appointment_start: datetime, cancelled_at: datetime, visit_type: str, cancelled_by: str = 'family') -> float:
    """Fee owed by the family for cancelling this appointment at this time."""
    if cancelled_by != 'family' or visit_type in EXEMPT_VISIT_TYPES:
        return 0.0
    time_before = as_utc(appointment_start) - as_utc(cancelled_at)
    if time_before < timedelta(hours=LATE_CANCEL_HOURS):
        return LATE_FEE
    return 0.0
