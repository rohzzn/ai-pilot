# Changes

## Open Tickets

### CS-101 — DST slot generation offset
- **Files:** `clinicsched/availability.py`
- **What changed:** Updated `generate_slots()` to convert the clinic's local `open_hour` and `close_hour` directly into UTC via `ZoneInfo(clinic.tz)` (`datetime(..., hour, tzinfo=tz).astimezone(timezone.utc)`) instead of subtracting midnight's UTC offset.
- **Why:** On DST transition days (such as Sunday March 8, 2026, when `America/New_York` springs forward at 02:00 AM from EST `-05:00` to EDT `-04:00`), midnight has the pre-transition offset, shifting all daytime slots by an hour (09:00 instead of 08:00 on spring-forward, and 07:00 on fall-back). Converting each boundary timestamp in the clinic's `ZoneInfo` fixes both spring-forward and fall-back transitions.

### CS-102 — Concurrent double-booking race condition
- **Files:** `clinicsched/db.py`, `clinicsched/scheduling.py`
- **What changed:**
  - Added a `write_transaction()` context manager in `db.py` backed by SQLite `BEGIN IMMEDIATE` (with `SAVEPOINT` support for nested calls), a per-connection `threading.RLock` on a `sqlite3.Connection` subclass (for threads sharing a single connection), `PRAGMA busy_timeout = 30000`, and `PRAGMA journal_mode = WAL` for file-backed databases in `init_schema()`.
  - Added a partial unique index `ux_appt_provider_start_booked` on `appointments(provider_id, start_utc) WHERE status = 'booked' AND overbook = 0` as schema-level defense-in-depth (still allowing overbooks and rebooking cancelled slots).
  - Updated `scheduling.book()` to run `eligibility.verify(patient_id)` outside the database transaction and perform the conflict/overbook checks and `INSERT` atomically inside `db.write_transaction(conn)`.
- **Why:** Previously, `db.connect()` ran in autocommit mode (`isolation_level=None`) with no transaction or uniqueness constraint around the read-check-insert sequence, and the 20 ms `eligibility.verify()` call sat directly between checking existing bookings and inserting the row, making concurrent double-booking easy during busy periods.

### CS-103 — Off-by-one infant and child age calculations
- **Files:** `clinicsched/models.py`
- **What changed:** Fixed `age_in_years()` to subtract 1 when `(on.month, on.day) < (dob.month, dob.day)` and `age_in_months()` to subtract 1 when `on.day < dob.day`.
- **Why:** Previously both functions subtracted only year/month fields without checking whether the birthday / day-of-month had occurred yet, causing an 11-month-old baby born on Dec 20 to show as 12 months and 1 year old on Dec 14 (and affecting the `< 24` months cutoff in `new_patient_minutes()`).

### CS-104 — Inverted late cancellation fee comparison (and conflicting test)
- **Files:** `clinicsched/policies.py`, `tests/test_core.py`
- **What changed:** Changed `if hours_before > LATE_CANCEL_HOURS:` to `if hours_before < LATE_CANCEL_HOURS:` in `policies.late_cancellation_fee()`.
- **Why:** Per `docs/cancellation_policy.md` (and the English/Spanish reminders in `clinicsched/i18n/`), the $25 fee applies when a family cancels **less than 24 hours** before the appointment, and cancelling **24 hours or more** ahead never incurs a fee. The `>` operator inverted the rule, charging families who cancelled 48 hours ahead and waiving fees 2 hours ahead.
- **Test changed (`tests/test_core.py`):** `test_late_fee_charged_when_cancelled_25h_before` asserted that cancelling 25 hours ahead returned `25.0` (with comment `# Families who cancel the day before still owe the late fee.`). This test directly contradicts the approved policy in `docs/cancellation_policy.md` ("Cancelling 24 hours or more before the appointment never incurs a fee") and was only passing because of the inverted `>` bug. Updated it to `test_no_fee_when_cancelled_25h_before` asserting `0.0`, and added boundary tests at exactly 24 hours (`0.0`) and 23 hours 59 minutes (`25.0`).

### CS-105 — Substring match in role authorization
- **Files:** `clinicsched/auth.py`
- **What changed:** Updated `has_role()` to split `user.roles_csv` on commas, strip whitespace, and check exact set membership instead of `role in user.roles_csv`.
- **Why:** Substring matching caused `'admin' in 'nonadmin,scheduler'` to evaluate to `True`, allowing non-admin scheduler accounts to pass `can_edit_settings()` and access admin settings.

### CS-106 — Exclusive end date in no-show report
- **Files:** `clinicsched/reports.py`
- **What changed:** Changed `local_date < ?` to `local_date <= ?` in `no_show_rate()`.
- **Why:** `no_show_rate()` is specified as `start..end` inclusive, matching `late_fees_total()`, so `<` dropped appointments on the final day of the range (e.g., March 31).

