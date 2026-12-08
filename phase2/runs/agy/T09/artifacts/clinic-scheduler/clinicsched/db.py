"""SQLite storage for the clinic scheduler."""
from __future__ import annotations

import sqlite3
import threading
from contextlib import contextmanager
from datetime import date

from .models import Appointment, Clinic, Patient, Provider
from .timeutil import iso, parse_iso

SCHEMA = """
CREATE TABLE IF NOT EXISTS clinics (
    id TEXT PRIMARY KEY, name TEXT NOT NULL, tz TEXT NOT NULL, open_hour INTEGER NOT NULL,
    close_hour INTEGER NOT NULL, slot_minutes INTEGER NOT NULL, urgent INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS providers (
    id INTEGER PRIMARY KEY, name TEXT NOT NULL, clinic_id TEXT NOT NULL REFERENCES clinics(id),
    max_overbook INTEGER NOT NULL DEFAULT 2, active INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY, mrn TEXT UNIQUE NOT NULL, first_name TEXT NOT NULL, last_name TEXT NOT NULL,
    dob TEXT NOT NULL, phone TEXT, language TEXT NOT NULL DEFAULT 'en'
);
CREATE TABLE IF NOT EXISTS appointments (
    id INTEGER PRIMARY KEY AUTOINCREMENT, patient_id INTEGER NOT NULL REFERENCES patients(id),
    provider_id INTEGER NOT NULL REFERENCES providers(id), clinic_id TEXT NOT NULL REFERENCES clinics(id),
    start_utc TEXT NOT NULL, end_utc TEXT NOT NULL, local_date TEXT NOT NULL, visit_type TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'booked', overbook INTEGER NOT NULL DEFAULT 0,
    cancelled_at TEXT, cancelled_by TEXT, late_fee REAL NOT NULL DEFAULT 0
);
CREATE INDEX IF NOT EXISTS ix_appt_provider_start ON appointments(provider_id, start_utc);
CREATE INDEX IF NOT EXISTS ix_appt_clinic_date ON appointments(clinic_id, local_date);
CREATE UNIQUE INDEX IF NOT EXISTS ux_appt_provider_start_booked
    ON appointments(provider_id, start_utc)
    WHERE status = 'booked' AND overbook = 0;
CREATE TABLE IF NOT EXISTS waitlist_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL REFERENCES patients(id),
    clinic_id TEXT NOT NULL REFERENCES clinics(id),
    visit_type TEXT NOT NULL,
    earliest TEXT NOT NULL,
    latest TEXT NOT NULL,
    priority TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'active',
    created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS ix_wl_entries_clinic_status
    ON waitlist_entries(clinic_id, status);
CREATE UNIQUE INDEX IF NOT EXISTS ux_wl_entries_patient_clinic_active
    ON waitlist_entries(patient_id, clinic_id)
    WHERE status IN ('active', 'offered');
CREATE TABLE IF NOT EXISTS waitlist_offers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    entry_id INTEGER NOT NULL REFERENCES waitlist_entries(id),
    appointment_id INTEGER NOT NULL REFERENCES appointments(id),
    patient_id INTEGER NOT NULL REFERENCES patients(id),
    clinic_id TEXT NOT NULL REFERENCES clinics(id),
    provider_id INTEGER NOT NULL REFERENCES providers(id),
    start_utc TEXT NOT NULL,
    local_date TEXT NOT NULL,
    visit_type TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'open',
    created_at TEXT NOT NULL,
    expires_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS ix_wl_offers_status_expires
    ON waitlist_offers(status, expires_at);
CREATE INDEX IF NOT EXISTS ix_wl_offers_entry_slot
    ON waitlist_offers(entry_id, provider_id, start_utc);
"""


class _Connection(sqlite3.Connection):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._tx_lock = threading.RLock()
        self._sp_seq = 0


_FALLBACK_LOCK = threading.RLock()
_FALLBACK_SP_SEQ = 0


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path, timeout=30, isolation_level=None, check_same_thread=False, factory=_Connection)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    conn.execute('PRAGMA busy_timeout = 30000')
    return conn


@contextmanager
def write_transaction(conn: sqlite3.Connection):
    global _FALLBACK_SP_SEQ
    lock = getattr(conn, '_tx_lock', _FALLBACK_LOCK)
    with lock:
        if conn.in_transaction:
            if hasattr(conn, '_sp_seq'):
                conn._sp_seq += 1
                sp = f'sp_{conn._sp_seq}'
            else:
                _FALLBACK_SP_SEQ += 1
                sp = f'sp_fb_{_FALLBACK_SP_SEQ}'
            conn.execute(f'SAVEPOINT {sp}')
            try:
                yield
            except BaseException:
                conn.execute(f'ROLLBACK TO SAVEPOINT {sp}')
                conn.execute(f'RELEASE SAVEPOINT {sp}')
                raise
            else:
                conn.execute(f'RELEASE SAVEPOINT {sp}')
        else:
            conn.execute('BEGIN IMMEDIATE')
            try:
                yield
            except BaseException:
                if conn.in_transaction:
                    conn.execute('ROLLBACK')
                raise
            else:
                if conn.in_transaction:
                    conn.execute('COMMIT')


