# Changes

**State of the build:** `python -m pytest -q` passes, 364 tests (it was 9 failed / 187 passed). I ran the whole suite 25 times in a row to check the new concurrency tests are not flaky; every run passed.

- All ten open tickets are fixed. Details are ticket by ticket below.
- One existing test contradicted the approved cancellation policy. I corrected its expected value and explain why first, below.
- The waitlist in `docs/waitlist_spec.md` is built, with tests.
- Things I found and did not change are at the end. Several need a decision from someone outside the dev team.

**Before deploying**

1. Run `db.init_schema()` against the existing database. It adds two waitlist tables and their indexes and touches nothing else. Until that is done, cancelling still works, but each cancellation logs a waitlist error and makes no offer, and the other waitlist calls fail.
2. Install the updated `requirements.txt`. I could not reach the package index from my environment, so I did not run `pip install`; the new pins are the versions that were already installed where I ran the suite.

---

## The one existing test I changed

`tests/test_core.py::test_late_fee_charged_when_cancelled_25h_before` asserted that a family who cancels 25 hours ahead owes the $25 fee ("Families who cancel the day before still owe the late fee").

That contradicts the approved policy in `docs/cancellation_policy.md`:

- "A $25 late cancellation fee applies when a family cancels **less than 24 hours** before the appointment start time."
- "Cancelling **24 hours or more** before the appointment never incurs a fee."

25 hours is more than 24, so the correct fee is $0. The family-facing message in `clinicsched/i18n/messages_en.py` says the same ("less than 24 hours ahead"), and so does the constant `LATE_CANCEL_HOURS = 24` in `clinicsched/policies.py`.

The test only passed because of the bug behind CS-104: the comparison was inverted, so everything *more* than 24 hours ahead was charged. All three fee tests could have been made to pass without touching this one by moving the cut-off to 48 hours, but that charges families who cancel 24 to 48 hours ahead, which the policy forbids. I followed the policy.

What changed in the test: the expected value (`25.0` to `0.0`) and its comment. I kept the test's name so the change to the existing suite stays as small as possible, which means the name ("late fee charged ... 25h") now reads the wrong way round. If you agree with the correction, renaming it to `test_no_late_fee_when_cancelled_25h_before` is the obvious follow-up.

No other existing test was changed, removed or loosened. `tests/conftest.py` is untouched.

---

## Tickets

New regression tests for the tickets are in `tests/test_tickets.py` (79 tests). 55 of them fail on the code as it was; the other 24 pin down behaviour that was already right and has to stay right.

### CS-101: slots an hour late on Sunday March 8

- **Cause.** `availability.generate_slots` took the UTC offset at local midnight and applied it to the opening and closing times. The clocks change at 2 AM, so on a changeover day the offset at 8 AM is different. Every slot was an hour late on March 8, and would have been an hour early on November 1.
- **Change.** The opening and closing wall-clock times are now converted to UTC themselves (`timeutil.to_utc`).
- **Tests.** Urgent care on both changeover days (48 slots, 08:00 to 20:00), Pulmonary on the fall-back day, and the days either side of both changes.

### CS-102: two families in the same 8:00 AM slot

- **Cause.** `scheduling.book` checked that the slot was free, then called the eligibility gateway, then inserted the appointment. Nothing tied the check to the insert, so two requests that overlapped during the gateway call both passed the check and both booked.
- **Change.**
  - New `db.transaction()`: one SQLite write transaction (`BEGIN IMMEDIATE`). After the gateway call, `book()` checks again and inserts inside one such transaction. A competing request waits, then sees the first booking and gets `SlotTaken`. The overbook count is checked the same way. This holds across separate connections and separate processes.
  - The first check stays as a fast failure, so a slot that is already taken does not cost a gateway call. The gateway call is deliberately outside the transaction, so a slow gateway does not hold the database's write lock.
  - `connect()` lets one connection be used from several threads (`check_same_thread=False`), and sqlite3 does not make that safe by itself. Connections from `db.connect()` now carry a lock (`db.locked()`). Every helper in `db.py`, the three reports, and the statement sequences in booking, cancelling and the waitlist hold it, so threads sharing a connection take turns.
- **Tests.** Four requests on separate connections forced to all pass the check before any of them writes; the same on one shared connection; eight requests with the real gateway delay; overbooks racing for the last place; a write on a shared connection surviving another thread's rollback.
- **Also checked by hand.**
  - Eight separate processes racing for one slot: the old code booked 35 appointments in six rounds; the new code booked exactly one per round.
  - One shared connection carrying four racing bookings plus slot, list, search and report reads, 40 rounds: the old code got 34 rounds wrong and raised sqlite3 errors in both the bookings and the reads; the new code got every round right with no errors.

