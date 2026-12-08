"""Waitlist for freed appointment slots.

Not built yet. The specification is docs/waitlist_spec.md; keep these function names and signatures.
"""
from __future__ import annotations

from datetime import date, datetime


class WaitlistError(Exception):
    pass


def add_entry(conn, patient_id: int, clinic_id: str, visit_type: str, earliest: date, latest: date, priority: str = 'routine', now: datetime | None = None) -> int:
    raise NotImplementedError


def list_entries(conn, clinic_id: str, active_only: bool = True) -> list[dict]:
    raise NotImplementedError


def remove_entry(conn, entry_id: int) -> None:
    raise NotImplementedError


def on_cancellation(conn, appointment_id: int, now: datetime) -> dict | None:
    raise NotImplementedError


def accept_offer(conn, offer_id: int, now: datetime) -> int:
    raise NotImplementedError


def decline_offer(conn, offer_id: int, now: datetime) -> dict | None:
    raise NotImplementedError


def expire_offers(conn, now: datetime) -> list[dict]:
    raise NotImplementedError


def expire_old_entries(conn, now: datetime) -> int:
    raise NotImplementedError