def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)
    try:
        db_file = conn.execute('PRAGMA database_list').fetchone()[2]
        if db_file:
            conn.execute('PRAGMA journal_mode = WAL')
    except sqlite3.OperationalError:
        pass


def add_clinic(conn, c: Clinic) -> None:
    conn.execute('INSERT INTO clinics VALUES (?,?,?,?,?,?,?)', (c.id, c.name, c.tz, c.open_hour, c.close_hour, c.slot_minutes, int(c.urgent)))


def get_clinic(conn, clinic_id: str) -> Clinic:
    r = conn.execute('SELECT * FROM clinics WHERE id = ?', (clinic_id,)).fetchone()
    if r is None:
        raise KeyError(clinic_id)
    return Clinic(r['id'], r['name'], r['tz'], r['open_hour'], r['close_hour'], r['slot_minutes'], bool(r['urgent']))


def add_provider(conn, p: Provider) -> None:
    conn.execute('INSERT INTO providers VALUES (?,?,?,?,?)', (p.id, p.name, p.clinic_id, p.max_overbook, int(p.active)))


def get_provider(conn, provider_id: int) -> Provider:
    r = conn.execute('SELECT * FROM providers WHERE id = ?', (provider_id,)).fetchone()
    if r is None:
        raise KeyError(provider_id)
    return Provider(r['id'], r['name'], r['clinic_id'], r['max_overbook'], bool(r['active']))


def add_patient(conn, p: Patient) -> None:
    conn.execute('INSERT INTO patients VALUES (?,?,?,?,?,?,?)', (p.id, p.mrn, p.first_name, p.last_name, p.dob.isoformat(), p.phone, p.language))


def _patient(r) -> Patient:
    return Patient(r['id'], r['mrn'], r['first_name'], r['last_name'], date.fromisoformat(r['dob']), r['phone'] or '', r['language'])


def get_patient(conn, patient_id: int) -> Patient:
    r = conn.execute('SELECT * FROM patients WHERE id = ?', (patient_id,)).fetchone()
    if r is None:
        raise KeyError(patient_id)
    return _patient(r)


def search_patients(conn, name_fragment: str) -> list[Patient]:
    """Find patients whose last name contains the fragment (case-insensitive)."""
    escaped = name_fragment.replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_')
    rows = conn.execute(
        "SELECT * FROM patients WHERE last_name LIKE ? ESCAPE '\\' ORDER BY last_name, first_name",
        (f'%{escaped}%',),
    ).fetchall()
    return [_patient(r) for r in rows]


def insert_appointment(conn, a: Appointment) -> int:
    cur = conn.execute(
        'INSERT INTO appointments (patient_id, provider_id, clinic_id, start_utc, end_utc, local_date, visit_type, status, overbook) '
        'VALUES (?,?,?,?,?,?,?,?,?)',
        (a.patient_id, a.provider_id, a.clinic_id, iso(a.start_utc), iso(a.end_utc), a.local_date, a.visit_type, a.status, int(a.overbook)))
    return cur.lastrowid


def _appt(r) -> Appointment:
    return Appointment(r['id'], r['patient_id'], r['provider_id'], r['clinic_id'], parse_iso(r['start_utc']), parse_iso(r['end_utc']),
                       r['visit_type'], r['status'], bool(r['overbook']), r['local_date'],
                       parse_iso(r['cancelled_at']) if r['cancelled_at'] else None, r['cancelled_by'], r['late_fee'])


def get_appointment(conn, appointment_id: int) -> Appointment:
    r = conn.execute('SELECT * FROM appointments WHERE id = ?', (appointment_id,)).fetchone()
    if r is None:
        raise KeyError(appointment_id)
    return _appt(r)


def appointments_for_provider_day(conn, provider_id: int, local_day: str) -> list[Appointment]:
    rows = conn.execute("SELECT * FROM appointments WHERE provider_id = ? AND local_date = ? AND status = 'booked' ORDER BY start_utc",
                        (provider_id, local_day)).fetchall()
    return [_appt(r) for r in rows]


def list_appointments(conn, clinic_id: str, limit: int, offset: int) -> list[Appointment]:
    rows = conn.execute('SELECT * FROM appointments WHERE clinic_id = ? ORDER BY start_utc, id LIMIT ? OFFSET ?', (clinic_id, limit, offset)).fetchall()
    return [_appt(r) for r in rows]


def update_cancellation(conn, appointment_id: int, cancelled_at: str, cancelled_by: str, late_fee: float) -> None:
    conn.execute("UPDATE appointments SET status = 'cancelled', cancelled_at = ?, cancelled_by = ?, late_fee = ? WHERE id = ?",
                 (cancelled_at, cancelled_by, late_fee, appointment_id))


def set_status(conn, appointment_id: int, status: str) -> None:
    conn.execute('UPDATE appointments SET status = ? WHERE id = ?', (status, appointment_id))
