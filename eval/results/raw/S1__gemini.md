Here is the summary of the Discharge Readiness Dashboard – Sprint 6 Review (Wednesday, November 18, 2026):

1. 5-Bullet Summary

Sprint 6 Demo & UI Enhancements: Sam demoed the updated unit view, which now sorts patients closest to discharge readiness to the top and resolves the bug where discharged patients stayed on the list for an hour. He will also add an expected discharge time column and a color legend based on feedback.
Data Accuracy & Monitoring: Tom identified that the "pending consults" column is currently always green because the Clarity extract is missing the pending-consult flag. He will fix the extract and implement an automated Teams alert for failed nightly loads or row count drops exceeding 20%.
Go-Live Delayed for Phased Rollout: To accommodate the data fix and nurse training, go-live was pushed from December 7 to Monday, December 14, starting on just two units (4 West and 5 South) before expanding to the remaining two units in January.
Pilot Scope & Refresh Rate: The team agreed on a 15-minute data refresh rate for the pilot (deferring real-time updates) and decided to exclude observation-status patients from version one.
Unresolved Issues: Two key questions remain open—whether Social Work's requested "barriers to discharge" exists as a discrete Epic field, and who will own after-hours support after go-live. (Note: Grace also reminded attendees that the north parking garage closes December 1 for repairs.)

2. Action Items

Owner	Task	Due Date
Tom Becker	Add the pending-consult flag to the Clarity extract	November 25, 2026
Grace Kim	Schedule training sessions and send invites to 4 West and 5 South charge nurses	November 30, 2026
Lena Ortiz, MD	Get sign-off on the six readiness criteria from 4 West and 5 South charge nurses	December 1, 2026
Sam Okafor	Add an "expected discharge time" column and a color legend to the dashboard	December 2, 2026
Tom Becker	Set up an automatic Teams data-quality alert for failed nightly loads or >20% row count drops	December 3, 2026
Priya Shah	Write a one-page user guide for nurses to post at workstations	December 4, 2026
Grace Kim	Raise post-go-live support ownership at the steering committee	TBD

3. Decisions Made

Refresh Rate: The dashboard will refresh every 15 minutes during the pilot; real-time updates will be revisited afterward.
Go-Live & Rollout Plan: Go-live moves from December 7 to Monday, December 14, launching on 4 West and 5 South first, with the other two units added in January.
Version 1 Scope: Observation-status patients will be excluded from version one.

4. Open Questions

Social Work "Barriers to Discharge" Field: Is "barriers to discharge" (e.g., housing, pending equipment delivery) a discrete field in Epic that can be pulled, or is it free text in social work notes? (Requires confirmation from an Epic analyst; no owner assigned yet.)
Post-Go-Live Support Ownership: Who will own after-hours/on-call support (e.g., at 2 a.m.) once the dashboard is live, given that Nursing Informatics owns the workflow and BI owns the code but lacks staffing for on-call coverage? (Grace will raise this at the steering committee.)

Would you like me to draft a follow-up email based on this summary for the team?