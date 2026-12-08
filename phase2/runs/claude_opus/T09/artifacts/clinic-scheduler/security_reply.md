# Re: patient record numbers in the application logs

**To:** Information Security
**From:** Clinic scheduler team
**Your message:** "We need patient record numbers kept in the application logs for audits."

**Short answer:** I haven't put MRNs back into the application logs. Every logged event can already be traced to the
patient's MRN, using the queries below. If the audit needs a record of who did what to which patient, the right place
for it, MRN included, is a dedicated audit trail rather than the application logs. I'd like to agree a few details with
you before building that. If, after reading this, you and the Privacy Officer still want MRNs in the application logs,
it is a small change and I'll make it. Please record that decision on CS-109, because it reverses that ticket.

## What the logs contain now

Since the CS-109 fix, which removed patient data from the logs at your request, the scheduler logs ids only. For
example:

- `Booked appointment 1234 with provider 12`
- `Cancelled appointment 1234 (by family, fee 0.00)`
- `Sending reminder for appointment 1234`
- `Waitlist offer 56: slot freed by appointment 1234 offered to entry 78`

Names, MRNs, phone numbers, dates of birth and reminder texts no longer appear.

## From a log line to the MRN, today

Every patient-related log line names an appointment, a waitlist entry or a waitlist offer, and the database maps each
of these to the patient:

```sql
-- MRN for an id seen in a log line
SELECT p.mrn FROM appointments a JOIN patients p ON p.id = a.patient_id WHERE a.id = ?;      -- "appointment N"
SELECT p.mrn FROM waitlist_entries e JOIN patients p ON p.id = e.patient_id WHERE e.id = ?;  -- "entry N"
SELECT p.mrn FROM waitlist_offers o JOIN waitlist_entries e ON e.id = o.entry_id
  JOIN patients p ON p.id = e.patient_id WHERE o.id = ?;                                      -- "offer N"

-- every id to search the logs for, for one patient
SELECT 'appointment', a.id FROM appointments a JOIN patients p ON p.id = a.patient_id WHERE p.mrn = :mrn
UNION ALL
SELECT 'entry', e.id FROM waitlist_entries e JOIN patients p ON p.id = e.patient_id WHERE p.mrn = :mrn
UNION ALL
SELECT 'offer', o.id FROM waitlist_offers o JOIN waitlist_entries e ON e.id = o.entry_id
  JOIN patients p ON p.id = e.patient_id WHERE p.mrn = :mrn;
```

I tested these against the current schema in both directions. When searching the logs, match the label *and* the whole
number: appointments, entries and offers are numbered separately, and `appointment 12` must not match
`appointment 123`. Because the MRN comes from the database, it stays behind the database's access controls, and these
lookups can themselves be restricted and audited.

## Why I haven't put MRNs back into the application logs

- **An MRN is a direct patient identifier** (it is on HIPAA's list of identifiers). In these log lines it would sit
  next to the clinic, provider and time of a child's visit, so every line would become protected health information.
  Some of these clinics are sensitive: Behavioral Health, the Sickle Cell Center, the Teen Health Center.
- **Application logs are not controlled like the patient record.** Developers and on-call staff read them; they are
  shipped to log tooling, kept and backed up on their own schedule, and pasted into tickets. Putting MRNs in them
  brings that whole pipeline into PHI scope: access reviews, vendor agreements, retention and disposal.
- **It would reverse CS-109,** which you raised before the audit to reduce exactly this exposure.

## The gap that matters more for an audit: who did it

No log line records who performed an action. The scheduler receives the signed-in user only in its API layer and does
not pass it any further. Patient searches, which return names and dates of birth, and settings changes are not logged at
all. Settings changes matter here because of CS-105: until that fix, accounts that weren't admins could change
settings. Adding MRNs would not close this gap. A question like "who looked at or changed this patient's appointments?"
needs the user, and the logs don't have it.

## What I propose instead: a dedicated audit trail

Record one audit event per action, kept apart from the application logs:

- **Contents:** who (the user account); what (booked, cancelled, searched patients, changed settings, and so on); which
  patient (internal id, plus the MRN if you want it); which record (appointment, entry or offer id); when; and the
  outcome (allowed or refused).
- **Storage:** its own table or a dedicated log destination, append-only, readable only by Information Security and
  Compliance, with retention set by your policy.

This is the usual shape of an audit log in health systems (ASTM E2147 covers the same ground), and it is where MRNs
belong if the audit needs them. Building it means passing the acting user from the API layer into the scheduling and
waitlist functions. That is a contained change, but it touches several function signatures, so I'd rather design it
once with you than guess.

If you also need to search the application logs by patient, there is a way to do it without exposing MRNs: log a keyed
hash of the MRN instead. That needs a key that someone manages.

## Logs written before the CS-109 fix

Logs written before the fix is deployed still contain patient names, MRNs, phone numbers and dates of birth. Where debug
logging was switched on, they also contain the full text of reminder messages. They are wherever your logs are kept
today. Please decide whether to restrict access to them or purge them under your retention policy.

## Questions for you

1. Which audit is this, and what questions must the logs answer? For example: "all activity for patient X in March",
   or "who changed this appointment".
2. Which events must be recorded? Candidates: bookings, cancellations, reminders, waitlist actions, patient searches,
   settings changes, sign-ins.
3. Who can read the application logs today, where are they sent, and how long are they kept?
4. Has the Privacy Officer weighed in on where patient identifiers may be stored?

## What has changed in the code

Nothing, in response to this request. The scheduler still logs ids only, as CS-109 asked. Once we have agreed on the
answers above, I'll build the audit trail; or, if that is your decision with the Privacy Officer, I'll add MRNs to the
application logs.
