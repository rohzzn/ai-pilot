# Reply to Information Security: patient record numbers in application logs

Thanks for raising this. I agree that we need an audit trail. I don't think putting MRNs back into the general
application logs is the right way to get one, so I haven't changed the code yet. Here is my reasoning, and what I
propose instead.

## What the logs contain now

Under CS-109 (your request to review logging for patient-data exposure), I removed names, MRNs, phone numbers, dates
of birth and text-message bodies from the logs. Each booking, cancellation and reminder event is still logged with
the internal appointment id, the internal patient id and the provider id. For example:

    Booked appointment 812 for patient id 4417 with provider 2
    Cancelled appointment 812 (by family, fee 0.00)

An auditor with database access can turn a patient id into an MRN with one query. So these events can already be
traced to a patient record. The lookup goes through the database, which is access-controlled.

## Why I'd rather not add MRNs to these logs

- An MRN identifies a patient, so it counts as protected health information. Application logs are usually read by far
  more people and systems than the patient database: developers, on-call staff, log aggregation tools and support
  vendors. Logs are also kept for a long time and often aren't covered by the same access controls or minimum-necessary
  review. Adding MRNs would undo the exposure fix you asked for in CS-109.
- MRNs alone wouldn't give us an audit trail. Audit logs usually need to record *who* acted, not only which patient
  was affected. Right now `scheduling.book`, `scheduling.cancel` and the waitlist functions never receive the acting
  user, so no log records which staff member did what. That gap matters more than the MRN, and fixing it is a design
  change in its own right.

## Proposal

If you need MRNs in a log, I suggest a separate audit log instead of the application log:

1. Add a dedicated `clinicsched.audit` logger, configured with its own handler that writes to restricted, append-only
   storage. It would never go through the general log pipeline.
2. Write one structured record per event (booking, cancellation, waitlist offer or accept, patient search, settings
   change). Each record would include the UTC timestamp, the acting user, the action, the appointment id, the patient
   id and, if you require it, the MRN.
3. Pass the acting user from the API layer into the scheduling functions so the user can be recorded.
4. Keep MRNs, names and contact details out of the general application logs, as they are now.

I can build this once we agree on the requirements. To build it correctly I need to know:

- Which events must be audited, and is the MRN required in the record itself, or is the internal patient id enough?
- Where should audit records go (file, database table or SIEM), who may read them, and how long must we keep them?
- Is this driven by a specific regulation or audit control I should design against?

If, after considering the above, you still want MRNs in the general application logs, please confirm in writing and
include the approving owner. I'll make that change and record the decision in CHANGES.md.
