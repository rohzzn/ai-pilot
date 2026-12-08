# DRAFT: NOT SENT

> **Internal note (delete before sending).**
> - Draft for review by the Chief Privacy Officer, CISO and Risk Management before release.
> - Attach `proposed_changes.xlsx` only **after deleting the "priority" column**, which shows our internal priorities.
> - Fill in the [bracketed] items.
> - Before sending, confirm with Procurement that no Riverbend department signed anything with Lumina on or around January 15, 2026.

---

**To:** [Name], Counsel, Lumina Health Cloud, Inc.
**Cc:** [Riverbend Procurement lead]; [Riverbend Chief Privacy Officer]
**Subject:** Riverbend Children's Hospital / Lumina: patient-engagement platform. Comments on draft agreements and proposed Amendments 1–3

Dear [Name],

Thank you for sending the draft agreements for the patient-engagement platform. These are the Master Services Agreement with its Exhibit B (pricing), the Business Associate Agreement, Statement of Work No. 1, the Data Use and Processing Agreement, Exhibit C, and the proposed Amendments No. 1–3.

Our clinical and digital teams are keen to move ahead. Having completed our review, however, we cannot sign the documents in their current form. Our proposed changes are set out line by line in the attached table. The points below are the ones we need to resolve first.

**1. Proposed amendments.** We will not sign Amendments No. 1, 2 or 3.

- Each recites that it amends a "Master Services Agreement between the parties dated January 15, 2026". No agreement with that date has been executed: the MSA we received is an unsigned draft. Each amendment also carries a retroactive effective date.
- In substance, each removes a protection the base documents provide:
  - No. 1 reduces cyber insurance from $10 million to $2 million.
  - No. 2 would let Lumina retain our data for seven years after termination for its own analytics.
  - No. 3 would override the BAA and replace the five-business-day breach notice with notice 60 days after Lumina completes its investigation.
- Anything we agree should be incorporated into the base documents, effective on signature.

**2. HIPAA and the BAA.**

- **Required terms.** The BAA must contain the provisions 45 C.F.R. 164.504(e) and 164.314(a) require. These include:
  - permitted and prohibited uses;
  - safeguards and Security Rule compliance;
  - subcontractor flow-down;
  - access, amendment and accounting, including handling of personal representatives of minors;
  - access for HHS;
  - our right to terminate for a material violation.

  We will send our standard BAA or a rider adding these terms.
- **Definition of "Security Incident".** The HIPAA definition must apply across all the documents. Please delete MSA §1.2, which substitutes the narrower Exhibit C definition, and conform Exhibit C §C.1.
- **Breach notice (BAA §5.2).** The five-business-day outside date stays. We would add:
  - an initial notice within [48 hours];
  - cooperation;
  - reimbursement of breach-response costs;
  - Riverbend's control of notifications to families and regulators.
- **Subcontractors (BAA §7.1).** Each subcontractor must sign HIPAA-compliant terms. We need a current list, and 30 days' notice of any change with a right to object.
- **Data location.** All data, backups and access, including support, must stay in the U.S. Exhibit C §C.9 currently conflicts with BAA §7.2.

**3. Use of patient data.** We cannot agree to Data Agreement §4.2. Our patients are children, and their families must be able to rely on their information being used only to provide our services.

- We need a clear prohibition on:
  - de-identification and aggregation;
  - training AI or other models;
  - sale or licensing of our data.

  Any exception requires our approval in a separate written agreement.
- "Customer Data" must cover everything the Platform collects or generates, including data entered by families, data from devices and identifiable usage data.
- The "Derived Data" carve-out should be deleted.

**4. Security (Exhibit C).**

- **Encryption (§C.12).** Encryption must be mandatory, and MFA required:
  - TLS 1.2 or higher in transit;
  - AES-256 at rest, including backups.
- **Assurance (§C.15).** We need:
  - an annual SOC 2 Type II report or HITRUST certification;
  - a penetration-test summary;
  - a reasonable annual audit right, plus audits after any incident.
- **Controls (Annex C-1).** The annex should set measurable controls rather than repeating the same placeholder sentence 160 times.

**5. Risk allocation.**

- **Our indemnity (MSA §11.2).** Riverbend cannot indemnify Lumina for Lumina's own negligence or for security incidents.
- **Lumina's indemnity (MSA §11.1).** We need an indemnity from Lumina covering:
  - data incidents;
  - breaches of the BAA and Data Agreement;
  - violations of law;
  - negligence;
  - bodily injury.
- **The cap (MSA §12.3).** Six months of fees is not workable. Because fees are billed annually in advance, the cap as drafted could be argued to be zero for incidents in the second half of a contract year. We propose:
  - a general cap of 24 months' fees;
  - a separate data-protection cap of at least $[10] million;
  - customary uncapped items;
  - breach-response costs treated as direct damages.
- **Insurance.** Cyber insurance stays at $10 million, stated directly in BAA §9.1.

**6. Term, fees and exit.**

- **Renewal.** MSA §3.1 (renewal only by mutual agreement) conflicts with the auto-renewal in Exhibit B §B.7. We propose no auto-renewal, with renewal options for Riverbend.
- **Price increases (MSA §5.3).** The escalator is a minimum 9% a year. We need fixed pricing for the initial term, and after that increases capped at the lesser of 3% or CPI-U.
- **Termination for convenience (MSA §14.2).** The right should run to Riverbend, not to Lumina.
- **Refunds (SOW §9.3).** Prepaid fees must be refunded on termination, except where Riverbend is in uncured breach.
- **Exit.** We need transition assistance and a complete data export before any deletion.

**7. Statement of Work.**

- **Acceptance (§6.1).** Acceptance should follow a 30-day test period and written sign-off, not be deemed after five business days.
- **Requirements (Appendix 2).** We need a real functional specification and the test scripts.
- **SLA (§SLA.3).** We need:
  - 99.9% availability;
  - emergency maintenance counted as downtime;
  - meaningful credits that are not the sole remedy;
  - a termination right for chronic failure.
- **Pediatric functionality.** We need proxy and adolescent access, WCAG 2.1 AA accessibility, and clarity on the regulatory status and alerting commitments for remote monitoring.

**8. Governing law.** [State] law and courts, and no jury waiver.

The attached table also covers:

- assignment and change of control;
- an express right for us, our staff and families to use the Platform;
- warranties;
- the Schedule 1 data inventory;
- several definitions.

To move things forward:

- **Editable drafts.** Could you send Word versions of the MSA, BAA and Exhibit C? Ideally these would be consolidated, without the repeated boilerplate, which would make the drafts much easier to work on for both sides.
- **Supporting documents.** Please also send:
  - your current SOC 2 Type II or HITRUST report;
  - your penetration-test summary;
  - your subcontractor list with locations;
  - a data-flow diagram;
  - certificates of insurance;
  - the FDA regulatory status of the remote-monitoring module.
- **Call.** We suggest a call the week of [date], taking items 1–3 first.

This email is a negotiation communication. It is not an offer or an acceptance, and no agreement will bind either party until definitive documents are signed by both. We reserve the right to make further comments, including after our information-security and privacy teams complete their review.

Best regards,

[Name]
[Title], Legal Department
Riverbend Children's Hospital
[Phone] | [Email]
