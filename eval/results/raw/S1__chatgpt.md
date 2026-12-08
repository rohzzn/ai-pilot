# Discharge Readiness Dashboard — Sprint 6 Review
**Meeting date:** November 18, 2026  
*Source note: The transcript is labeled a fictional test document for the CCHMC AI pilot, not real people, data, or policy.* 

## 1. Five-bullet summary
- **The dashboard now sorts patients by discharge readiness.** It tracks six criteria: medically stable, medications reconciled, follow-up booked, ride confirmed, teaching completed, and no pending consults. Expected discharge time and a color legend will be added next. 
- **A significant data defect needs correction:** the pending-consults column always displays green because the extract lacks the pending-consult flag, making readiness scores inaccurate. Tom committed to fixing the extract by November 25. 
- **Pilot go-live moved from December 7 to December 14, initially on 4 West and 5 South.** The discussion proposed adding the remaining two units in January. Training, charge-nurse criteria sign-off, and a one-page guide will support launch readiness. 
- **Pilot scope and reliability requirements were clarified:** refresh data every 15 minutes, exclude observation-status patients from v1, and add Teams alerts for failed loads or row-count drops greater than 20%.  
- **Two major questions remain unresolved:** whether discharge-barrier data can be extracted from Epic, and who will provide post-launch support. Separately, Sam reported that the bug leaving discharged patients on the dashboard for an hour is fixed. 

## 2. Action items

| Owner | Task | Due date |
|---|---|---|
| Tom Becker | Add the pending-consult flag to the Clarity extract to correct the pending-consults criterion. | November 25, 2026 |
| Grace Kim | Arrange charge-nurse training for 4 West and 5 South; send invitations. | Invitations by November 30, 2026; session dates not specified |
| Lena Ortiz | Obtain sign-off on all six criteria from charge nurses on 4 West and 5 South. | December 1, 2026 |
| Sam Okafor | Add expected discharge time and a color legend to the dashboard. | December 2, 2026 |
| Tom Becker | Add automatic Teams alerts for load failures or row-count drops greater than 20%. | December 3, 2026 |
| Priya Shah | Write a one-page user guide for nurses. | December 4, 2026 |
| Grace Kim | Raise post-go-live ownership and support at the steering committee. | Not specified |

These assignments and deadlines were explicitly stated in the meeting; no deadline was given for the steering-committee escalation.    meeting_transcript

## 3. Decisions made

**Refresh cadence:** Use a 15-minute refresh during the pilot and revisit real-time updates afterward. 

**Launch timing and scope:** Move go-live to December 14, 2026, starting with 4 West and 5 South rather than all four units. January expansion was proposed, but no exact expansion date was set. 

**Patient inclusion:** Exclude observation-status patients from version one because they follow a different workflow. 

**Completed defect:** Treat the discharged-patients retention bug as fixed and remove it from the tracker. 

## 4. Open questions

**Can “barriers to discharge” be extracted from Epic?** The team does not know whether this information is a discrete field or free text in social-work notes. Epic analyst confirmation is needed; no owner or deadline was assigned. 

**Who owns support after go-live, including overnight incidents?** Nursing Informatics owns the workflow and BI owns the code, but BI said it cannot provide on-call support without additional staff. Grace will escalate the issue to the steering committee; the support model remains unresolved. meeting_transcript