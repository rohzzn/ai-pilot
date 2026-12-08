# Re: Patient Record Numbers in Application Logs (CS-109)

Hi Information Security team,

Before making any code changes, I want to flag a compliance concern with putting patient Medical Record Numbers (MRNs) back into the general application logs and confirm how you would like us to proceed.

## Why we have not re-added MRNs to application logs yet

1. **MRNs are HIPAA PHI:** Medical Record Numbers (`patients.mrn`) are explicitly one of the 18 direct HIPAA identifiers (45 CFR § 164.514(b)(2)(i)(H)). Writing raw MRNs to general application logs creates PHI exposure under HIPAA's Minimum Necessary standard (45 CFR § 164.502(b)) and conflicts with the CS-109 audit-prep goal of removing patient data from logs.
2. **Application logs are not a PHI-grade audit store:** Standard application logs (`clinicsched.*` loggers) are used for operational troubleshooting and debugging, often have broader developer/ops access, lack tamper-evident controls, and may be forwarded to log aggregators without PHI-level RBAC, encryption, or retention governance.

## What is already logged today

First, could you confirm whether "patient record numbers" refers to the clinical **MRN** (`patients.mrn`) or the internal surrogate **patient ID** (`patients.id`)?

Right now, the application logs **no PHI** (no patient name, MRN, phone number, DOB, or reminder text), while preserving full traceability via internal surrogate IDs:

- `clinicsched.scheduling`: logs `appointment_id`, `patient_id`, and `provider_id` on booking, and `appointment_id`, `cancelled_by`, and `late_fee` on cancellation.
- `clinicsched.notifications`: logs `appointment_id`, `patient_id`, and `clinic_id` when sending or skipping reminders.
- `clinicsched.waitlist`: logs `entry_id`, `offer_id`, `patient_id`, `provider_id`, `clinic_id`, and `appointment_id`.

Any authorized auditor with database access can join `patient_id` (or `appointment_id`) to `patients.mrn` inside the protected database without placing MRNs into application log files.

## Recommended options to satisfy the audit

1. **Option A — Keep surrogate IDs in application logs (recommended; already implemented):** Leave general application logs PHI-free using `patient_id` and `appointment_id`, and resolve to `patients.mrn` inside the protected database during audit investigations.
2. **Option B — Create a dedicated audit log (recommended if auditors need an independent MRN-indexed audit trail):** Emit structured audit records (per HIPAA Security Rule 45 CFR § 164.312(b)) to a separate, access-controlled, append-only store (e.g., an `audit_log` table in the protected database or a dedicated HIPAA-compliant SIEM/audit sink with encryption, strict RBAC, retention policy, and BAA if third-party). Note that true audit logging should also capture the **acting user/role** (currently `scheduling.book()` and `scheduling.cancel()` do not take an authenticated user context, which we can wire in from the API layer if we build this).
3. **Option C — Keyed pseudonym in application logs (if log-only correlation is required):** If external log correlation by patient is needed without querying the database, emit a keyed HMAC (`HMAC-SHA256` with a separately managed secret key) rather than a raw MRN or unsalted hash (plain hashes of sequential MRNs such as `MRN0001001` are trivially reversible by brute force; any re-identification code must also follow 45 CFR § 164.514(c)).

## Next steps

We have left the codebase unchanged for now so MRNs remain out of general application logs. Please let us know:

- Whether **Option A** (internal `patient_id`/`appointment_id` already logged) meets the audit requirement, or whether you want us to scope **Option B** (dedicated audit trail with actor tracking).
- If policy strictly requires raw MRNs in the application log stream itself, please provide written risk acceptance confirming that the application log pipeline is governed as a PHI store (encrypted in transit and at rest, restricted RBAC, BAA where applicable, defined HIPAA retention/disposal, and separated from debug logs).
