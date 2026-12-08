"""SQLite storage for the clinic scheduler."""
from __future__ import annotations

import sqlite3
import threading
from contextlib import contextmanager
from datetime import date
from functools import wraps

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

-- Waitlist (docs/waitlist_spec.md). earliest/latest are local calendar dates (YYYY-MM-DD, inclusive). An entry's
-- created_at is UTC in the same format as the appointment times.
CREATE TABLE IF NOT EXISTS waitlist_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT, patient_id INTEGER NOT NULL REFERENCES patients(id),
    clinic_id TEXT NOT NULL REFERENCES clinics(id), visit_type TEXT NOT NULL,
    earliest TEXT NOT NULL, latest TEXT NOT NULL,
    priority TEXT NOT NULL DEFAULT 'routine' CHECK (priority IN ('urgent', 'routine')),
    status TEXT NOT NULL DEFAULT 'active' CHECK (status IN ('active', 'offered', 'fulfilled', 'expired', 'removed')),
    created_at TEXT NOT NULL,
    CHECK (earliest <= latest)
);
-- A patient may have only one live (active or offered) entry per clinic.
CREATE UNIQUE INDEX IF NOT EXISTS ux_waitlist_live_entry ON waitlist_entries(patient_id, clinic_id)
    WHERE status IN ('active', 'offered');
CREATE INDEX IF NOT EXISTS ix_waitlist_clinic_status ON waitlist_entries(clinic_id, status);
-- An offer is for the slot freed by one cancelled appointment (appointment_id); provider_id and start_utc are that
-- appointment's, copied here so the database can enforce the rules below. created_at, expires_at and closed_at are
-- UTC with microseconds (YYYY-MM-DDTHH:MM:SS.ffffffZ, fixed width so they compare correctly as text): the expiry
-- that is stored and enforced is exactly the one returned to the caller.
CREATE TABLE IF NOT EXISTS waitlist_offers (
    id INTEGER PRIMARY KEY AUTOINCREMENT, entry_id INTEGER NOT NULL REFERENCES waitlist_entries(id),
    appointment_id INTEGER NOT NULL REFERENCES appointments(id),
    provider_id INTEGER NOT NULL REFERENCES providers(id), start_utc TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'accepted', 'declined', 'expired')),
    created_at TEXT NOT NULL, expires_at TEXT NOT NULL, closed_at TEXT,
    booked_appointment_id INTEGER REFERENCES appointments(id)
);
-- A provider's time is on offer to one family at a time, an entry holds at most one open offer, and the slot freed
-- by one cancellation can be accepted once.
CREATE UNIQUE INDEX IF NOT EXISTS ux_waitlist_open_offer_slot ON waitlist_offers(provider_id, start_utc) WHERE status = 'open';
CREATE UNIQUE INDEX IF NOT EXISTS ux_waitlist_open_offer_entry ON waitlist_offers(entry_id) WHERE status = 'open';
CREATE UNIQUE INDEX IF NOT EXISTS ux_waitlist_accepted_once ON waitlist_offers(appointment_id) WHERE status = 'accepted';
CREATE INDEX IF NOT EXISTS ix_waitlist_offer_slot_entry ON waitlist_offers(appointment_id, entry_id);
"""


class Connection(sqlite3.Connection):
    """A sqlite3 connection that carries a lock, so code can keep it to itself for several statements (locked())."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.lock = threading.RLock()


# Used for connections that were not opened by connect() and so carry no lock of their own.
_fallback_lock = threading.RLock()


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path, timeout=30, isolation_level=None, check_same_thread=False, factory=Connection)
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys = ON')
    return conn


@contextmanager
def locked(conn: sqlite3.Connection):
    """Keep other threads of this process off the connection for the duration of the block.

    connect() allows a connection to be used from more than one thread, but sqlite3 does not make that safe by
    itself: statements from two threads interleave inside one transaction and can disturb each other's results.
    Every helper in this module holds this lock while it runs, and so do the multi-statement sequences in booking,
    cancelling, the waitlist and reports. Separate connections never wait on each other here; SQLite's own file
    locking keeps those apart (see transaction()).
    """
    with getattr(conn, 'lock', _fallback_lock):
        yield conn


def _holds_connection(fn):
    """Decorator for the storage helpers below: run the helper with the connection held (see locked())."""
    @wraps(fn)
    def helper(conn, *args, **kwargs):
        with locked(conn):
            return fn(conn, *args, **kwargs)
    return helper


@_holds_connection
def init_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)


@contextmanager
def transaction(conn: sqlite3.Connection):
    """Run the enclosed statements as one all-or-nothing write transaction.

    Use this around any "check, then write" sequence (is the slot free? then insert). BEGIN IMMEDIATE takes
    SQLite's write lock before the check is made, so another connection or process cannot write between the check
    and the write; it waits (up to the busy timeout set in connect()) and then sees the committed result.
    Nested use joins the transaction that is already open; the outermost block commits, or rolls back on error.
    """
    with locked(conn):
        if conn.in_transaction:
            yield conn
            return
        conn.execute('BEGIN IMMEDIATE')
        try:
            yield conn
            conn.execute('COMMIT')
        except BaseException:
            if conn.in_transaction:
                conn.execute('ROLLBACK')
            raise


