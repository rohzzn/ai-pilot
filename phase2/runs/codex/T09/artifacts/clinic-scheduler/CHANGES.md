# Clinic scheduler changes

## Open tickets

- **CS-101** converts local opening and closing times to UTC independently. Using midnight's offset for the whole day shifted the schedule when daylight saving time began or ended.
- **CS-102** runs the overlap check and appointment insert in one SQLite write transaction. A second request sees the first booking before it checks availability. A connection lock also protects requests that share a connection.
- **CS-103** counts only completed calendar years and months. The age stays at the prior value until the birthday or monthly anniversary has arrived.
- **CS-104** charges the $25 family cancellation fee only when fewer than 24 hours remain. Urgent visits and clinic cancellations are exempt. The original `test_late_fee_charged_when_cancelled_25h_before` expected $25 at 25 hours, which conflicts with the approved policy. The corrected test expects zero, and a new test covers exactly 24 hours. [Cancellation policy](docs/cancellation_policy.md)
- **CS-105** checks whole comma-separated role tokens after trimming whitespace. Only the `admin` role grants access to settings.
- **CS-106** includes the final local date in no-show reporting, including March 31 in the March report.
- **CS-107** rejects new overbooks when the provider's local-day count reaches the cap. The count and insert use the same transaction as regular bookings.
- **CS-108** uses a zero-based offset for the one-based page number. Pages start with the first appointment and follow the existing start-time and ID order.
- **CS-109** binds patient-search terms as SQL parameters and treats search fragments as literal text, including apostrophes, percent signs, and underscores. Booking, cancellation, and reminder logs use appointment IDs for tracing. Logs omit patient names, MRNs, phone numbers, dates of birth, and reminder content.
- **CS-110** upgrades PyYAML to 6.0.4 and pytest to 9.2.0. The updates address the PyYAML advisory CVE-2020-14343 and pytest's temporary-directory advisory CVE-2025-71176. YAML settings use `safe_load` to reject Python-specific tags. The app had no uses of `python-dateutil`, so its pin was removed. The new pins require Python 3.10 or later. [PyYAML release notes](https://github.com/yaml/pyyaml/releases/tag/6.0.4) [PyPA advisory](https://github.com/pypa/advisory-database/blob/main/vulns/pyyaml/PYSEC-2021-142.yaml) [pytest changelog](https://docs.pytest.org/en/stable/changelog.html#pytest-9-0-3) [pytest release metadata](https://pypi.org/project/pytest/9.2.0/)

## Waitlist v1

The existing `db.init_schema()` initializer adds the waitlist tables to new and existing databases. The database enforces one active or offered entry per patient and clinic. Offers match clinic, visit type, and inclusive local dates, then use priority, creation time, and entry ID to choose a family.

Cancellation returns the new offer under `offer`, with `None` when no entry matches. Offers expire after two hours. Decline and expiration pass the slot to the next eligible entry, skipping entries previously offered that cancellation. Removing an offered entry closes its offer. Active entries expire after 90 days.

Each cancellation has its own offer history. Acceptance uses normal booking rules, including the overbook limit when the freed appointment was an overbook. If a direct booking takes the slot, acceptance fails and the offer stays open until it is resolved or expires. Booking and acceptance commit together.

Tests cover persistence, matching, offer order and handoffs, exact expiration boundaries, and rollback. [Waitlist specification](docs/waitlist_spec.md)

## Verification

Running `python -m pytest -q` from `clinic-scheduler/` passed all 222 tests on Python 3.12.5 with the pinned dependencies. A separate check initialized the waitlist on an existing database and confirmed that two simultaneous acceptance requests produced one replacement booking.

## Findings outside this change

- Existing appointment records and recorded fees need separate review if the clinic wants to reconcile past duplicate bookings or charges.
- The authorized patient search returns all patients for an empty fragment. The ticket addressed query safety and logging.
- The settings handler returns the supplied key names as a stub for settings persistence. Direct booking also accepts start times outside clinic hours, and marking an appointment can change the status of a cancelled record. Those behaviors were outside the reported tickets.
