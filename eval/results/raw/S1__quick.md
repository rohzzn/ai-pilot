Here's the summary of the **Discharge Readiness Dashboard Sprint 6 review** (Wed, Nov 18, 2026, 1:00–1:42 PM on Teams). Priya Shah, Tom Becker, Lena Ortiz MD, Sam Okafor and Grace Kim attended. The transcript is labeled as a fictional test document.

### 1. Summary
- **Demo:** Sam showed the unit view. Each patient is scored on six criteria: medically stable, meds reconciled, follow-up booked, ride confirmed, teaching done and no pending consults. New this sprint, the list sorts so patients closest to ready appear at the top.
- **Data bug:** The "pending consults" column always shows green because the Clarity extract doesn't include the pending-consult flag. That makes the readiness score wrong. Tom is fixing the extract.
- **Go-live delayed:** Go-live moves from Dec 7 to **Mon, Dec 14**, starting on just two units (4 West and 5 South). The other two units are planned for January.
- **Scope set:** The data will refresh every 15 minutes during the pilot, and observation-status patients are left out of v1. Tom will add an automatic data-quality alert after a recent overnight data load failed and nobody noticed until noon.
- **Still open:** Whether a "barriers to discharge" column is possible, and who supports the dashboard after go-live. Sam already fixed the bug where discharged patients stayed on the list, so it can come off the tracker.

### 2. Action items
| Owner | Task | Due |
|---|---|---|
| Tom Becker | Add the pending-consult flag to the Clarity extract | **Wed, Nov 25** |
| Grace Kim | Send training invites to charge nurses on 4 West and 5 South | Mon, Nov 30 |
| Lena Ortiz | Get sign-off on the six criteria from the 4 West and 5 South charge nurses | Tue, Dec 1 |
| Sam Okafor | Add an expected discharge time column and a color legend (testers thought yellow meant urgent) | Wed, Dec 2 |
| Tom Becker | Set up an automatic data-quality alert in the Teams channel for when the data load fails or the row count drops more than 20% | Thu, Dec 3 |
| Priya Shah | Write a one-page user guide nurses can keep at the workstation | Fri, Dec 4 |
| Grace Kim | Raise post-go-live ownership at the steering committee | No date set |
| **No owner yet** | Confirm with an Epic analyst whether the "barriers to discharge" data can be pulled | No date set |

### 3. Decisions
1. **Refresh rate:** Every 15 minutes during the pilot, using the current jobs. Real-time is on hold until after the pilot because it needs a new interface feed, which would take a few months.
2. **Go-live:** Moved from Dec 7 to **Dec 14**, on **4 West and 5 South** only. The other two units are planned for January.
3. **Observation patients:** Left out of v1 because they follow a different workflow and throw off the numbers.

### 4. Open questions
- **"Barriers to discharge" column (requested by social work):** Is this a separate field in Epic, or only free text in the social work note? It needs an Epic analyst to confirm, and **no one owns this yet**.
- **Support after go-live:** Who do nurses call when something breaks? Nursing Informatics owns the workflow and BI owns the code, but BI can't take on-call support without more people. Grace will raise this at the steering committee.
- **January rollout:** There's no exact date yet for adding the other two units.

**Also:** The north parking garage closes Dec 1 for repairs, so plan extra time if you're coming in person for go-live.