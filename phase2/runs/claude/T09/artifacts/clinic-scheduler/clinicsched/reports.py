"""Operational reports."""
from __future__ import annotations

from datetime import date

from . import db


def no_show_rate(conn, clinic_id: str, start: date, end: date) -> float:
    """Share of completed or no-show appointments that were no-shows, for local dates start..end inclusive."""
    with db.locked(conn):
        rows = conn.execute(
            "SELECT status, COUNT(*) AS n FROM appointments WHERE clinic_id = ? AND local_date >= ? AND local_date <= ? "
            "AND status IN ('completed', 'no_show') GROUP BY status", (clinic_id, start.isoformat(), end.isoformat())).fetchall()
    counts = {r['status']: r['n'] for r in rows}
    total = counts.get('completed', 0) + counts.get('no_show', 0)
    return round(counts.get('no_show', 0) / total, 4) if total else 0.0


def utilization(conn, clinic_id: str, day: date, slots_available: int) -> float:
    with db.locked(conn):
        n = conn.execute("SELECT COUNT(*) FROM appointments WHERE clinic_id = ? AND local_date = ? AND status != 'cancelled' AND overbook = 0",
                         (clinic_id, day.isoformat())).fetchone()[0]
    return round(n / slots_available, 4) if slots_available else 0.0


def late_fees_total(conn, clinic_id: str, start: date, end: date) -> float:
    with db.locked(conn):
        r = conn.execute('SELECT COALESCE(SUM(late_fee), 0) FROM appointments WHERE clinic_id = ? AND local_date BETWEEN ? AND ?',
                         (clinic_id, start.isoformat(), end.isoformat())).fetchone()[0]
    return round(r, 2)
