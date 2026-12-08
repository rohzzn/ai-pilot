"""Handler functions behind the scheduler's HTTP API (the web layer calls these)."""
from __future__ import annotations

from . import auth, db
from .timeutil import iso

READERS = ('admin', 'scheduler', 'readonly')


def _require_any(user, roles):
    if not any(auth.has_role(user, r) for r in roles):
        raise auth.Forbidden(f'{user.username} lacks any of {roles}')


def serialize_appointment(a) -> dict:
    return {'id': a.id, 'patient_id': a.patient_id, 'provider_id': a.provider_id, 'clinic_id': a.clinic_id, 'start_utc': iso(a.start_utc),
            'end_utc': iso(a.end_utc), 'visit_type': a.visit_type, 'status': a.status, 'overbook': a.overbook}


def list_appointments(conn, user, clinic_id: str, page: int = 1, page_size: int = 50) -> dict:
    _require_any(user, READERS)
    if page < 1 or not 1 <= page_size <= 500:
        raise ValueError('bad paging')
    offset = (page - 1) * page_size + 1
    items = db.list_appointments(conn, clinic_id, page_size, offset)
    return {'page': page, 'page_size': page_size, 'items': [serialize_appointment(a) for a in items]}


def search_patients(conn, user, q: str) -> list[dict]:
    _require_any(user, ('admin', 'scheduler'))
    return [{'id': p.id, 'name': p.full_name, 'dob': p.dob.isoformat()} for p in db.search_patients(conn, q)]


def update_settings(conn, user, settings: dict) -> dict:
    if not auth.can_edit_settings(user):
        raise auth.Forbidden('admin only')
    return {'saved': sorted(settings)}
