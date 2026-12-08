Discharge Readiness Dashboard: Sprint 6 Review

November 18, 2026 | 1:00–1:42 PM | Microsoft Teams

The team narrowed the pilot rollout and delayed go-live to allow time for a critical data fix and training. This recap is based solely on the supplied fictional test transcript, not actual CCHMC policy or operations.

1. Five-bullet summary
Pilot go-live moves to December 14, initially on 4 West and 5 South, rather than December 7 across all four units. Expansion to the remaining two units is planned for January.
A critical scoring defect needs correction: the pending-consults column is always green because the extract lacks the required flag. Tom will fix the extract by November 25.
Dashboard usability is improving: readiness-based sorting was demonstrated; an expected discharge time column and color legend are due December 2. The bug that kept discharged patients on the list for an hour is already fixed.
Pilot scope is defined: data will refresh every 15 minutes, and observation-status patients will be excluded from v1. Training, charge-nurse sign-off, and a one-page user guide will support launch.
Operational gaps remain: the team will add automated data-quality alerts, but the availability of discharge-barrier data and post-launch support ownership are unresolved.
2. Action items

All dates are in 2026. “Not specified” means no deadline was agreed in the transcript.

Owner	Task	Due dateTom Becker	Add the pending-consult flag to the Clarity extract to correct the always-green criterion.	November 25
Grace Kim	Arrange charge-nurse training for 4 West and 5 South and send invitations.	Invitations by November 30; session dates not specified
Lena Ortiz, MD	Obtain sign-off on all six readiness criteria from charge nurses on 4 West and 5 South.	December 1
Sam Okafor	Add the expected discharge time column and a color legend.	December 2
Tom Becker	Implement a Teams alert for load failures or row-count drops greater than 20%.	December 3
Priya Shah	Write the one-page user guide.	December 4
Grace Kim	Raise post-go-live ownership and support coverage at the steering committee.	Not specified

Already completed: Sam fixed the discharged-patient removal bug; it can be removed from the tracker.

3. Decisions made
Go-live: Move from December 7 to December 14.
Rollout: Launch on 4 West and 5 South only, with the other two units planned for January.
Refresh cadence: Use a 15-minute refresh during the pilot; revisit real-time updates afterward.
Patient scope: Exclude observation-status patients from v1.
4. Open questions
Discharge barriers: Is “barriers to discharge” available as a discrete, extractable Epic field, or only as free text in social work notes? An Epic analyst needs to confirm; no owner or deadline was assigned.
Post-launch ownership and support: Who owns the dashboard after go-live, and whom should nurses contact overnight? Nursing Informatics owns the workflow, BI owns the code, and BI cannot provide on-call support without additional staffing. Grace will escalate; no resolution deadline was set.

This recap separates agreed decisions, assigned work, completed work, and unresolved questions so missed attendees can see what changed and what needs follow-up.