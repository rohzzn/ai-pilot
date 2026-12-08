"""Cancellation policy. See docs/cancellation_policy.md."""
from __future__ import annotations

from datetime import datetime, timedelta

LATE_CANCEL_HOURS = 24
LATE_FEE = 25.00
EXEMPT_VISIT_TYPES = {'urgent'}


def late_cancellation_fee(appointment_start: datetime, cancelled_at: datetime, visit_type: str, cancelled_by: str = 'family') -> float:
    """Fee owed by the family for cancelling this appointment at this time.

    The fee applies only when a family cancels less than 24 hours before the start. 24 hours or more ahead is always
    free, as are urgent visits and cancellations by the clinic.
    """
    if cancelled_by != 'family' or visit_type in EXEMPT_VISIT_TYPES:
        return 0.0
    if appointment_start - cancelled_at < timedelta(hours=LATE_CANCEL_HOURS):
        return LATE_FEE
    return 0.0
