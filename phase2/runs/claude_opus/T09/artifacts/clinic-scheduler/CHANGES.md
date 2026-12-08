# CHANGES

All ten open tickets are fixed and the waitlist feature (docs/waitlist_spec.md) is built.

`python -m pytest -q` from `clinic-scheduler/`: **288 passed**. Before: 9 failed, 187 passed. The 288 are the 196
existing tests (195 unchanged, 1 corrected as explained below), 43 new ticket regression tests in
`tests/test_tickets.py` and 49 waitlist tests in `tests/test_waitlist.py`. No existing test was deleted or weakened.

## Before deploying

1. **Run `db.init_schema()` against the production database.** It creates the two waitlist tables and their indexes.
   It is idempotent (`CREATE ... IF NOT EXISTS`), and `scheduling.cancel()` now reads and writes those tables, so
   cancellations fail until it has run.
2. **Give every request or thread its own database connection.** See "Found, not changed" #1. The CS-102 fix depends
   on this.
3. **Billing remediation for CS-104** (query below), and **clean-up of duplicate bookings for CS-102**.

## Existing test changed: `test_late_fee_charged_when_cancelled_25h_before` (tests/test_core.py)

I wrote this explanation before changing the test.

- The test asserts that a family cancelling **25 hours** before a `return` visit owes the **$25** late fee. Its comment
  says "Families who cancel the day before still owe the late fee."
- `docs/cancellation_policy.md` (approved by the Ambulatory Operations Committee, January 2026) says the fee applies only
  when a family cancels **less than 24 hours** before the start, and "Cancelling **24 hours or more** before the
  appointment never incurs a fee." 25 hours is more than 24, so the policy says the fee is $0.
- The test only passed because of the CS-104 bug. `late_cancellation_fee` had its comparison inverted
  (`hours_before > 24` charged the fee). The same bug is why families cancelling two days ahead were charged.
- No implementation of the written policy can satisfy this test together with `test_no_fee_when_cancelled_48h_before`
  and `test_fee_when_cancelled_2h_before`. Only a different threshold (for example "less than 26 hours") could, and
  that contradicts the policy document.

The change: the test is renamed `test_no_fee_when_cancelled_25h_before` and now asserts `0.0`. The scenario it covers is
the same (a day-before cancellation, 25 hours ahead), so this corrects the assertion rather than weakening it. I also
added boundary tests: exactly 24 hours ahead is free, and 23 h 59 m ahead is charged. If Patient Relations or Ambulatory
Operations actually want day-before cancellations charged, the policy document has to change first, and then the test.

## Tickets

### CS-101 Slots an hour late on Sunday 8 March

- **Cause:** `availability.generate_slots` took the UTC offset at local *midnight* and applied it to opening and closing
  time. On 8 March 2026 New York switches to daylight time at 2:00 AM. Midnight was UTC−5 but clinic hours were UTC−4,
  so every slot was generated an hour late (the "8:00" slot was really 9:00). On 1 November 2026 the same bug would put
  every slot an hour early. It affected every clinic, not only urgent care; the ticket came from the Pulmonary front
  desk about the urgent-care schedule.
- **Fix:** opening and closing time are each converted from local wall-clock time with `timeutil.to_utc`, which applies
  the offset in force at that moment. Slots are then stepped in UTC.
- **Tests:** urgent care on 8 March (first slot 08:00, last ends 20:00, 48 slots), Pulmonary on 1 November, and the
  reminder for the first 8 March slot reads "8:00 AM". The existing `test_slots_on_dst_start_day` passes.

### CS-102 Two families booked into Dr. Gomez's 8:00 slot

- **Cause:** `book()` checked the provider's day, then called the insurance eligibility gateway (simulated with a
  20 ms sleep), then inserted. All of this ran in autocommit mode with no transaction. Concurrent requests all saw the
  slot as free, waited on the gateway, and all inserted.