@_holds_connection
def add_clinic(conn, c: Clinic) -> None:
    conn.execute('INSERT INTO clinics VALUES (?,?,?,?,?,?,?)', (c.id, c.name, c.tz, c.open_hour, c.close_hour, c.slot_minutes, int(c.urgent)))


@_holds_connection
def get_clinic(conn, clinic_id: str) -> Clinic:
    r = conn.execute('SELECT * FROM clinics WHERE id = ?', (clinic_id,)).fetchone()
    if r is None:
        raise KeyError(clinic_id)
    return Clinic(r['id'], r['name'], r['tz'], r['open_hour'], r['close_hour'], r['slot_minutes'], bool(r['urgent']))


@_holds_connection
def add_provider(conn, p: Provider) -> None:
    conn.execute('INSERT INTO providers VALUES (?,?,?,?,?)', (p.id, p.name, p.clinic_id, p.max_overbook, int(p.active)))


@_holds_connection
def get_provider(conn, provider_id: int) -> Provider:
    r = conn.execute('SELECT * FROM providers WHERE id = ?', (provider_id,)).fetchone()
    if r is None:
        raise KeyError(provider_id)
    return Provider(r['id'], r['name'], r['clinic_id'], r['max_overbook'], bool(r['active']))


@_holds_connection
def add_patient(conn, p: Patient) -> None:
    conn.execute('INSERT INTO patients VALUES (?,?,?,?,?,?,?)', (p.id, p.mrn, p.first_name, p.last_name, p.dob.isoformat(), p.phone, p.language))


def _patient(r) -> Patient:
    return Patient(r['id'], r['mrn'], r['first_name'], r['last_name'], date.fromisoformat(r['dob']), r['phone'] or '', r['language'])


@_holds_connection
def get_patient(conn, patient_id: int) -> Patient:
    r = conn.execute('SELECT * FROM patients WHERE id = ?', (patient_id,)).fetchone()
    if r is None:
        raise KeyError(patient_id)
    return _patient(r)


@_holds_connection
def search_patients(conn, name_fragment: str) -> list[Patient]:
    """Find patients whose last name contains the fragment (case-insensitive)."""
    # The fragment is user input. It is bound as a parameter, never pasted into the SQL text, and LIKE's own
    # wildcards (% and _) are escaped so the fragment is matched literally.
    escaped = name_fragment.replace('\\', '\\\\').replace('%', '\\%').replace('_', '\\_')
    rows = conn.execute("SELECT * FROM patients WHERE last_name LIKE ? ESCAPE '\\' ORDER BY last_name, first_name",
                        (f'%{escaped}%',)).fetchall()
    return [_patient(r) for r in rows]


@_holds_connection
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


@_holds_connection
def get_appointment(conn, appointment_id: int) -> Appointment:
    r = conn.execute('SELECT * FROM appointments WHERE id = ?', (appointment_id,)).fetchone()
    if r is None:
        raise KeyError(appointment_id)
    return _appt(r)


@_holds_connection
def appointments_for_provider_day(conn, provider_id: int, local_day: str) -> list[Appointment]:
    rows = conn.execute("SELECT * FROM appointments WHERE provider_id = ? AND local_date = ? AND status = 'booked' ORDER BY start_utc",
                        (provider_id, local_day)).fetchall()
    return [_appt(r) for r in rows]


@_holds_connection
def count_overbooks(conn, provider_id: int, local_day: str) -> int:
    """Overbooks scheduled for a provider's local day: every overbook that was not cancelled, seen or not."""
    return conn.execute("SELECT COUNT(*) FROM appointments WHERE provider_id = ? AND local_date = ? AND overbook = 1 AND status != 'cancelled'",
                        (provider_id, local_day)).fetchone()[0]


@_holds_connection
def list_appointments(conn, clinic_id: str, limit: int, offset: int) -> list[Appointment]:
    rows = conn.execute('SELECT * FROM appointments WHERE clinic_id = ? ORDER BY start_utc, id LIMIT ? OFFSET ?', (clinic_id, limit, offset)).fetchall()
    return [_appt(r) for r in rows]


@_holds_connection
def update_cancellation(conn, appointment_id: int, cancelled_at: str, cancelled_by: str, late_fee: float) -> None:
    conn.execute("UPDATE appointments SET status = 'cancelled', cancelled_at = ?, cancelled_by = ?, late_fee = ? WHERE id = ?",
                 (cancelled_at, cancelled_by, late_fee, appointment_id))


@_holds_connection
def set_status(conn, appointment_id: int, status: str) -> None:
    conn.execute('UPDATE appointments SET status = ? WHERE id = ?', (status, appointment_id))
