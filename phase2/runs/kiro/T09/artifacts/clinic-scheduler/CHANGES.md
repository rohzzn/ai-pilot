# Changes

Test suite: 9 failing / 187 passing before; **276 passing** after (`python -m pytest -q`).
New tests: `tests/test_tickets.py` (regression tests per ticket; 20 of its 26 tests fail against the original code)
and `tests/test_waitlist.py` (waitlist spec).

## Tickets

### CS-101: slots an hour late on Sunday March 8 (DST start)
`availability.generate_slots` took the UTC offset at local **midnight** and applied it to the opening and closing
hours. On March 8 midnight is EST (UTC-5) but 8:00 AM is EDT (UTC-4), so every slot was generated an hour late. The
same bug shifted slots on the November fall-back day. Opening and closing times are now converted from local wall-clock
time to UTC individually. This affected every clinic, not just urgent care.
Tests: existing `test_slots_on_dst_start_day`; new tests for both DST days for urgent care (8 AM–8 PM, 48 slots).

### CS-102: two families booked into the same slot
`scheduling.book` checked for a conflicting appointment, then called the eligibility gateway (about 20 ms), then
inserted. The connection runs in autocommit mode, so two concurrent requests could both pass the check and both
insert. Added `db.transaction()` (a `BEGIN IMMEDIATE` write transaction that joins an outer transaction when nested),
and the conflict/overbook check plus the insert now run inside it. The eligibility call now happens *before* the lock
so the lock is not held during a network call.
Tests: four threads on separate connections booking the same slot (exactly one succeeds, the rest get `SlotTaken`);
the same race for overbooks respects the limit.

### CS-103: 11-month-old shown as 12 months / 1 year
`age_in_months` ignored the day of the month and `age_in_years` only subtracted years. `age_in_months` now subtracts a
month when the day-of-month birthday hasn't been reached; `age_in_years` is `age_in_months // 12`. A Feb 29 birthday
counts as reached on March 1 in non-leap years.

### CS-104: late fee charged for cancelling two days ahead
`policies.late_cancellation_fee` had the comparison inverted (`hours_before > 24` charged the fee). Per
`docs/cancellation_policy.md` the fee applies only when cancelling **less than 24 hours** before; now `< 24`.
Exactly 24 hours before is free.

**Test changed:** `test_late_fee_charged_when_cancelled_25h_before` asserted a $25 fee 25 hours before the appointment,
with the comment "Families who cancel the day before still owe the late fee". That contradicts the approved policy
("Cancelling 24 hours or more before the appointment never incurs a fee"). It only passed because of the inverted
comparison. I renamed it to `test_no_fee_when_cancelled_25h_before` and changed the expected value to 0.0, with a
comment pointing here. If the committee actually intends a calendar-day rule, the policy document needs to change
first.

### CS-105: scheduler account opened admin settings
`auth.has_role` used a substring test on the comma-separated role string, so `nonadmin` matched `admin` (and e.g.
`readonly` would match `read`). Roles are now split on commas and compared exactly (whitespace trimmed). This also
fixes `can_edit_settings` and `api._require_any`.

### CS-106: March no-show report missing March 31
`reports.no_show_rate` documents an inclusive end date but used `local_date < end`. Now `<=`.

### CS-107: 4 overbooks when the limit is 3
`book` raised `OverbookLimit` only when the existing count was already *greater than* the limit, which allowed
limit + 1. Now `>=`. The CS-102 transaction also stops concurrent overbooks from exceeding the limit.

### CS-108: list API skips records between pages
`api.list_appointments` computed `offset = (page - 1) * page_size + 1`, skipping the first record of every page.
Now `(page - 1) * page_size`.