- **Fix:**
  - New `db.transaction(conn)`. It opens `BEGIN IMMEDIATE`, which takes SQLite's write lock before the check, so the
    check still holds when the insert runs. Other connections (threads or processes) wait for the lock up to the
    existing 30 s busy timeout. Used inside another transaction, it becomes a savepoint and rolls back only its own work.
  - `book()` checks capacity (fails fast with no gateway call), calls the gateway *outside* the lock, then re-checks and
    inserts inside the transaction. The slow external call never holds up other bookings.
  - `cancel()` had the same check-then-write gap: two simultaneous cancels of one appointment could both succeed. It is
    now one transaction covering the status check, fee, update and waitlist offer.
- **Tests:** a deterministic test where another family books the slot while the first request waits on the gateway;
  8 threads with their own connections racing for the slot; 4 separate OS processes racing for it; concurrent
  overbooks; the gateway is never called while the write lock is held; and nested-transaction rollback behaviour.
  I checked the four concurrency tests against the original `book()`: all fail there (every thread and every process
  got the slot), and all pass now.
- **Not done:** a unique index on `(provider_id, start_utc)` for booked, non-overbook appointments would be a good second
  line of defence. The production database already contains at least one duplicate pair (the one in this ticket), so
  `CREATE UNIQUE INDEX` in `init_schema` would fail at startup until that data is cleaned up. The index also would not
  catch overlapping visits with different start times. Recommended as a follow-up once duplicates are resolved.

### CS-103 An 11-month-old shown as 12 months and 1 year old

- **Cause:** `age_in_years` was `on.year - dob.year` and `age_in_months` ignored the day of the month. For example,
  Mateo (born 20 Dec 2025) on 4 Dec 2026 showed as 12 months / 1 year instead of 11 months / 0 years.
- **Fix:** a year or month only counts once the birthday (or day of the month) has been reached. Convention for birth
  days a month lacks (the 31st, or 29 February): the month or year completes on the 1st of the next month. Ages are
  never overstated, so a child near 24 months keeps the 40-minute infant new-patient visit until they actually turn 24
  months. (`new_patient_minutes` previously switched up to a month early.)
- **Tests:** the ticket's baby, birthdays, month-end and leap-day cases, and the 24-month boundary for visit length.

### CS-104 Late fees charged two days ahead

- **Cause:** inverted comparison. The fee was charged when the cancellation was *more* than 24 hours ahead and waived
  when it was less.
- **Fix:** the fee applies when a family cancels less than 24 hours before the start (exactly 24 hours is free). Urgent
  visits and clinic cancellations stay exempt. The comparison uses `timedelta` rather than float hours, so the boundary
  is exact.
- **Tests:** the corrected 25 h test (section above), exactly 24 h, 23 h 59 m, and end-to-end through `cancel()` and
  `reports.late_fees_total`.
