## Summary

- **Demo went well.** The unit view now sorts patients closest to discharge-ready to the top. Sam is adding an expected discharge time column and a color legend, because testers read yellow as "urgent".
- **The readiness score is currently unreliable.** The Clarity extract lacks the pending-consult flag, so that column always shows green. Tom is fixing the extract by Nov 25.
- **Go-live slipped a week and narrowed.** It moves from Dec 7 to Monday, Dec 14, on 4 West and 5 South only, with the other two units following in January.
- **Pilot scope is set.** Data refreshes every 15 minutes and observation-status patients are left out of version one.
- **Two issues are unresolved.** Nobody knows yet whether a "barriers to discharge" column is feasible, or who supports the dashboard after go-live.

## Action items

| Owner | Task | Due |
|---|---|---|
| Tom Becker | Add the pending-consult flag to the Clarity extract | Nov 25 |
| Grace Kim | Set up charge nurse training for 4 West and 5 South and send invites | Nov 30 |
| Lena Ortiz | Get charge nurse sign-off on the six criteria (4 West, 5 South) | Dec 1 |
| Sam Okafor | Add the expected discharge time column | Dec 2 |
| Sam Okafor | Add the color legend | Dec 2 |
| Tom Becker | Build a data-quality alert to the Teams channel (load failure or row count drop over 20%) | Dec 3 |
| Priya Shah | Write the one-page user guide | Dec 4 |
| Grace Kim | Raise post-go-live ownership at the steering committee | No date set |

## Decisions

1. Data refreshes every 15 minutes during the pilot; real-time is revisited afterwards, since it needs a new interface feed and a few months of work.
2. Go-live moves from Dec 7 to Monday, Dec 14, starting on 4 West and 5 South, with the other two units added in January.
3. Observation-status patients are excluded from version one.

## Open questions

1. **Can "barriers to discharge" be pulled from Epic?** Social work asked for the column, but it may be free text in the social work note. An Epic analyst needs to confirm, and no one owns this yet.
2. **Who supports the dashboard after go-live?** Nursing Informatics owns the workflow and BI owns the code, but BI can't take on-call without more staff. Grace is taking it to the steering committee.

Two smaller notes: Sam already fixed the bug where discharged patients stayed on the list for an hour, so it comes off the tracker. The north parking garage closes Dec 1 for repairs, so allow extra time if attending go-live in person.

Want me to turn this into a doc you can share?