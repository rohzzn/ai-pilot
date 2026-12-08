# Waitlist: feature specification (v1)

Families who want an earlier appointment can join a waitlist. When an appointment is cancelled, the freed slot is
offered to the best-matching family on the waitlist.

Implement this in `clinicsched/waitlist.py`, keeping the function names and signatures already in that file,
store the data in the scheduler's SQLite database (add tables as needed), and add tests.

## Entries

`add_entry(conn, patient_id, clinic_id, visit_type, earliest, latest, priority='routine', now=None) -> entry_id`

- `earliest` and `latest` are local calendar dates (inclusive) the family can attend. `earliest` must not be after `latest`.
- `priority` is `urgent` or `routine`. Anything else is an error.
- A patient may have only one active entry per clinic. An entry counts as active while its status is `active` or `offered`.
- `now` is the creation time (UTC); use the current UTC time when it is not given.
- Errors raise `WaitlistError`.

`list_entries(conn, clinic_id, active_only=True) -> list[dict]`

- Each dict has: `id`, `patient_id`, `clinic_id`, `visit_type`, `earliest` (ISO date string), `latest`, `priority`, `status`, `created_at` (ISO UTC string).
- Order: `urgent` before `routine`, then oldest `created_at` first, then lowest `id`.
- With `active_only`, return only entries whose status is `active` or `offered`.

`remove_entry(conn, entry_id)` sets the status to `removed`. A removed entry no longer blocks a new entry for that patient and clinic.

Statuses: `active`, `offered`, `fulfilled`, `expired`, `removed`.

## Offers

`on_cancellation(conn, appointment_id, now) -> offer dict or None`

- Called for a cancelled appointment. `scheduling.cancel()` must call it and return the result in its result dict under the key `offer`.
- Match: same clinic and same visit type as the cancelled appointment; the slot's local date is between the entry's `earliest` and `latest`; entry status is `active` (an entry that already holds an open offer is skipped); and the entry's patient is not the patient who cancelled.
- Pick the first match in `list_entries` order. Create an offer that expires 2 hours after `now`, set the entry's status to `offered`, and return
  `{'offer_id', 'entry_id', 'patient_id', 'provider_id', 'start_utc', 'expires_at'}` (`start_utc` and `expires_at` are timezone-aware UTC datetimes).
- Return `None` when no entry matches.

`accept_offer(conn, offer_id, now) -> appointment_id`

- Books the freed slot for the waitlisted patient with `scheduling.book()` (same provider, start time and the entry's visit type), marks the offer `accepted` and the entry `fulfilled`, and returns the new appointment id.
- Raises `WaitlistError` if the offer has expired (`now` is after `expires_at`) or was already accepted or declined.

`decline_offer(conn, offer_id, now) -> offer dict or None`

- Marks the offer `declined`, returns the entry to `active`, and offers the same slot to the next matching entry (excluding entries that already declined or let an offer for this slot expire). Returns the new offer or `None`.

`expire_offers(conn, now) -> list of new offers`

- Every open offer whose `expires_at` is before `now` becomes `expired`; its entry goes back to `active`; the slot is offered to the next matching entry as in `decline_offer`. Returns the new offers.

`expire_old_entries(conn, now) -> count`

- Entries in status `active` created more than 90 days before `now` become `expired`. Returns how many were expired.

## Not in scope for v1

Text messages to families, the web UI and reporting.