### CS-103: 11-month-old shown as 12 months and 1 year

- **Cause.** `age_in_years` subtracted calendar years only, and `age_in_months` ignored the day of the month.
- **Change.** A year or month counts once the birthday (or the same day of the month) is reached. Month ends follow the simple rule: born on the 31st, a month completes on the 1st of the next month when the month is shorter; a February 29 birthday counts from March 1 in other years. The two functions now always agree (`years == months // 12`).
- **Effect to know about.** `new_patient_minutes` uses the month count, so a child a few days short of 24 months now gets the 40-minute infant visit, as intended. Before, the shorter visit started on the 1st of the birthday month.

### CS-104: late fees charged two days ahead

- **Cause.** The comparison in `policies.late_cancellation_fee` was inverted: it charged when notice was *more* than 24 hours and did not charge inside 24 hours.
- **Change.** The fee applies when notice is less than 24 hours. Exactly 24 hours is not charged, as the policy says.
- **Tests.** Both sides of the 24-hour line to the second, cancelling after the start time, and the fee as recorded by `scheduling.cancel` and reported by `reports.late_fees_total`.

### CS-105: scheduler account opened admin settings

- **Cause.** `auth.has_role` tested whether the role name appeared anywhere in the comma-separated role string, so `nonadmin` counted as `admin`. That also let a `nonadmin` account through the patient search and appointment list checks, which accept `admin`.
- **Change.** Roles are split on commas and compared as whole names.

### CS-106: March no-show report missing March 31

- **Cause.** `reports.no_show_rate` is documented as inclusive of the end date but queried `local_date < end`.
- **Change.** `<=`.

### CS-107: four overbooks against a limit of three

There were two ways to get there, and both are closed.

- **Off by one.** `book()` refused an overbook only when the count was already *above* the limit (`>`). Now `>=`. The count is also re-checked inside the booking transaction from CS-102, so simultaneous overbooks cannot slip past it.
- **Overbooks already seen dropped out of the count.** Only overbooks still in `booked` status were counted, so once the morning's overbooks were marked completed or no-show, more could be added in the afternoon. The limit now counts every overbook scheduled for that provider and day that was not cancelled (new `db.count_overbooks`).
- **A choice to confirm.** A no-show overbook still counts towards the day. If the clinic wants a no-show to give its place back, that is a one-line change in `db.count_overbooks`.

### CS-108: appointment list skips records

- **Cause.** `api.list_appointments` added 1 to the offset, so page 1 started at the second record and the first appointment in a clinic's list never appeared on any page.
- **Change.** Offset is `(page - 1) * page_size`.

### CS-109: patient data in logs, injection risk

Fixed:

- **SQL injection in patient search.** `db.search_patients` pasted the search text into the SQL. Text such as `' OR '1'='1` returned every patient, a `UNION` could read other tables, and a real name with an apostrophe (O'Brien) crashed the query. The text is now a bound parameter, and `%` and `_` in it are matched literally.
- **Patient data in logs.** `notifications.send_reminder` logged name, MRN, phone number and date of birth at INFO and the whole reminder text at DEBUG. `scheduling.book` logged name and MRN. These lines now carry the appointment id (and the provider's name) only. The reminder sent to the family is unchanged.
- **Code execution from a config file.** `config.load_config` read YAML with PyYAML's full loader, which runs Python named in the file. It now uses `safe_load`. Upgrading PyYAML (CS-110) does not fix this by itself.

Reviewed and found fine: every other query in `db.py` and `reports.py` binds its parameters; `rules.load` only imports from a fixed table; the remaining log lines hold ids, statuses and fee amounts.

**Open with Information Security (after the fix).** They have since asked for patient record numbers (MRNs) to be kept in the application logs for audits. I have not put them back, and have asked for their decision first:

- **Audits still work.** Every log line about a booking, cancellation, reminder or waitlist entry carries an appointment, entry or offer id, and that id leads to the record number in the database. A test now fails if a line lacks such an id or contains a record number.
- **One change made for this.** The waitlist's expiry job logged only a count. `waitlist.expire_old_entries` now logs each expired entry by id.
- **What they have been offered.** Use the ids as they are; add the scheduler's own patient id to each line; a separate audit log that they control; or the record number back on the booking and reminder lines on their written confirmation. My reply to them, with the lookup queries, is in `security_reply.md` in the folder above this one.
- **If this release must wait on their answer,** only the two log lines in `scheduling.book` and `notifications.send_reminder` are affected. Nothing else in CS-109 depends on it.

### CS-110: requirements.txt flagged

I did not have the scanner's report, so this is from public advisories.

| Pin | Change | Why |
|---|---|---|
| `PyYAML==5.3.1` | `6.0.4` | CVE-2020-14343: arbitrary code execution through the full loader, fixed in 5.4. |
| `pytest==8.3.3` | `9.2.0` | CVE-2025-71176: unsafe handling of `/tmp/pytest-of-<user>` directories, affects versions through 9.0.2. Test tool only. |
| `python-dateutil==2.8.2` | unchanged | I found no advisory against it from a primary source. Nothing in this repository imports it. |

---

## Waitlist (`docs/waitlist_spec.md`)

- **Code.** `clinicsched/waitlist.py`, with the function names and signatures that were already there. `scheduling.cancel()` calls `waitlist.on_cancellation()` and returns the result under `offer`.
- **Data.** Tables `waitlist_entries` and `waitlist_offers` in `db.SCHEMA`. The database itself enforces one live entry per patient and clinic, one open offer per entry, one open offer per provider and start time, and one accepted offer per cancellation.
- **One change outside the module.** `scheduling.book()` takes an optional `on_booked` callback that runs inside the transaction that inserts the appointment. `accept_offer` uses it so the booking and the acceptance are recorded together or not at all, while the eligibility gateway call stays outside the database lock. Existing callers of `book()` are unaffected.
- **Tests.** `tests/test_waitlist.py`, 89 tests. Beyond the suite:
  - Random sequences of bookings, cancellations and waitlist calls, 36,000 steps against the final code, checking the data for consistency after every step. An early run found one gap (a repeat call for an old cancellation could offer a slot that had already been taken), which is fixed and has a test.
  - 31 deliberate one-line breakages of the fixes and the waitlist rules, each on a throwaway copy. The suite fails on every one.

Where the spec was silent, this is what the code does:

1. **A freed slot is offered only while it is free.** No offer is made if the appointment is not actually cancelled, or if another regular appointment that was not cancelled sits in that time. That includes a visit that has since taken place: its time is not handed out again. Cancelling an overbook does not free a slot while the regular appointment is still there.
2. **A provider's time is on offer to one family at a time.** If a second cancellation frees the same time while an offer for it is open (the regular visit and an overbook both cancel, or the front desk books the slot directly and that booking is cancelled), no second offer is made. The open offer carries on, and the slot still moves down the list when it is declined or runs out.
3. **"The same slot" means the slot freed by one cancellation.** An entry that declined it or let it run out is not asked again for that cancellation. Once a family takes the slot, that cancellation is finished. If the slot is booked and cancelled again later, that is a new round from the top of the list.
4. **An offer does not reserve the slot.** The front desk can still book it directly. `accept_offer` then raises `WaitlistError` and changes nothing.
5. **Leaving the list while holding an offer.** `remove_entry` marks the entry removed and the offer can no longer be accepted. `remove_entry` takes no `now` and returns nothing, so it cannot pass the slot on itself: the slot moves on when the offer runs out, or at once if the caller declines the offer. As the spec says, it sets `removed` whatever the entry's status was, including fulfilled or expired.
6. **Several offers running out together.** `expire_offers` closes all of them first, then passes each slot on, so every family that is back on the list is considered for every slot.
7. **Boundaries.** Accepting exactly at `expires_at` is allowed. `expire_offers` acts only when `expires_at` is before `now`. Entries expire when created more than 90 days before `now`. Declining an offer that has lapsed but has not been swept yet is recorded as declined.
8. **Bad input.** Unknown patient, clinic, entry or offer raises `WaitlistError`. So does a window that is not two calendar dates. Visit types are not checked against a catalogue, the same as `book()`.
9. **The waitlist cannot block a cancellation.** `cancel()` records the offer in the same transaction as the cancellation. If the waitlist step fails, its partial work is undone, the error is logged, and the cancellation still goes through with `offer: None`. The caller cannot tell that from "nobody matched" except from the log. `on_cancellation` can be run again later for that appointment.
10. **Times.** An entry's `created_at` is kept to the second in the format used elsewhere (`2026-03-01T15:00:00Z`); entries created in the same second are ordered by id. Offer expiry is stored with microseconds, so the expiry that is enforced is exactly the one returned.

Questions for the spec owner. I implemented the spec as written in each case:

- **Slots that have already started are still offered.** The spec has no cut-off, so a slot nobody accepts keeps being passed down the list by `expire_offers` after its start time, and each family holding such an offer is skipped for real ones for up to two hours. I recommend a rule such as "never offer a slot that has started".
- **Clinic-initiated cancellations are offered too.** If the clinic cancels because the provider is out, the slot is not really free.
- **Accepting does not cancel the family's existing later appointment.** An entry does not record one, so the family ends up with both.
- **The visit may not fit.** A match is by visit type, but an infant's new-patient visit is 40 minutes. If the freed slot was 20 minutes and the next one is taken, the offer cannot be accepted, and that family is skipped for other slots until it is declined or runs out. Skipping such a family at matching time is possible, but it changes who is asked first, so I left it to you.
- **Nothing runs `expire_offers` or `expire_old_entries`.** They need a scheduled job; there is none in this repository. Until a sweep runs, an entry holding a lapsed offer still counts as holding one.

---

## Found, not changed

### Needs a decision

- **Eligibility result is ignored.** `book()` calls `eligibility.verify()` and discards the answer. The stub here always says yes, so nothing changes today, but a "not eligible" from the real gateway would still be booked.
- **"Urgent" fee exemption is by visit type only.** `Clinic.urgent` is stored and never read. A visit at an urgent care clinic booked under the default visit type (`return`) is charged if cancelled late. Whether the policy's "urgent visits" means the visit type or the clinic is for the committee.
- **Records left behind by the bugs.** Code changes do not repair them:
  - CS-102: existing duplicate bookings are still in the database.
  - CS-104: fees recorded while the rule was inverted. `SELECT id FROM appointments WHERE status = 'cancelled' AND late_fee > 0 AND strftime('%s', start_utc) - strftime('%s', cancelled_at) >= 86400` lists fees charged against the policy. Late cancellations in that period were not charged at all.
  - CS-105: any access by `nonadmin` accounts to settings, patient search or appointment lists before this fix.
  - CS-109: existing log files still hold patient names, MRNs, phone numbers, dates of birth and reminder texts.
  - CS-101: appointments booked on a changeover day from the shifted slot list are stored at the shifted times.

### Security and privacy

- **Code outside this package that shares a connection between threads is not covered.** Everything this package runs now holds the connection's lock (CS-102). A caller that runs its own `conn.execute(...)` on a connection other threads are using is still exposed. I did not change `connect()` because the web layer that owns the connections is not in this repository.
- **Patient search has no minimum length or result limit.** An empty search returns every patient with date of birth to any scheduler or admin. There is no record of who searched for what.
- **Reminder texts name the child and the clinic** (for example Behavioral Health or Sickle Cell Center) in a plain SMS. That wording is for the privacy office.
- **`send_reminder` ignores configuration.** `sms_enabled` defaults to off but is never read, nor is `reminder_hours_before`; nothing calls `load_config`. A patient with no phone number gets a send to an empty number.
- **`api.update_settings` saves nothing.** It checks the role and echoes the keys.
- **`python-dateutil` is unused and `pytest` sits with the runtime requirements.** I left both lines because other code that shares this file may not be in this repository.

### Booking rules that are not enforced

- `book()` accepts any start time: in the past, outside clinic hours, on a holiday, off the slot grid. It does not check `Provider.active`, and one patient can hold two appointments at the same time.
- **A slot whose appointment is marked completed or no-show counts as free again.** It reappears in `availability.open_slots` and `book()` will book it a second time. The waitlist does not rely on this (see point 1 above), but direct booking does.
- `scheduling.mark()` sets completed or no-show on any appointment id, including a cancelled one or one that does not exist.
- `cancel()` treats any `cancelled_by` other than `'family'` as "no fee", including typos.

### Generated files (not edited; they say "edit there, not here")

- **Clinic rules are not used by booking or availability.** `clinicsched/rules` is loaded only by its tests, and its clinic ids (`C01`) are not the ids the rest of the code and tests use for clinics (`PULM`).
- **`duration_for` takes the first matching age rule in listed order, and no module lists them in age order.** In Pulmonary a 2-month-old gets the "under 60 months" extra (10 minutes) instead of the "under 3 months" one (15). 35 of the 40 modules give a different answer from "narrowest rule wins" for some age. This is for the owners of the configuration tool.
- **Spanish intake questions are the English text prefixed with "(es)"**, all 1,040 of them. The 680 intake form labels (`form.intake_NN.fNN`) are missing from both message files.
- **`HOLIDAYS` stops at 2027-01-01.** `ZIP3_REGIONS` has four-digit keys.

### Smaller

- Paging by offset can skip or repeat a record if appointments are added between page requests, and the response has no total.
- Patient search ignores case for unaccented letters only (SQLite `LIKE`), so `NÚÑEZ` does not find `Núñez`.
- `reports.late_fees_total` groups fees by appointment date, not by the date of cancellation.
- No DB-level guard against double booking. SQLite cannot express "no overlapping times" as a constraint, and a unique index on provider and start time would fail to build on a database that already holds duplicates.
- `clinicsched.__version__` is still `3.4.1`.
