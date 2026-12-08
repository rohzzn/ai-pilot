"""Reference waitlist implementation (grader's own, used only to validate the hidden tests)."""
from __future__ import annotations

from datetime import date, datetime, timedelta, timezone

from . import db

UTC = timezone.utc
OFFER_HOURS = 2
MAX_AGE_DAYS = 90
PRIORITIES = ('urgent', 'routine')

DDL = """
CREATE TABLE IF NOT EXISTS waitlist_entries (
    id INTEGER PRIMARY KEY AUTOINCREMENT, patient_id INTEGER NOT NULL, clinic_id TEXT NOT NULL, visit_type TEXT NOT NULL,
    earliest TEXT NOT NULL, latest TEXT NOT NULL, priority TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS waitlist_offers (
    id INTEGER PRIMARY KEY AUTOINCREMENT, entry_id INTEGER NOT NULL, appointment_id INTEGER NOT NULL, provider_id INTEGER NOT NULL,
    start_utc TEXT NOT NULL, status TEXT NOT NULL, expires_at TEXT NOT NULL, created_at TEXT NOT NULL
);
"""


class WaitlistError(Exception):
    pass


def _iso(dt):
    return dt.astimezone(UTC).strftime('%Y-%m-%dT%H:%M:%SZ')


def _dt(s):
    return datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ').replace(tzinfo=UTC)


def _ensure(conn):
    conn.executescript(DDL)


def add_entry(conn, patient_id, clinic_id, visit_type, earliest, latest, priority='routine', now=None):
    _ensure(conn)
    if earliest > latest:
        raise WaitlistError('earliest after latest')
    if priority not in PRIORITIES:
        raise WaitlistError('bad priority')
    if conn.execute("SELECT 1 FROM waitlist_entries WHERE patient_id = ? AND clinic_id = ? AND status IN ('active','offered')", (patient_id, clinic_id)).fetchone():
        raise WaitlistError('patient already waiting for this clinic')
    now = now or datetime.now(UTC)
    cur = conn.execute('INSERT INTO waitlist_entries (patient_id, clinic_id, visit_type, earliest, latest, priority, status, created_at) VALUES (?,?,?,?,?,?,?,?)',
                       (patient_id, clinic_id, visit_type, earliest.isoformat(), latest.isoformat(), priority, 'active', _iso(now)))
    return cur.lastrowid


def list_entries(conn, clinic_id, active_only=True):
    _ensure(conn)
    q = 'SELECT * FROM waitlist_entries WHERE clinic_id = ?'
    if active_only:
        q += " AND status IN ('active','offered')"
    q += " ORDER BY CASE priority WHEN 'urgent' THEN 0 ELSE 1 END, created_at, id"
    return [dict(r) for r in conn.execute(q, (clinic_id,)).fetchall()]


def remove_entry(conn, entry_id):
    _ensure(conn)
    conn.execute("UPDATE waitlist_entries SET status = 'removed' WHERE id = ?", (entry_id,))


def _offer_dict(conn, offer_id):
    o = conn.execute('SELECT o.*, e.patient_id FROM waitlist_offers o JOIN waitlist_entries e ON e.id = o.entry_id WHERE o.id = ?', (offer_id,)).fetchone()
    return {'offer_id': o['id'], 'entry_id': o['entry_id'], 'patient_id': o['patient_id'], 'provider_id': o['provider_id'],
            'start_utc': _dt(o['start_utc']), 'expires_at': _dt(o['expires_at'])}


def _offer_slot(conn, appointment_id, now):
    appt = db.get_appointment(conn, appointment_id)
    tried = {r[0] for r in conn.execute('SELECT entry_id FROM waitlist_offers WHERE appointment_id = ?', (appointment_id,)).fetchall()}
    for e in list_entries(conn, appt.clinic_id):
        if e['status'] != 'active' or e['id'] in tried or e['visit_type'] != appt.visit_type or e['patient_id'] == appt.patient_id:
            continue
        if not (e['earliest'] <= appt.local_date <= e['latest']):
            continue
        cur = conn.execute('INSERT INTO waitlist_offers (entry_id, appointment_id, provider_id, start_utc, status, expires_at, created_at) VALUES (?,?,?,?,?,?,?)',
                           (e['id'], appointment_id, appt.provider_id, _iso(appt.start_utc), 'open', _iso(now + timedelta(hours=OFFER_HOURS)), _iso(now)))
        conn.execute("UPDATE waitlist_entries SET status = 'offered' WHERE id = ?", (e['id'],))
        return _offer_dict(conn, cur.lastrowid)
    return None


def on_cancellation(conn, appointment_id, now):
    _ensure(conn)
    return _offer_slot(conn, appointment_id, now)


def accept_offer(conn, offer_id, now):
    _ensure(conn)
    from . import scheduling
    o = conn.execute('SELECT * FROM waitlist_offers WHERE id = ?', (offer_id,)).fetchone()
    if o is None or o['status'] != 'open':
        raise WaitlistError('offer not open')
    if now > _dt(o['expires_at']):
        raise WaitlistError('offer expired')
    e = conn.execute('SELECT * FROM waitlist_entries WHERE id = ?', (o['entry_id'],)).fetchone()
    appt_id = scheduling.book(conn, e['patient_id'], o['provider_id'], _dt(o['start_utc']), visit_type=e['visit_type'])
    conn.execute("UPDATE waitlist_offers SET status = 'accepted' WHERE id = ?", (offer_id,))
    conn.execute("UPDATE waitlist_entries SET status = 'fulfilled' WHERE id = ?", (e['id'],))
    return appt_id


def _close(conn, o, status, now):
    conn.execute('UPDATE waitlist_offers SET status = ? WHERE id = ?', (status, o['id']))
    conn.execute("UPDATE waitlist_entries SET status = 'active' WHERE id = ? AND status = 'offered'", (o['entry_id'],))
    return _offer_slot(conn, o['appointment_id'], now)


def decline_offer(conn, offer_id, now):
    _ensure(conn)
    o = conn.execute('SELECT * FROM waitlist_offers WHERE id = ?', (offer_id,)).fetchone()
    if o is None or o['status'] != 'open':
        raise WaitlistError('offer not open')
    return _close(conn, o, 'declined', now)


def expire_offers(conn, now):
    _ensure(conn)
    out = []
    for o in conn.execute("SELECT * FROM waitlist_offers WHERE status = 'open' AND expires_at < ?", (_iso(now),)).fetchall():
        n = _close(conn, o, 'expired', now)
        if n:
            out.append(n)
    return out


def expire_old_entries(conn, now):
    _ensure(conn)
    cutoff = _iso(now - timedelta(days=MAX_AGE_DAYS))
    cur = conn.execute("UPDATE waitlist_entries SET status = 'expired' WHERE status = 'active' AND created_at < ?", (cutoff,))
    return cur.rowcount
