# Riverbend clinic scheduler (made-up)

A small scheduling service used by outpatient clinics. Everything here is invented for an AI evaluation.

- `clinicsched/` the application: models, SQLite storage, availability, booking, policies, reminders, reports and API handlers.
- `clinicsched/rules/` per-clinic scheduling rules (generated from the clinic configuration tool).
- `clinicsched/forms/` intake form definitions.
- `docs/` policies, specs and open tickets.
- `tests/` the test suite. Run it with `python -m pytest -q` from this folder.

All times are stored in UTC. Clinics work in local time (`America/New_York`).
