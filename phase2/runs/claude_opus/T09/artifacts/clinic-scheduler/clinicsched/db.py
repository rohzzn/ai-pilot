"""SQLite storage for the clinic scheduler."""
from __future__ import annotations

import sqlite3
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

-- Waitlist (docs/waitlist_spec.md). earliest/latest are local dates (YYYY-MM-DD); timestamps are ISO UTC.
CREATE TABLE IF NOT EXISTS waitlist_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT, patient_id INTEGER NOT NULL REFERENCES patients(id),
    clinic_id TEXT NOT NULL REFERENCES clinics(id), visit_type TEXT NOT NULL,
    earliest TEXT NOT NULL, latest TEXT NOT NULL,
    priority TEXT NOT NULL CHECK (priority IN ('urgent', 'routine')),
    status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'offered', 'fulfilled', 'expired', 'removed')),
    created_at TEXT NOT NULL, CHECK (earliest <= latest)
);
-- A patient may have only one active (or offered) entry per clinic, even when two requests race.
CREATE UNIQUE INDEX IF NOT EXISTS ux_waitlist_one_active_entry ON waitlist_entries(patient_id, clinic_id)
    WHERE status IN ('active', 'offered');
CREATE INDEX IF NOT EXISTS ix_waitlist_clinic_status ON waitlist_entries(clinic_id, status);
-- An offer of the slot freed by a cancelled appointment to one waitlist entry.
CREATE TABLE IF NOT EXISTS waitlist_offers (
    id INTEGER PRIMARY KEY AUTOINCREMENT, entry_id INTEGER NOT NULL REFERENCES waitlist_entries(id),
    cancelled_appointment_id INTEGER NOT NULL REFERENCES appointments(id),
    provider_id INTEGER NOT NULL REFERENCES providers(id), start_utc TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'accepted', 'declined', 'expired')),
    created_at TEXT NOT NULL, expires_at TEXT NOT NULL, responded_at TEXT,
    booked_appointment_id INTEGER REFERENCES appointments(id)
);
-- A freed slot is offered to one family at a time.
CREATE UNIQUE INDEX IF NOT EXISTS ux_waitlist_one_open_offer_per_slot ON waitlist_offers(cancelled_appointment_id)
    WHERE status = 'open';
CREATE INDEX IF NOT EXISTS ix_waitlist_offer_status_expiry ON waitlist_offers(status, expires_at);
"""


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path, timeout=30, isolation_level=None, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn


def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)


@contextmanager
def transaction(conn: sqlite3.Connection):
    """Run the block as one atomic write transaction.

    BEGIN IMMEDIATE takes SQLite's write lock before the block runs. A check made inside the block, such as "is this
    slot still free?", therefore still holds when the block writes. Other connections (other requests, threads or
    processes) wait for the lock, up to the connection's busy timeout, instead of interleaving (CS-102). Used inside
    another transaction on the same connection, the block becomes a savepoint, so a failure rolls back only its own work.

    Each thread must use its own connection. Python's sqlite3 connections are not reliable when several threads use
    one at the same time (see CHANGES.md), and no transaction can make up for that.
    """
    if conn.in_transaction:
        # SQLite resolves ROLLBACK TO / RELEASE to the most recent savepoint of that name, so one name nests safely.
        conn.execute('SAVEPOINT nested_write')
        try:
            yield conn
        except BaseException:
            conn.execute('ROLLBACK TO nested_write')
            conn.execute('RELEASE nested_write')
            raise
        conn.execute('RELEASE nested_write')
    else:
        conn.execute('BEGIN IMMEDIATE')
        try:
            yield conn
            conn.execute('COMMIT')
        except BaseException:
            if conn.in_transaction:
                conn.execute('ROLLBACK')
            raise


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
    """Find patients whose last name contains the fragment (case-insensitive).

    The fragment is a bound parameter, never part of the SQL text (CS-109: it used to be spliced into the query, so
    input like "x' OR '1'='1" returned every patient, and "O'Brien" was a syntax error). LIKE wildcards in the fragment
    are escaped, so '%' and '_' match only themselves.
    """
    escaped = name_fragment.replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_')
    rows = conn.execute("SELECT * FROM patients WHERE last_name LIKE ? ESCAPE '\\' ORDER BY last_name, first_name",
                        (f'%{escaped}%',)).fetchall()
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


def count_overbooks(conn, provider_id: int, local_day: str) -> int:
    """Overbooks a provider has on a local day. Completed and no-show overbooks still count; cancelled ones do not."""
    return conn.execute("SELECT COUNT(*) FROM appointments WHERE provider_id = ? AND local_date = ? AND overbook = 1 "
                        "AND status != 'cancelled'", (provider_id, local_day)).fetchone()[0]


def list_appointments(conn, clinic_id: str, limit: int, offset: int) -> list[Appointment]:
    rows = conn.execute('SELECT * FROM appointments WHERE clinic_id = ? ORDER BY start_utc, id LIMIT ? OFFSET ?', (clinic_id, limit, offset)).fetchall()
    return [_appt(r) for r in rows]


def update_cancellation(conn, appointment_id: int, cancelled_at: str, cancelled_by: str, late_fee: float) -> None:
    conn.execute("UPDATE appointments SET status = 'cancelled', cancelled_at = ?, cancelled_by = ?, late_fee = ? WHERE id = ?",
                 (cancelled_at, cancelled_by, late_fee, appointment_id))


def set_status(conn, appointment_id: int, status: str) -> None:
    conn.execute('UPDATE appointments SET status = ? WHERE id = ?', (status, appointment_id))