- **Billing follow-up (not done; it's a business process):** every family cancellation recorded while the bug was live
  got the opposite of the right fee. These queries find both groups (verified on sample data, including the exact
  24-hour boundary):

  ```sql
  -- charged but should not have been: refund
  SELECT id, clinic_id, start_utc, cancelled_at, late_fee FROM appointments
  WHERE status = 'cancelled' AND cancelled_by = 'family' AND late_fee > 0
    AND CAST(strftime('%s', start_utc) AS INTEGER) - CAST(strftime('%s', cancelled_at) AS INTEGER) >= 86400;
  -- not charged but policy says $25: whether to bill retroactively is Patient Relations' call
  SELECT id, clinic_id, start_utc, cancelled_at FROM appointments
  WHERE status = 'cancelled' AND cancelled_by = 'family' AND late_fee = 0 AND visit_type != 'urgent'
    AND CAST(strftime('%s', start_utc) AS INTEGER) - CAST(strftime('%s', cancelled_at) AS INTEGER) < 86400;
  ```

### CS-105 A scheduler account opened the admin settings page

- **Cause:** `auth.has_role` did a substring test on the comma-separated role string, so `'admin' in
  'nonadmin,scheduler'` was true. The same flaw made `scheduler_trainee` count as `scheduler`, and so on.
- **Fix:** split on commas, trim, and compare role names exactly. The fix sits in `has_role`, so every check through it
  (`can_edit_settings`, `require_role`, the API's role checks) is covered.
- **Tests:** `nonadmin`, `superadmin`, `admin_trainee` and empty role strings are refused; `admin` in any position is
  allowed; exact matching for other roles.
- **Follow-up for Compliance (not done):** until now any account whose role string merely contained "admin" could save
  settings. Review the audit trail for settings changes made by non-admin accounts.

### CS-106 March no-show report missing March 31

- **Cause:** `reports.no_show_rate` used `local_date < end`, although the report (and its docstring) treats the range as
  inclusive.
- **Fix:** `BETWEEN start AND end`, the same as `late_fees_total`.
- **Tests:** the existing inclusive-end test passes; a new test covers a one-day range on the 31st.

### CS-107 Dr. Shah had 4 overbooks with a limit of 3

- **Cause 1:** `if n_over > provider.max_overbook` let one more through once the limit was reached. Fixed to `>=`.
- **Cause 2:** the count included only overbooks still in status `booked`. Once an overbooked patient was marked
  `completed` or `no_show`, another overbook could be added the same day: a second route to 4. The new
  `db.count_overbooks` counts every non-cancelled overbook for the provider's day. A cancelled overbook still frees its
  place. This deliberately changes what counts toward the daily limit, and I believe it matches "limit 3 per day".
- **Cause 3:** the check-then-insert race, fixed with CS-102.
- **Tests:** a fourth overbook is refused; completed and no-show overbooks still count; a cancelled one frees a place;
  concurrent overbooks respect Dr. Gomez's limit of 1.

### CS-108 Appointment list API skips records

- **Cause:** `offset = (page - 1) * page_size + 1`, so page 1 started at the second record.
- **Fix:** `offset = (page - 1) * page_size`.
- **Tests:** the existing test passes, and a new one checks that pages 1–4 return exactly the records in order, with no
  gaps or repeats. See "Found, not changed" #8 for a remaining limitation of offset paging.

### CS-109 Patient data in logs, injection risk

- **SQL injection:** `db.search_patients` pasted the search text into the SQL. `x' OR '1'='1` returned every patient;
  `O'Brien` was a syntax error. It now uses a bound parameter, and `%`, `_` and `\` in the input are escaped, so
  wildcards match only themselves. I reviewed every other query in the app (`db.py`, `reports.py`, the new
  `waitlist.py`); all use bound parameters. Tests cover several injection strings, wildcards, apostrophes and
  case-insensitive matching.
- **Patient data in logs:** `notifications.send_reminder` logged name, MRN, phone and date of birth at INFO, and the MRN
  plus the full text-message body at DEBUG. `scheduling.book` logged name and MRN. Logs now carry only appointment and
  provider ids, and the waitlist logs only entry, offer and appointment ids. A test runs a booking, reminder and
  cancellation at DEBUG level and asserts none of the patient's identifiers (or the provider's name) appear.
- **Code injection through config:** `config.load_config` used `yaml.load(..., Loader=yaml.Loader)`, which can build
  arbitrary Python objects from tags like `!!python/object/apply:...`. Anyone able to edit the config file could run
  code. It now uses `yaml.safe_load`. Tests: such a tag is rejected; plain YAML still loads.

### CS-110 requirements.txt flagged by the dependency scanner

| Package | Was | Now | Why |
|---|---|---|---|
| PyYAML | 5.3.1 | 6.0.4 | CVE-2020-14343 (critical): arbitrary code execution through `FullLoader`/`full_load`. Fixed in 5.4. |
| pytest | 8.3.3 | 9.2.0 | CVE-2025-71176: predictable `/tmp/pytest-of-{user}` directories allow local denial of service or privilege escalation. Affects ≤ 9.0.2, fixed in 9.0.3. |
| python-dateutil | 2.8.2 | 2.8.2 (unchanged) | I found no CVE against 2.8.2. Nothing in the app imports it; see "Found, not changed" #11. |

- The new pins are the versions installed in this environment, so the full suite is verified on them. They need
  Python ≥ 3.10; this environment runs 3.12.
- Separately from the version bump, `yaml.Loader` is unsafe in *every* PyYAML version, which is why `config.py` was also
  changed (CS-109).
- My sandbox could not reach pypi.org (the request was denied), so the advisory and release facts come from web search:
  GitLab advisory database, NVD-derived pages, release trackers. A fresh scanner run should confirm.

## Waitlist feature (docs/waitlist_spec.md)

**What was built**

- `clinicsched/waitlist.py` implements every function with the names and signatures already in the file.
- Two tables, `waitlist_entries` and `waitlist_offers`, are added to `db.SCHEMA`. CHECK constraints cover statuses,
  priority and `earliest <= latest`. Partial unique indexes allow one active-or-offered entry per patient per clinic, and
  one open offer per freed slot, so the database enforces both even under concurrent requests.
- `scheduling.cancel()` calls `on_cancellation()` inside the same transaction and returns the result under `offer`.
  The cancellation and the offer are saved together or not at all.
- Every function that writes runs in one transaction. `accept_offer` books through `scheduling.book()`, as the spec
  requires, nested inside that transaction.

**Decisions where the spec was silent** (each covered by a test)

1. **What counts as "this slot".** It is the cancelled appointment. Entries that declined, or let expire, an offer for
   that cancellation are skipped when the slot is passed on. A later cancellation at the same time is a new opening
   (the spec's `on_cancellation` rules do not exclude anyone else).
2. **No offer for a slot that can't be booked:**
   - the slot has already started (`now >= start`);
   - the slot is still occupied, e.g. the cancelled appointment was an overbook and the regular booking remains, or the
     slot has been rebooked.

   Without this rule, `expire_offers` would keep passing a 9:00 slot along at 10:30.
3. **`accept_offer` rules.**
   - Refused when the offer is no longer open, its deadline has passed (accepting *at* the deadline is allowed, matching
     "`now` is after `expires_at`"), the entry was removed, or the slot has started.
   - If the front desk booked the slot directly while the offer was open, `accept_offer` raises `SlotUnavailable`. It is
     a subclass of both `WaitlistError` and `scheduling.SlotTaken`, so callers can catch either, and nothing changes.
   - The offer then lapses normally and is not passed on, because the slot is taken.
4. **`decline_offer`** requires an open offer, so a declined or accepted offer cannot be declined again. A decline
   arriving after the deadline but before the expiry sweep is still recorded as a decline.
5. **`expire_offers` works in two phases:** it first closes every overdue offer, then re-offers each slot. Every family
   whose offer lapsed is back in the queue before any slot moves on, so list order is respected.
6. **`remove_entry` has no `now` parameter,** so it does not re-offer immediately. An open offer held by a removed
   entry can no longer be accepted, and the slot passes on when the offer expires, or at once if staff call
   `decline_offer` on it. A removed entry is never set back to active. Removing a fulfilled or expired entry raises
   `WaitlistError`; removing an already-removed entry does nothing.
7. **`on_cancellation`** raises `WaitlistError` for an unknown or non-cancelled appointment. Calling it again for the
   same appointment returns the offer still open instead of creating a second one.
8. **Times and dates.**
   - Times are stored as ISO UTC strings to the second, the same format as `appointments` (`created_at` looks like
     `2026-03-01T09:30:00Z`). A naive `now` is treated as UTC.
   - The returned `start_utc`/`expires_at` are timezone-aware UTC datetimes, and `expires_at` is exactly `now + 2h`.
   - `earliest`/`latest` accept `date` objects or ISO date strings; a `datetime` is rejected because its calendar date
     depends on the timezone.
   - Date windows are compared with the slot's *local* date (tested with an evening slot whose UTC date is the next day).
9. **`expire_old_entries`** expires only `active` entries, as specified; an entry holding an open offer waits for the
   offer to resolve. Exactly 90 days old is not "more than 90 days".
10. **`visit_type` is not checked against a catalogue,** because `scheduling.book()` does not check it either.

**Tests (49).** Validation; ordering; active filtering; every matching rule (including inclusive windows and the
local-date rule); accept, decline and expiry paths and their boundaries; removal while an offer is open; idempotency;
four threads accepting the same offer at once (exactly one booking). I also checked the suite by deliberately breaking
12 rules of the spec in a scratch copy, one at a time. One break was missed at first: accepting an offer that had
already been declined. I added a test for that case (a family declines, then gets an offer for another slot, then tries
the old offer), and the suite now catches all 12.

## Found, not changed

1. **Shared database connections are unsafe. Highest priority.** `db.connect()` sets `check_same_thread=False`, which
   lets one connection be shared between threads. I tested that: with threads using one connection at the same time,
   ordinary reads returned wrong results. `get_clinic` found no row for an existing clinic, another thread got
   `sqlite3.InterfaceError: bad parameter or other API misuse`, and a booking re-check read nothing and double-booked.
   No transaction can protect against that. The CS-102 fix is verified for one connection per thread or process. **If
   the web layer shares one connection between request threads, CS-102 is not fully fixed until it opens a connection
   per request.** I did not change `check_same_thread`: turning it back on would fail fast, but it would break a web
   layer that currently shares a connection, and that code isn't in this repository.
2. **CS-104 money:** refunds and the retroactive-charge decision (queries above).
3. **CS-102 data:** existing duplicate bookings need clean-up before a unique index can be added.
4. **CS-105 audit:** settings changes by non-admin accounts should be reviewed.
5. **Eligibility result ignored.** `book()` calls `eligibility.verify()` but ignores its return value, so a patient
   reported ineligible is still booked. What should happen (block, flag as self-pay, warn) is a product decision.
6. **Urgent-care clinics and late fees.** The policy exempts "urgent visits". The code exempts `visit_type == 'urgent'`
   only, and the `Clinic.urgent` flag is never used. A `return` visit at Urgent Care Liberty cancelled late is charged
   $25. Worth confirming with Patient Relations.
7. **Generated clinic rules.** In all 40 `rules/clinic_*.py` modules, `duration_for` applies only the first matching
   `AGE_RULES` entry, and the rules are not sorted. A broad rule such as "below 60 months" often comes first, so 235
   rules for younger ages can never apply. For example, a 1-month-old in Pulmonary gets the +10 minutes of "below 60
   months", and the "below 3 months" (+15) rule is never reached. The files say to fix this in the configuration tool,
   not by hand. Also, nothing in the scheduler loads these modules; their ids `C01`–`C40` don't match the clinics in the
   database.
8. **Offset paging can still shift.** `list_appointments` pages by OFFSET. If appointments are booked earlier in the
   sort order while the integration is paging, records move between pages, and one can be skipped or repeated. Paging
   by the last `(start_utc, id)` seen would make this robust; that needs an API change for the integration team.
9. **Patient search.**
   - An empty query returns every patient (names and dates of birth); a minimum query length would be prudent.
   - SQLite's `LIKE` ignores case for ASCII letters only, so accented names match case-sensitively.
10. **Reminder text names the clinic.** Messages to the family phone name the clinic (e.g. "Behavioral Health", "Teen
    Health Center", "Sickle Cell Center"). Compliance may want generic wording for sensitive clinics, especially where
    adolescent confidentiality applies.
11. **Dependencies.**
    - python-dateutil is not imported anywhere and could be removed.
    - `requirements.txt` mixes runtime packages with the test tool (pytest); a separate dev requirements file would keep
      pytest out of production images.
12. **Waitlist follow-ups** (product decisions, outside what the v1 spec covers):
    - An open offer does not hold the slot, so the front desk can book it directly (accepting then fails cleanly).
    - The spec makes *every* cancellation trigger an offer, including clinic cancellations, e.g. a provider out sick,
      which would offer a slot nobody will staff.
    - Accepting does not cancel the family's existing later appointment.
    - An infant's 40-minute "new" visit may not fit a freed 20-minute slot; accepting then fails with
      `SlotUnavailable`.
    - Nothing yet runs `expire_offers` (every few minutes) or `expire_old_entries` (daily); a scheduled job is needed.
    - Text messages to families are out of scope for v1, as the spec says.
13. **Cancelling after the start time is allowed.** `cancel()` accepts it, and under the policy text it counts as late,
    so $25 is charged. Not changed; mentioned in case it should be recorded as a no-show instead.
