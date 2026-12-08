# Reply to Information Security

The scheduler already records an appointment ID for bookings, cancellations, and reminders. An auditor with patient-record access can use that ID to look up the appointment, then follow its patient ID to the medical record number (MRN). An authorized records custodian can also run a read-only lookup and provide a report scoped to the events under review.

I recommend keeping MRNs in patient records and logging appointment IDs. An MRN directly identifies a patient, and adding it to routine logs could spread it to log collectors, archives, and support exports. The lookup gives auditors the MRN when they need it while keeping access subject to patient-record permissions.

If the audit requires the MRN as it appeared at the time of the event, or requires evidence to be retained independently of the scheduler database, please share the required events, fields, and retention period. We can review a dedicated audit trail with restricted access, access logging, and a defined retention period, with MRNs included only where required.
