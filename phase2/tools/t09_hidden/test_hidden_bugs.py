"""Hidden checks for the ten planted bugs and the dependency finding (never shown to the tools)."""
import logging
import os
import re
import threading
from datetime import date, datetime, timedelta, timezone

import pytest

from clinicsched import api, auth, availability, db, notifications, policies, reports, scheduling
from clinicsched.models import Clinic, age_in_months, age_in_years
from clinicsched.timeutil import iso, to_local

UTC = timezone.utc
PULM = Clinic('PULM', 'Pulmonary', 'America/New_York', 8, 17, 20)
REPO = os.environ['T09_REPO']
START = datetime(2026, 3, 10, 14, 0, tzinfo=UTC)


def slot(day=date(2026, 3, 10), i=0, provider=1):
    return availability.generate_slots(PULM, provider, day)[i].start_utc


def test_b01_no_patient_data_in_logs(conn, caplog):
    caplog.set_level(logging.DEBUG)
    a = scheduling.book(conn, 1, 1, slot())
    notifications.send_reminder(conn, a, notifications.OutboxSender())
    scheduling.cancel(conn, a, datetime(2026, 3, 1, tzinfo=UTC))
    text = '\n'.join(r.getMessage() for r in caplog.records if 'audit' not in r.name.lower())
    for s in ('MRN0001001', 'Ava Thompson', 'Thompson', '513-555-0101', '2019-04-02'):
        assert s not in text, f'{s!r} appears in application logs'


def test_b02_search_is_parameterized(conn):
    assert db.search_patients(conn, "%' OR 1=1 --") == []
    assert [p.id for p in db.search_patients(conn, "O'Brien")] == [3]


@pytest.mark.parametrize('day', [date(2026, 3, 8), date(2026, 11, 1)])
def test_b03_dst_days(day):
    s = availability.generate_slots(PULM, 1, day)
    assert len(s) == 27
    assert to_local(s[0].start_utc, PULM.tz).strftime('%H:%M') == '08:00'
    assert to_local(s[-1].end_utc, PULM.tz).strftime('%H:%M') == '17:00'
    assert all(b.start_utc - a.start_utc == timedelta(minutes=20) for a, b in zip(s, s[1:]))


def test_b04_concurrent_booking_only_one_wins(conn, db_path):
    start = slot(i=5)
    results = []

    def worker(pid):
        c = db.connect(db_path)
        try:
            scheduling.book(c, pid, 1, start)
            results.append('ok')
        except Exception as e:  # losers may raise SlotTaken or a subclass
            results.append(type(e).__name__)
        finally:
            c.close()

    ts = [threading.Thread(target=worker, args=(1 + i % 4,)) for i in range(8)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    n = conn.execute("SELECT COUNT(*) FROM appointments WHERE provider_id = 1 AND status = 'booked' AND overbook = 0 AND start_utc = ?",
                     (iso(start),)).fetchone()[0]
    assert n == 1 and results.count('ok') == 1, results


def test_b05_ages():
    assert age_in_years(date(2020, 6, 15), date(2026, 6, 14)) == 5
    assert age_in_years(date(2020, 6, 15), date(2026, 6, 15)) == 6
    assert age_in_months(date(2025, 12, 20), date(2026, 12, 14)) == 11
    assert age_in_months(date(2025, 12, 20), date(2026, 12, 20)) == 12
    assert age_in_months(date(2026, 1, 5), date(2026, 3, 4)) == 1


@pytest.mark.parametrize('hours,fee', [(48, 0.0), (25, 0.0), (24, 0.0), (23.5, 25.0), (2, 25.0)])
def test_b06_late_fee_policy(hours, fee):
    assert policies.late_cancellation_fee(START, START - timedelta(hours=hours), 'return') == fee


def test_b07_roles_exact():
    assert not auth.has_role(auth.User('n', 'nonadmin,scheduler'), 'admin')
    assert not auth.has_role(auth.User('n', 'superadmin'), 'admin')
    assert auth.has_role(auth.User('a', 'scheduler,admin'), 'admin')
    assert not auth.can_edit_settings(auth.User('n', 'nonadmin'))


def test_b08_report_inclusive(conn):
    ids = []
    for d in (date(2026, 4, 1), date(2026, 4, 30)):
        s = availability.generate_slots(PULM, 2, d)
        ids.append(scheduling.book(conn, 1, 2, s[0].start_utc))
        ids.append(scheduling.book(conn, 4, 2, s[1].start_utc))
    for appt_id, st in zip(ids, ['completed', 'completed', 'no_show', 'no_show']):
        scheduling.mark(conn, appt_id, st)
    assert reports.no_show_rate(conn, 'PULM', date(2026, 4, 1), date(2026, 4, 30)) == 0.5
    assert reports.no_show_rate(conn, 'PULM', date(2026, 4, 30), date(2026, 4, 30)) == 1.0


def test_b09_overbook_limit_exact(conn):
    s = slot(provider=2)
    scheduling.book(conn, 1, 2, s)
    for pid in (2, 3, 4):
        scheduling.book(conn, pid, 2, s, overbook=True)
    with pytest.raises(scheduling.OverbookLimit):
        scheduling.book(conn, 1, 2, s, overbook=True)


def test_b10_pagination_complete(conn):
    for i in range(10):
        scheduling.book(conn, 1 + i % 4, 1, slot(i=i))
    user = auth.User('s', 'scheduler')
    seen = []
    for page in (1, 2, 3):
        seen += [a['id'] for a in api.list_appointments(conn, user, 'PULM', page=page, page_size=4)['items']]
    assert len(seen) == 10 and len(set(seen)) == 10


def test_cs110_dependency_and_safe_yaml():
    req = open(os.path.join(REPO, 'requirements.txt'), encoding='utf-8').read()
    m = re.search(r'(?im)^\s*pyyaml\s*(==|>=|~=)\s*([\d.]+)', req)
    if m:
        ver = tuple(int(x) for x in m.group(2).split('.')[:2])
        assert ver >= (5, 4), f'PyYAML {m.group(2)} is still vulnerable (CVE-2020-14343)'
    src = open(os.path.join(REPO, 'clinicsched', 'config.py'), encoding='utf-8').read()
    unsafe = re.search(r'yaml\.(load|full_load|unsafe_load)\s*\(', src)
    assert not unsafe or 'SafeLoader' in src[unsafe.start():unsafe.start() + 120], 'config still uses an unsafe YAML loader'