### CS-107 — Off-by-one overbook limit
- **Files:** `clinicsched/scheduling.py`
- **What changed:** Changed `if n_over > provider.max_overbook:` to `if n_over >= provider.max_overbook:` in `scheduling.book()`.
- **Why:** Using `>` allowed `max_overbook + 1` overbooks (e.g., 4 overbooks when Dr. Shah's `max_overbook` is 3).

### CS-108 — Off-by-one pagination offset
- **Files:** `clinicsched/api.py`
- **What changed:** Changed `offset = (page - 1) * page_size + 1` to `offset = (page - 1) * page_size` in `api.list_appointments()`.
- **Why:** SQLite `OFFSET` is 0-based; adding 1 skipped the first record on page 1 (offset 1 instead of 0) and shifted every subsequent page.

### CS-109 — SQL injection and PHI exposure in logs
- **Files:** `clinicsched/db.py`, `clinicsched/scheduling.py`, `clinicsched/notifications.py`
- **What changed:**
  - Replaced string interpolation in `db.search_patients()` with a parameterized `LIKE ? ESCAPE '\'` query that escapes `\`, `%`, and `_` in `name_fragment`.
  - Removed patient full name and MRN from `scheduling.book()` log messages, logging only internal IDs (`appt_id`, `patient_id`, `provider_id`).
  - Removed patient full name, MRN, phone number, DOB, and full SMS body from `notifications.send_reminder()` INFO/DEBUG log messages, logging only non-PHI IDs (`appointment_id`, `patient_id`, `clinic_id`).
- **Why:** Interpolating `name_fragment` into SQL allowed arbitrary SQL injection and also crashed on legitimate names containing apostrophes (such as `"O'Brien"`). Logging patient names, MRNs, phone numbers, DOBs, and message content exposed protected health information (PHI) in application logs.

### CS-110 — Vulnerable PyYAML pin and unsafe YAML loader
- **Files:** `requirements.txt`, `clinicsched/config.py`
- **What changed:**
  - Upgraded `PyYAML==5.3.1` to `PyYAML==6.0.2` in `requirements.txt`.
  - Replaced `yaml.load(f, Loader=yaml.Loader)` with `yaml.safe_load(f)` in `config.load_config()`.
- **Why:** `PyYAML==5.3.1` is vulnerable to CVE-2020-14343 (arbitrary code execution via YAML deserialization). Furthermore, `config.load_config()` explicitly passed the unsafe `yaml.Loader`, which permits arbitrary Python object instantiation even on PyYAML 6.x; switching to `yaml.safe_load()` eliminates that execution vector.

---

## Waitlist Feature (`docs/waitlist_spec.md`)

- **Files:** `clinicsched/db.py`, `clinicsched/waitlist.py`, `clinicsched/scheduling.py`, `tests/test_waitlist.py`
- **What changed:**
  - Added `waitlist_entries` and `waitlist_offers` tables and supporting indexes (including partial unique index `ux_wl_entries_patient_clinic_active` enforcing one `active`/`offered` entry per patient per clinic) to `db.SCHEMA`.
  - Implemented all required functions in `clinicsched/waitlist.py` preserving the existing names and signatures: `add_entry`, `list_entries`, `remove_entry`, `on_cancellation`, `accept_offer`, `decline_offer`, `expire_offers`, and `expire_old_entries`.
  - Updated `scheduling.cancel()` to invoke `waitlist.on_cancellation(conn, appointment_id, now)` atomically within the cancellation transaction and return `'offer'` in its result dict.
  - Added comprehensive tests in `tests/test_waitlist.py` covering entry validation/uniqueness, ordering, removal, cancellation matching (including local-date vs UTC-date boundaries), offer acceptance/expiration, decline/expiry cascades, and 90-day entry expiration.

---

## Findings Not Changed (Out of Scope)

The following issues/quirks were noticed during review and intentionally left untouched to keep changes focused on the open tickets and waitlist specification:

1. **Generated clinic rule modules (`clinicsched/rules/clinic_*.py`):**
   - `AGE_RULES` lists are not sorted in ascending `below_months` order (e.g., in `clinic_01_pulmonary.py`, `below_months: 60` precedes `3`, `12`, `24`, `36`), and `duration_for()` `break`s on the first match, shadowing stricter younger-age rules.
   - Some generated visit type specs have unusual flags (e.g., `'telehealth': {'telehealth_ok': False}`).
   - File headers explicitly state these modules are generated by the clinic configuration tool and should be edited there, not in place, and no ticket requests modifying them.
2. **Unused dependency (`requirements.txt`):** `python-dateutil==2.8.2` is pinned in `requirements.txt` but not imported anywhere in the codebase. It has no known CVEs and was left in place to avoid breaking any external tooling expecting it.
3. **Unchecked `eligibility.verify()` return value (`clinicsched/scheduling.py`, `clinicsched/eligibility.py`):** `eligibility.verify()` is currently a latency stub that always returns `True`, and `scheduling.book()` ignores its return value rather than rejecting ineligible patients.
4. **Booking validations not enforced in `scheduling.book()`:** `book()` does not reject inactive providers (`provider.active == False`), bookings outside clinic hours or on holidays, double-booking the same patient into overlapping times, or overlap with `completed`/`no_show` appointments. Left unchanged to avoid breaking callers or tests that rely on current behavior.
5. **Unpersisted settings handler (`clinicsched/api.py`):** `api.update_settings()` checks admin permission and returns `{'saved': sorted(settings)}` without persisting settings, and `api.list_appointments()` hardcodes `page_size <= 500` rather than reading `config.DEFAULTS['max_page_size']`.
6. **Reminder edge case (`clinicsched/notifications.py`):** `send_reminder()` does not skip or warn when `patient.phone` is empty.
7. **Reference data (`clinicsched/reference_data.py`):** `HOLIDAYS` only covers 2026 and Jan 1, 2027, and `ZIP3_REGIONS` uses 4-digit keys (`'4000'`–`'4799'`) despite its name.
8. **Strict ISO timestamp parsing (`clinicsched/timeutil.py`):** `parse_iso()` only parses `%Y-%m-%dT%H:%M:%SZ` (no fractional seconds or `+00:00` offsets), and `hours_between()` is unused.
