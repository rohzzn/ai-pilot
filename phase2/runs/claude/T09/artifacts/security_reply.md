# Reply to Information Security: patient record numbers in the application log

**Re:** "We need patient record numbers kept in the application logs for audits."

## Short answer

I have not put patient record numbers (MRNs) back into the application log, and I would like your decision before anyone does.

Your audits are not blocked in the meantime. Every log line about a booking, cancellation, reminder or waitlist entry carries an id, and that id leads to the patient's record number in the scheduler database. The queries are below.

I am asking instead of just making the change for three reasons:

- **It undoes part of what I did under your ticket CS-109.** That ticket asked for a review of patient-data exposure in the logs. I removed the record number under it, together with the name, phone number and date of birth, because a record number identifies a patient on its own.
- **A log line cannot be unwritten.** Leaving the record number out loses nothing, because it can be looked up. Putting it in exposes it in every line written from then on, to everyone who can read the log.
- **I don't know who can read the application log, where it is shipped, or how long it is kept.** You do, and that decides whether it is a safe place for record numbers.

## What the log holds now

| What happened | Example line | Id to look up |
|---|---|---|
| Booking | `Booked appointment 17 with provider Dr. Lin` | appointment |
| Cancellation | `Cancelled appointment 17 (by family, fee 0.00)` | appointment |
| Reminder sent or skipped | `Sending reminder for appointment 17` | appointment |
| Waitlist entry added, removed or expired | `Waitlist entry 5 removed` | entry |
| Waitlist offer made, accepted, declined or expired | `Waitlist offer 9 accepted: entry 5 fulfilled by appointment 23` | offer, entry, appointment |

- **Before CS-109, only the booking and reminder lines carried the record number.** Cancellation lines never did, so tracing a cancellation has always gone through the database.
- **The test suite now checks this.** It runs bookings, reminders, cancellations and the waitlist steps, and fails if any line they write lacks an id or contains a record number.
- **One line needed fixing.** The waitlist's expiry job (new in this release) logged only a count. It now logs each expired entry by id.

## From a log line to a record number, and back

```sql
-- From a log line to the record number
SELECT p.mrn FROM appointments a JOIN patients p ON p.id = a.patient_id WHERE a.id = :appointment_id;
SELECT p.mrn FROM waitlist_entries e JOIN patients p ON p.id = e.patient_id WHERE e.id = :entry_id;
SELECT p.mrn FROM waitlist_offers o JOIN waitlist_entries e ON e.id = o.entry_id
  JOIN patients p ON p.id = e.patient_id WHERE o.id = :offer_id;

-- From a record number to everything to search the log for
SELECT 'appointment ' || a.id FROM appointments a JOIN patients p ON p.id = a.patient_id WHERE p.mrn = :mrn
UNION ALL
SELECT 'entry ' || e.id FROM waitlist_entries e JOIN patients p ON p.id = e.patient_id WHERE p.mrn = :mrn
UNION ALL
SELECT 'offer ' || o.id FROM waitlist_offers o JOIN waitlist_entries e ON e.id = o.entry_id
  JOIN patients p ON p.id = e.patient_id WHERE p.mrn = :mrn;
```

A waitlist offer involves two patients. The offer query gives the family the slot was offered to. The patient whose cancelled appointment freed the slot is found through `waitlist_offers.appointment_id`.

## What has not changed

- **Past activity.** Log files written so far are untouched. They still contain record numbers, and also names, phone numbers and dates of birth. How long to keep them is your decision.
- **The running system.** I have not deployed the CS-109 change. Until it is deployed, the scheduler logs as it did before.

## What the log cannot tell an audit

All three of these were true before CS-109, and record numbers in the lines would not fix them.

- **Who did it.** No line records the user. The booking and cancelling functions are not told who is calling them.
- **Who looked.** Searching for patients and listing appointments write no log line at all.
- **Two kinds of change.** Marking an appointment completed or no-show, and saving settings, write no line.

## Options

- **A. Use the ids already in the log.** No change. It works today with the queries above, at the cost of a database lookup per audit.
- **B. Add the scheduler's own patient id to each line.** That gives one search term per patient. It is a small change. I have held it back because patient records arrive with their id already set, so I cannot tell from the code whether that number is used only by the scheduler or is shared with other hospital systems. If it is only ours, the risk is low.
- **C. A separate audit log that your team controls.** One record per event with the record number, the action, the time and the user, written to a destination you choose and kept apart from the general application log. It is also where the three gaps above would be closed. I need your requirements to build it (questions 3 and 4).
- **D. Record numbers back in the general application log.** On the booking and reminder lines, as before, and never the name, phone number, date of birth or message text. I will make this change if you confirm it on CS-109 and confirm that the application log is stored and access-controlled as patient data.

**My recommendation:** A now, and C as the proper audit trail. D is your call, and I will do it on your confirmation.

## What I need from you

1. Do you need the record number itself in the log line, or is an id that leads to it enough?
2. Who can read the application log, where is it shipped, and how long is it kept?
3. Can your auditors query the scheduler database, or should we run the lookups for them?
4. For a separate audit log: which events, which fields, where should it be written, and how long must it be kept?
5. Is the scheduler's patient id used anywhere outside the scheduler?

If an audit already under way depends on finding record numbers in new log lines, tell me and I will sort that out before the release goes out.