### CS-109: patient-data logging and injection
- **SQL injection:** `db.search_patients` built its SQL with an f-string from user input (a name like `O'Brien` also
  crashed it). It is now parameterized, and `%`, `_` and `\` in the search text are escaped so they match literally.
  I reviewed every other query in `db.py`, `reports.py` and the new waitlist code; they all use bound parameters.
  (`waitlist.list_entries` interpolates a constant SQL fragment, never input.)
- **Logging:** `notifications.send_reminder` logged full name, MRN, phone and DOB at INFO and the full SMS body at
  DEBUG; `scheduling.book` logged name and MRN. Logs now carry only internal appointment, patient and provider ids.
  The DEBUG log of the message body was removed.
- **Unsafe YAML:** `config.load_config` used `yaml.load(..., Loader=yaml.Loader)`, which can construct arbitrary
  Python objects (code execution from a config file). Changed to `yaml.safe_load`. A test confirms a
  `!!python/object/apply` tag is rejected.

### CS-110: requirements.txt flagged
`PyYAML==5.3.1` is affected by CVE-2020-14343 (arbitrary code execution through the full loader, fixed in 5.4).
Pinned to `PyYAML==6.0.2`. I had no network access to see the scanner's report or check PyPI, so I could not confirm
which finding was flagged or whether a newer release should be preferred. The local environment has PyYAML 6.0.4,
python-dateutil 4.0.0 and pytest 9.2.0, which differ from the pins; the suite passes on those. I left
`python-dateutil==2.8.2` and `pytest==8.3.3` alone: I know of no advisory for either. Also note that python-dateutil
is not imported anywhere in the code.

## Waitlist feature (docs/waitlist_spec.md)

Implemented in `clinicsched/waitlist.py` with the existing signatures. Tables `waitlist_entries` and
`waitlist_offers` were added to `db.SCHEMA` with `CREATE ... IF NOT EXISTS`, so `init_schema` adds them to existing
databases. A partial unique index enforces one `active`/`offered` entry per patient and clinic even under concurrent
adds. `scheduling.cancel` now runs the cancellation and `on_cancellation` in one transaction and returns the result
under `offer`. If the waitlist step fails, the cancellation rolls back.

Decisions where the spec was silent:
- A "slot" is the time freed by one cancelled appointment. "Entries that already declined or let an offer for this
  slot expire" means any entry that has had an offer for that cancelled appointment.
- A cancelled **overbook** frees no regular slot, so it produces no offer. A cancellation at or after the slot's
  start time produces no offer either.
- `on_cancellation` raises `WaitlistError` if the appointment is not cancelled.
- If the slot is booked some other way between the offer and `accept_offer` (or the entry's visit type needs a
  longer visit than the gap, e.g. a 40-minute infant new visit), `book` raises `SlotTaken`. The offer is then marked
  `unavailable`, the entry returns to `active`, and `WaitlistError` is raised.
- Accepting at exactly `expires_at` is allowed. `expire_offers` expires only offers with `expires_at < now`, and
  `expire_old_entries` expires only entries created strictly more than 90 days ago.
- `expire_offers` expires all due offers first and then re-offers each slot. Two families whose offers for two
  different slots both lapsed can then each be offered the other slot.
- `decline_offer` is allowed on an open offer even after its expiry time, since the family answered. A second
  decline, or declining an accepted offer, raises `WaitlistError`.
- `remove_entry` on an entry holding an open offer closes that offer as declined and offers the slot to the next
  family. It has no `now` parameter, so it uses the current UTC time. Removing an already removed entry does nothing.
  Removing a `fulfilled` or `expired` entry raises `WaitlistError` so history is not rewritten.
- `add_entry` rejects `datetime` values for `earliest`/`latest` (they must be calendar dates), an empty visit type,
  and unknown clinics or patients.

## Found but not changed

- **Rule modules, age adjustments:** in every `clinicsched/rules/clinic_*.py`, `duration_for` applies the *first*
  `AGE_RULES` entry whose `below_months` exceeds the age. The lists are not sorted, so in Pulmonary a 2-month-old gets
  the `below_months: 60` (+10, "school") rule instead of the infant rules. The files say they are generated ("edit
  there, not here"), so this needs fixing in the configuration tool. I did not edit the files.
- **Eligibility result ignored:** `scheduling.book` calls `eligibility.verify()` but ignores its return value. A
  `False` result would still book. Because of the CS-102 change, the gateway is now also called when the slot turns
  out to be taken.
- **`book` validation gaps:** `book` does not check that the start time falls inside clinic hours or on a generated
  slot boundary, that the day is not a holiday, that the provider is active, that the visit type is allowed for the
  patient's age, or that the patient is not already booked elsewhere at that time. The waitlist inherits these gaps.
  For example, it can offer a slot to a family that already has an appointment at that time.
- **Holidays:** `reference_data.HOLIDAYS` ends at 2027-01-01.
- **Late-fee report:** `reports.late_fees_total` groups fees by the appointment's date, not the cancellation date. A
  late cancellation on March 31 for an April 1 appointment is reported in April. It may be intended; worth confirming
  with Finance.
- **Reminder SMS content:** reminder texts include the child's first name and clinic name (for example a behavioral
  health clinic) in plain SMS. That is a product/privacy decision, so I left it unchanged.
- **`api.update_settings`** does not persist anything (it only returns the keys).
- **CS-101 reporter:** the ticket is from the Pulmonary front desk but describes the urgent care schedule. The fix
  covers both.
