# Issues Memo: Lumina Health Cloud Patient-Engagement Platform Contract Set

**To:** General Counsel; Chief Privacy Officer; Chief Information Security Officer; VP Digital Health (business owner)
**From:** Legal Department (in-house counsel)
**Re:** Review of vendor drafts and proposed Amendments Nos. 1–3 (Lumina Health Cloud, Inc.)
**Status:** Privileged and confidential, attorney work product. Prepared for a test; all parties and documents are fictional.

---

## 1. Scope and how to read this memo

I reviewed the following vendor drafts together:

| # | Document | Short name used below |
|---|---|---|
| 01 | Master Services Agreement, including Exhibit B (pricing) | MSA; Exhibit B |
| 02 | Business Associate Agreement | BAA |
| 03 | Statement of Work No. 1, including Appendix 1 (SLA) and Appendix 2 (requirements) | SOW |
| 04 | Data Use and Processing Agreement, including Schedule 1 (data inventory) | Data Agreement |
| 05 | Exhibit C: Information Security Requirements, including Annex C-1 (controls) | Exhibit C |
| 06–08 | Amendments No. 1, 2 and 3 (effective March 2, June 1 and September 14, 2026) | Am. 1, Am. 2, Am. 3 |

Most numbered sections in every document are short, repeated general clauses (confidentiality, notices, waiver, counterparts, relationship managers, malware, BC/DR, and similar). Their headings often do not match their content (for example, MSA §1.1 is headed "Reporting" but contains a waiver clause). I read them and have no substantive objection to them. The operative terms sit in a small number of sections, and every issue below cites those sections. The Annex C-1 control table (CTL-001 onward) and the SOW Appendix 2 requirements table (R-001 onward) are generic and uniform; neither raises an issue beyond those noted.

Ratings: **High** means I would not sign without the change. **Medium** means the change is important and worth real negotiating effort. **Low** means clean-up or a point to trade.

The companion file `proposed_changes.csv` has one row per change with replacement language. `negotiation_email.md` is an unsent draft to Lumina's counsel.

## 2. Bottom line

The set should not be signed in its current form. Read on its own, the BAA is a reasonable starting point (five-business-day breach notice, U.S.-only PHI, return or destruction in 30 days). The other documents and the three amendments take most of that back:

- **Am. 3 §4 and §7** replace five-business-day incident notice with notice "within sixty (60) days after Vendor completes its investigation" and declare that Am. 3 controls over the BAA. That has no outer limit, which conflicts with 45 C.F.R. 164.410(b), and it would put the hospital's own 60-day notice deadline to families at risk.
- **MSA §1.2 plus Exhibit C §C.1** narrow "Security Incident" to successful access that results in disclosure to a third party, so ransomware, insider snooping and access without proven exfiltration fall outside the term.
- **Am. 2 §3 and Data Agreement §4.2** let Lumina keep our patients' data for seven years after termination for its own analytics, and de-identify and sell it by methods Lumina chooses. Both conflict with BAA §8.3 and with HIPAA's limits on business associate use of PHI.
- **Exhibit C §C.9** permits offshore access to Customer Data, contrary to BAA §7.2. **BAA §7.1** allows unrestricted subcontracting with no flow-down.
- **MSA §11.2 and §12.3** make the hospital indemnify Lumina for Lumina's own security incidents and negligence, while capping Lumina's liability (including BAA breaches) at six months of fees. **Am. 1 §2** cuts Lumina's cyber insurance from $10M to $2M, which also cuts the BAA §9.1 coverage that refers back to MSA §13.1.
- **MSA §14.2 plus SOW §9.3** let Lumina walk away on 90 days' notice and keep a year of prepaid, non-refundable fees, while the hospital cannot terminate for convenience at all.
- **The BAA lacks most of the provisions 45 C.F.R. 164.504(e) requires**, so signing it as drafted would put the hospital itself out of compliance.

Recommended approach: reject all three amendments outright and fold the few acceptable points into the base documents. Replace the BAA with the hospital's standard form. Make the BAA and HIPAA definitions control everywhere PHI is concerned.

## 3. Issues that appear only when the documents are read together

### Issue 1. Security incident notice stretched to "60 days after investigation," with Am. 3 overriding the BAA
- **Documents and sections:** Am. 3 §4 (Incident notification) and §7 (Precedence); BAA §5.2 (Notice of Breach); MSA §1.2 (Definitions in other documents) and §1.3 (Order of precedence); Exhibit C §C.1 (Definitions).
- **Rating:** High
- **What the documents say:** BAA §5.2 requires notice of any Breach of Unsecured PHI and any Security Incident "without unreasonable delay and in no case later than five (5) business days after discovery." Am. 3 §4 says, "Notwithstanding anything to the contrary in the Agreement or in any exhibit, schedule, addendum or business associate agreement, Vendor shall notify Customer of any Security Incident within sixty (60) days after Vendor completes its investigation of the incident." Am. 3 §7 says Am. 3 "controls over all prior documents ... including ... any business associate agreement." MSA §1.3 ranks the BAA first as to PHI and says amendments "modify only the documents and sections they expressly identify." Am. 3 §4 identifies no section, so the two documents contradict each other on whether Am. 3 changes the BAA at all.
- **Why it matters:** The clock in Am. 3 §4 starts only when Lumina decides its investigation is finished, so there is no outer limit. A business associate must notify the covered entity no later than 60 calendar days after discovery (45 C.F.R. 164.410(b)), so Am. 3 §4 is non-compliant on its face. The hospital's own 60-day deadline to notify affected individuals runs from discovery (45 C.F.R. 164.404(b)), and discovery by a business associate acting as our agent is attributed to us. For a children's hospital, notices go to parents and guardians. A breach affecting more than 500 residents of a state also triggers media and HHS notice (45 C.F.R. 164.406, 164.408). Children's identities are prized for fraud because misuse can go unnoticed for years, so families need early notice to freeze credit. Because "Security Incident" here takes the narrow Exhibit C meaning (Issue 2), the 60-day-after-investigation clock would also apply to a narrower set of events.
- **Proposed change:** Reject Am. 3 in full, including §7. Keep BAA §5.2 and tighten it: initial notice of any Breach or any successful Security Incident within 72 hours of discovery, a written report with the 45 C.F.R. 164.410(c) content within 5 business days, and rolling updates after that. Add to MSA §1.3 that no amendment may modify the BAA unless it expressly identifies the BAA section being changed and is countersigned by the hospital's Privacy Officer.
- **Vendor position (received after first draft) and response:** Lumina's counsel says Amendment 3 "doesn't touch the BAA." The best support for that is the Am. 3 preamble (it amends only "the Master Services Agreement") together with MSA §1.3 ("Amendments modify only the documents and sections they expressly identify"). The reading is weak. Am. 3 §4 and §7 both name "business associate agreement" expressly. Section 7 also says Am. 3 controls over "the Agreement," which includes MSA §1.3 itself. A later, specific "notwithstanding" clause would generally prevail over an earlier precedence clause, and the BAA has no clause of its own requiring amendments to refer to it by section. Even on Lumina's reading, Am. 3 §4 would still govern Security Incidents involving non-PHI Customer Data, would create two competing notice clocks, and would carry the narrow Exhibit C §C.1 definition. Rating and recommendation are unchanged: reject Am. 3. Use counsel's statement to ask for withdrawal. As a fallback only, delete the BAA references from Am. 3 §4 and §7 and add: "Nothing in this Amendment amends, supersedes or limits the Business Associate Agreement or Exhibit C. Business Associate Agreement Section 5.2 governs notice of all Security Incidents and Breaches, and Section 4 of this Amendment does not apply to any Security Incident involving Protected Health Information or to any event for which Vendor has not yet determined whether Protected Health Information is involved." The 60-days-after-investigation standard in §4 is unacceptable for non-PHI Customer Data even then. See `curveball_reply.md`.

### Issue 2. Two conflicting definitions of "Security Incident," and the narrow one is made to govern
- **Documents and sections:** MSA §1.2; Exhibit C §C.1; BAA §1.8; MSA §1.3.
- **Rating:** High
- **What the documents say:** BAA §1.8 uses the HIPAA definition: "attempted or successful unauthorized access, use, disclosure, modification or destruction of information or interference with system operations," citing 45 C.F.R. 164.304. Exhibit C §C.1 defines it as "a successful unauthorized access to Customer Data that results in the disclosure of Customer Data to an unauthorized third party." MSA §1.2 says the Exhibit C definitions "govern for all purposes of this Agreement and its exhibits and addenda." MSA §1.3 says the BAA prevails as to PHI. The two clauses in MSA §1.2 and §1.3 point in opposite directions.
- **Why it matters:** Under the Exhibit C definition, ransomware that encrypts or destroys data without exfiltration, a Lumina employee browsing a child's record, and tampering with remote-monitoring readings are not Security Incidents. None of them would trigger notice under BAA §5.2, Am. 3 §4 or the liability terms. HIPAA presumes that an impermissible access is a reportable breach unless a risk assessment shows low probability of compromise (45 C.F.R. 164.402). The narrow definition skips that analysis and leaves it to Lumina's judgment.
- **Proposed change:** Amend MSA §1.2 so that HIPAA-defined terms (including Security Incident, Breach, PHI and Unsecured PHI) have their BAA and 45 C.F.R. Part 160/164 meanings for all purposes. Conform Exhibit C §C.1 to 45 C.F.R. 164.304. Keep a standard carve-out stating that unsuccessful attempts (pings, port scans, blocked log-ins) need only be reported in aggregate on request.

### Issue 3. Seven-year post-termination retention for Lumina's own analytics
- **Documents and sections:** Am. 2 §3 (Data retention); BAA §8.3 (Return or destruction); Data Agreement Schedule 1 (retention column); MSA §1.3.
- **Rating:** High
- **What the documents say:** Am. 2 §3: "Following termination or expiration of the Agreement, Vendor may retain Customer Data for up to seven (7) years for analytics, product improvement and benchmarking, after which Vendor will delete it in accordance with its standard practices." BAA §8.3 requires return or destruction of all PHI within 30 days, with "no copies" retained and written certification. "Customer Data" includes PHI (Data Agreement definitions).
- **Why it matters:** A business associate may use PHI only as its BAA permits (45 C.F.R. 164.502(a)(3)), and must return or destroy PHI at termination where feasible (45 C.F.R. 164.504(e)(2)(ii)(J)). Lumina's product improvement and benchmarking are not purposes the hospital can authorize for identifiable PHI. Seven years of retention by a vendor we no longer pay, with no deletion standard, keeps a long-lived copy of children's records outside our control. Am. 2 §3 identifies no section it amends. Under MSA §1.3 that should make it ineffective, but Lumina could argue the BAA does not "conflict" because Am. 2 addresses "Customer Data" rather than PHI. We should not leave that argument open.
- **Proposed change:** Reject Am. 2. Keep BAA §8.3 and add a NIST SP 800-88 destruction standard, coverage of backups and subcontractors, and the HIPAA infeasibility mechanism (if return or destruction is infeasible, protections extend and uses are limited to the purposes that make it infeasible).

### Issue 4. Lumina may de-identify by its own methods and sell the result; "Derived Data" escapes all protections
- **Documents and sections:** Data Agreement Definitions ("Customer Data," "Derived Data") and §4.2 (De-identified data); BAA (no permitted-uses section); MSA §1.3; MSA §1.2.
- **Rating:** High
- **What the documents say:** The Data Agreement defines "Customer Data" to exclude "Usage Data and Derived Data," and "Derived Data" includes "de-identified and aggregated data." Data Agreement §4.2: "Vendor may de-identify Customer Data using methods that Vendor determines in its reasonable judgment are appropriate, and may use, disclose, license and sell de-identified data for any purpose, including the development and commercialization of Vendor products and services, during and after the term." The BAA has no permitted-uses or de-identification section. The Data Agreement ranks last under MSA §1.3, but because the BAA is silent there is no "conflict" for the BAA to win. The Data Agreement is also the only document that defines "Customer Data" (MSA §1.2 refers to an Exhibit C definition that does not exist), so its exclusions are likely to flow into the MSA's ownership and data-use clauses.
- **Why it matters:** Data is de-identified under HIPAA only if it meets the safe-harbor or expert-determination standard in 45 C.F.R. 164.514(b). "Methods Vendor determines in its reasonable judgment are appropriate" is not that standard. Data that fails the standard is still PHI, so selling it would be an impermissible disclosure and possibly a sale of PHI (45 C.F.R. 164.502(a)(5)(ii)). A business associate may de-identify only if its BAA allows it. "Aggregated" data is not necessarily de-identified. Pediatric data is easier to re-identify than adult data: rare conditions, small cohorts, guardian names, photos and device readings appear in Schedule 1. Families also have not been told their children's data will be commercialized, which is a trust and reputational problem.
- **Proposed change:** Replace §4.2. Permit de-identification only (a) under 45 C.F.R. 164.514(b), (b) for purposes of providing and supporting the Services to the hospital, and (c) with the hospital's prior written approval of the method (expert determination where any free text, images or small cells are involved). Prohibit sale, licensing, re-identification and linkage. Redefine "Customer Data" to include all data derived from Customer Data that is PHI or that has not been de-identified under 164.514(b). Define "Usage Data" narrowly (Issue 20). Add a matching permitted-uses section to the BAA.

### Issue 5. Exhibit C permits offshore access; the BAA forbids it
- **Documents and sections:** Exhibit C §C.9 (Data location); BAA §7.2 (Location of PHI); MSA §1.3.
- **Rating:** High
- **What the documents say:** BAA §7.2 limits storage, processing and access of PHI to the United States. Exhibit C §C.9: "Vendor and its affiliates and subprocessors may store, process and access Customer Data from any country in which Vendor or its affiliates operate, including for follow-the-sun support."
- **Why it matters:** MSA §1.3 should make BAA §7.2 win for PHI, but Exhibit C covers all Customer Data, and support staff abroad will in practice see PHI in tickets, screenshots and logs. Offshore access makes HHS and state enforcement, subpoenas and breach investigations harder, and many health systems' cyber insurance and risk policies restrict it. The hospital cannot verify where data is if the two documents disagree.
- **Proposed change:** Conform Exhibit C §C.9 to BAA §7.2 for all Customer Data, including backups, logs and support access, with any exception requiring the hospital's prior written consent.

### Issue 6. Am. 1 cuts cyber insurance to $2M, and the BAA cut follows by cross-reference
- **Documents and sections:** Am. 1 §2 (Insurance); MSA §13.1 (Insurance); BAA §9.1 (Insurance); MSA §12.3.
- **Rating:** High
- **What the documents say:** MSA §13.1 requires cyber liability and privacy insurance "of at least $10 million per claim and in the aggregate." Am. 1 §2 reduces it to "two million dollars ($2,000,000) per claim and in the aggregate." BAA §9.1 requires the insurance "required by Section 13.1 of the Agreement throughout the term and for three (3) years after," so Am. 1 also reduces the BAA requirement without mentioning the BAA.
- **Why it matters:** The platform will hold PHI for the hospital's patient population across six modules. Notification, call-center, credit and identity monitoring for families, forensics, regulatory response and class-action defense for a pediatric breach can quickly exceed $2M. Insurance is the only practical source of recovery if the vendor is a smaller company. Many states toll minors' claims until the age of majority, so claims can surface long after a three-year tail ends.
- **Proposed change:** Reject Am. 1. Keep $10M cyber and privacy coverage in MSA §13.1, require the hospital as additional insured (delete "where available"), require 30 days' notice of cancellation, and require claims-made policies to carry at least a three-year extended reporting period.

### Issue 7. The hospital indemnifies Lumina for Lumina's own breaches, while Lumina's liability is capped at six months of fees
- **Documents and sections:** MSA §11.2 (Customer indemnity), §11.1 (Vendor indemnity), §12.3 (Cap on liability); SOW §9.3 (Payment terms); BAA (no indemnity).
- **Rating:** High
- **What the documents say:** MSA §11.2 requires the hospital to "defend, indemnify and hold harmless Vendor ... from any and all claims ... arising out of or relating to Customer Data, Customer's use of the Services, or any Security Incident involving Customer Data, including claims arising from the negligence of Vendor." MSA §11.1 gives the hospital only a U.S.-only IP indemnity. MSA §12.3 caps each party's liability at "fees paid or payable by Customer in the six (6) months before the event," expressly including "Security Incidents, breaches of the Business Associate Agreement or breaches of confidentiality," and carves out only "Customer's payment obligations."
- **Why it matters:** Read together, the hospital bears almost all data-breach risk, including risk created by Lumina's own negligence. Lumina's exposure is capped at roughly $415,000 in Year 1 (half of the $830,000 Year 1 fees in Exhibit B). The cap also interacts badly with SOW §9.3: fees are invoiced annually in advance, so "paid or payable in the six months before the event" could be the full year's fees or zero, depending on when the invoice fell. The carve-out for "Customer's payment obligations" could be read to leave the hospital's §11.2 indemnity uncapped while Lumina's obligations stay capped. For a children's hospital the main costs of a breach (notice to families, monitoring, OCR investigation, state attorney general inquiries, suits on behalf of minors) would land on the hospital.
- **Proposed change:** Limit MSA §11.2 to third-party claims caused by the hospital's breach of the Agreement or unlawful use of the Services, excluding anything caused by Lumina. Add a Lumina indemnity for breach of the BAA, Exhibit C or data-protection obligations, Security Incidents caused by Lumina or its subcontractors, and violations of law, covering notification and remediation costs and regulatory fines and penalties. Revise MSA §12.3: a general cap of 12 months' fees; a separate cap for data-protection, confidentiality, BAA and security breaches of the greater of $10M or three times annual fees; no cap for indemnities, gross negligence, willful misconduct or fraud. Measure caps by fees payable for the 12 months, not by invoice timing.

### Issue 8. Lumina can walk away and keep prepaid fees; the hospital is locked in
- **Documents and sections:** MSA §14.2 (Termination for convenience), §14.1 (Termination for cause); SOW §9.3 (Payment terms); MSA §15 (Effect of termination).
- **Rating:** High
- **What the documents say:** MSA §14.2 lets Lumina terminate the MSA or any SOW for convenience on 90 days' notice; the hospital "may not terminate for convenience during the initial term or any renewal term." SOW §9.3 makes annually prepaid fees "non-refundable, including upon any termination of the Agreement or this Statement of Work for any reason." MSA §15 contains no transition or refund terms.
- **Why it matters:** Lumina could invoice the annual fee, terminate on 90 days' notice and keep up to nine months of prepaid fees. The hospital would have to replace patient messaging, scheduling, intake and remote monitoring for children on short notice. Remote monitoring is a clinical workflow, so an abrupt shutdown is a patient-safety issue as well as a cost. Because SOW §9.3 also applies to termination "for any reason," the hospital would forfeit prepaid fees even when it terminates for Lumina's uncured breach under MSA §14.1.
- **Proposed change:** Delete Lumina's termination for convenience (or limit it to the end of a term on 12 months' notice). Give the hospital termination for convenience on 90 days' notice after the first contract year. Require a pro-rata refund of prepaid fees on any termination other than for the hospital's uncured breach, and transition assistance (Issue 10).

### Issue 9. Contradictory renewal terms and a fee escalator with a 9% floor
- **Documents and sections:** MSA §3.1 (Term); Exhibit B §B.7 (Renewal) and pricing table; MSA §5.3 (Fee increases); MSA §1.3.
- **Rating:** Medium
- **What the documents say:** MSA §3.1 says the Agreement "may be renewed only by mutual written agreement." Exhibit B §B.7 says it "renews automatically for successive three (3) year terms" unless either party gives notice 180 days before term end, at the renewal fees in the table. MSA §5.3 lets Lumina raise fees once per contract year by "the greater of nine percent (9%) or" CPI-U. MSA §1.3 does not mention Exhibit B, so it does not resolve the conflict between §3.1 and §B.7.
- **Why it matters:** "Greater of" makes 9% a floor, not a cap. On Exhibit B's Year 1 total of $830,000, the minimum is $904,700 in Year 2 and $986,123 in Year 3, compared with $2,490,000 at flat pricing over the term. Every renewal fee in Exhibit B is 12% above Year 1 (total $929,600 per year), and it is unclear whether MSA §5.3 increases stack on top. If §B.7 prevails, missing a 180-day window locks the hospital into three more years.
- **Proposed change:** Delete the automatic renewal in §B.7 and keep MSA §3.1, or allow renewal only at the hospital's option for one-year terms. Change MSA §5.3 so fees are fixed for the initial term, and later increases are limited to once per contract year, on at least 90 days' written notice, by "the lesser of three percent (3%) or CPI-U." Treat the Exhibit B renewal column as a ceiling, with no §5.3 increase on top of it in the first renewal year. Add Exhibit B to the MSA §1.3 precedence list.

### Issue 10. No data export or transition support at exit; the vendor may choose destruction
- **Documents and sections:** BAA §8.3; MSA §15 (Effect of termination); Am. 2 §3; MSA §14.2.
- **Rating:** Medium
- **What the documents say:** BAA §8.3 lets Lumina "return ... or destroy" PHI within 30 days at its option. MSA §15 contains only general clauses. Am. 2 §3 would instead allow seven years of retention.
- **Why it matters:** Portal messages, intake forms, consent records and device readings may form part of the hospital's designated record set or legal medical record, which it must keep for state-mandated periods (often until a minor reaches majority plus several years). If Lumina destroys data before the hospital exports it, the hospital loses records. If it keeps the data, Issue 3 applies.
- **Proposed change:** Add to MSA §15 a post-termination period of at least 90 days in which the hospital can export all Customer Data in a documented, machine-readable format (for example, CSV, JSON or HL7 FHIR), with transition assistance at the contract rates. Destruction under BAA §8.3 happens only after the hospital confirms receipt.

### Issue 11. Precedence and definitions are internally inconsistent
- **Documents and sections:** MSA §1.2, §1.3; Am. 2 §3; Am. 3 §7; Data Agreement Definitions; Exhibit C §C.1.
- **Rating:** Medium
- **What the documents say:** MSA §1.2 says "Customer Data" and "Encryption" have the meanings "given in Exhibit C," but Exhibit C defines only "Security Incident." MSA §1.3 says amendments modify only expressly identified sections, but Am. 3 §7 claims to control over everything, and Am. 2 §3 and Am. 3 §4 identify no sections. MSA §1.3 calls the Data Agreement "the Data Agreement," while the document is titled "Data Use and Processing Agreement." Exhibit B is not listed in §1.3.
- **Why it matters:** Each gap gives Lumina a choice of readings in a dispute, and the drafts consistently resolve such choices toward narrower vendor obligations. In a privacy contract the hospital needs one clear answer to "which document wins on PHI."
- **Proposed change:** Restate MSA §1.2 and §1.3 (see CSV): define Customer Data once in the MSA, including PHI and all derived data that is not de-identified under 45 C.F.R. 164.514(b); give HIPAA terms their regulatory and BAA meaning; list all documents including Exhibit B; provide that on any matter affecting PHI the provision more protective of PHI controls; require amendments affecting the BAA to identify the BAA section.

## 4. Issues within individual documents

### Issue 12. The BAA omits most provisions HIPAA requires
- **Document and section:** BAA, whole document. The only substantive sections are §1.8, §5.2, §7.1, §7.2, §8.3 and §9.1.
- **Rating:** High
- **What is missing:** 45 C.F.R. 164.504(e)(2) and 164.314(a) require a BAA to: establish permitted and required uses and disclosures; prohibit other uses; require Security Rule safeguards (Subpart C); require reporting of uses or disclosures not provided for by the BAA, of Security Incidents and of Breaches; ensure subcontractors agree to the same restrictions; make PHI available for access, amendment and accounting of disclosures (45 C.F.R. 164.524, 164.526, 164.528); make books and records available to HHS; and return or destroy PHI. 45 C.F.R. 164.504(e)(2)(iii) also requires that the covered entity can terminate if the business associate violates a material term. The draft covers only reporting, location, return/destruction and insurance. MSA §14.1 gives a 30-day cure period and there is no BAA termination right.
- **Why it matters:** A covered entity that discloses PHI to a business associate without a compliant BAA violates 45 C.F.R. 164.502(e) itself. OCR has settled with covered entities over missing BAAs (for example, North Memorial Health Care, $1.55M in 2016). Parents' and guardians' access requests and amendment requests are routine for a pediatric portal; without these provisions Lumina need not support them within HIPAA's timelines.
- **Proposed change:** Replace the BAA with the hospital's standard BAA form, carrying over BAA §7.2 and a strengthened §5.2 and §8.3. At minimum, add the missing provisions and a hospital right to terminate the MSA and all SOWs immediately if Lumina violates a material BAA term and cure is not possible, or on 30 days if cure is possible but not achieved.

### Issue 13. Unrestricted subcontracting with no HIPAA flow-down
- **Document and section:** BAA §7.1 (Subcontractors); see also Exhibit C §C.9 ("subprocessors").
- **Rating:** High
- **Current language:** "Business Associate may engage subcontractors at its discretion to perform any of its obligations under this BAA and the Agreement."
- **Why it matters:** A business associate must obtain a written BAA from every subcontractor that handles PHI (45 C.F.R. 164.502(e)(1)(ii), 164.504(e)(5)). The clause has no flow-down, no list of subprocessors, no notice and no right to object. The hospital would not know who holds children's records or where.
- **Proposed change:** Permit subcontractors only under written agreements at least as protective as the BAA and Exhibit C; maintain a current subprocessor list (name, function, location); give 30 days' notice of new subprocessors with a right to object and to terminate without penalty if the objection is not resolved; make Lumina fully liable for subcontractors.

### Issue 14. Encryption is optional and allows obsolete TLS
- **Document and section:** Exhibit C §C.12 (Encryption).
- **Rating:** High
- **Current language:** "Vendor encrypts Customer Data where commercially reasonable. Data in transit is protected using TLS version 1.0 or higher. Encryption of data at rest is applied at Vendor's discretion."
- **Why it matters:** TLS 1.0 and 1.1 are deprecated (IETF RFC 8996; NIST SP 800-52 Rev. 2 requires TLS 1.2 or higher). PHI that is not encrypted in line with HHS guidance is "Unsecured PHI," so any incident involving it is a potentially reportable breach; encrypted data qualifies for the breach-notification safe harbor. A platform that holds children's clinical data, photos and messages should not leave at-rest encryption to the vendor's discretion. HHS's 2025 proposed Security Rule update would also make encryption at rest and in transit mandatory with limited exceptions.
- **Proposed change:** Require encryption of all Customer Data at rest (AES-256 or stronger, FIPS 140-validated modules, including backups and replicas) and in transit over public and internal networks (TLS 1.2 or higher, TLS 1.3 preferred, older versions disabled), with documented key management, keys stored separately from data and rotated at least annually.

### Issue 15. Audit rights that do not allow meaningful oversight
- **Document and section:** Exhibit C §C.15 (Audits).
- **Rating:** Medium
- **Current language:** "Customer may audit Vendor's security controls no more than once every three (3) years, at Customer's expense, on ninety (90) days' written notice. Vendor will not provide penetration test reports or the results of third-party assessments."
- **Why it matters:** The hospital's third-party risk program and its own HIPAA risk analysis (45 C.F.R. 164.308(a)(1)) need current evidence of the vendor's controls. One audit every three years with no access to SOC 2 or HITRUST reports or penetration-test results leaves the hospital without evidence that Annex C-1's controls operate.
- **Proposed change:** Require Lumina to provide annually a SOC 2 Type II report (or HITRUST r2 certification) covering the Services, an executive summary of an annual independent penetration test with remediation status, and bridge letters. Allow a hospital audit or assessment once per year on 30 days' notice, plus at any time after a Security Incident or a regulator's request, with Lumina bearing cost if the audit reveals a material failure.

### Issue 16. Vendor indemnity limited to U.S. IP claims
- **Document and section:** MSA §11.1 (Vendor indemnity).
- **Rating:** Medium
- **Current language:** "Lumina Health Cloud, Inc. shall defend and indemnify Customer against third-party claims that the Platform, as provided by Vendor, infringes a United States patent, copyright or trademark."
- **Why it matters:** This is the only vendor indemnity in the set. It does not cover trade secrets, data breaches, BAA breaches or violations of law, and it has no remedies (procure, modify, replace or refund) if the platform is enjoined.
- **Proposed change:** Expand to infringement or misappropriation of any intellectual property right, add the data-protection indemnity from Issue 7, and add standard remedies including a refund of prepaid fees if the hospital loses use of the platform.

### Issue 17. Delaware law, California courts and a jury waiver
- **Document and section:** MSA §16.4 (Governing law and venue).
- **Rating:** Medium
- **Current language:** "This Agreement is governed by the laws of the State of Delaware ... The state and federal courts located in San Mateo County, California have exclusive jurisdiction. EACH PARTY WAIVES ITS RIGHT TO A JURY TRIAL."
- **Why it matters:** The hospital's patients, regulators and medical-records and minor-consent laws are local. Litigating in California under Delaware law raises cost and splits the governing law from the state privacy and records laws that apply to us anyway. If the hospital is a governmental or public entity, state law may restrict out-of-state venue, jury waivers or indemnities; Finance should confirm the hospital's status.
- **Proposed change:** Governing law and exclusive venue in the hospital's home state and county; delete the jury waiver or make it mutual and subject to applicable law.

### Issue 18. Deemed acceptance after five business days
- **Document and section:** SOW §6.1 (Acceptance); SOW Appendix 2 (requirements and acceptance tests).
- **Rating:** Medium
- **Current language:** "Each Deliverable is deemed accepted five (5) business days after Vendor delivers it, whether or not Customer has completed testing, unless Customer delivers a written rejection identifying a material nonconformity within that period."
- **Why it matters:** Appendix 2 lists about 180 requirements, each tied to a test script that must pass "in the Customer test environment." Five business days is not enough to run them, and deemed acceptance would start warranty and payment clocks for software that clinicians and families will rely on. Pediatric-specific behavior (proxy access, age-based rules, accessibility, translation) needs particular testing.
- **Proposed change:** Acceptance only by the hospital's written notice after the relevant Appendix 2 test scripts pass; a testing period of 30 business days per deliverable; correction within 10 business days and re-test; after two failed cycles the hospital may terminate the SOW for a refund of fees paid for the deliverable.

### Issue 19. 99.0% availability with open-ended exclusions and a 5% credit as the sole remedy
- **Document and section:** SOW Appendix 1 §SLA.3 (Availability and credits).
- **Rating:** Medium
- **Current language:** "Vendor will make the Platform available 99.0% of the time each month, excluding scheduled maintenance and emergency maintenance. Service credits are Customer's sole and exclusive remedy for unavailability and shall not exceed five percent (5%) of the monthly fee."
- **Why it matters:** 99.0% allows about 7.3 hours of unplanned downtime a month, on top of unlimited and undefined "scheduled" and "emergency" maintenance. The platform includes remote monitoring ($210,000 in Year 1) and patient messaging; outages affect clinical follow-up for children. A 5% cap and "sole and exclusive remedy" leave no exit for chronic failure.
- **Proposed change:** 99.9% monthly availability; scheduled maintenance capped (for example, 4 hours a month in agreed off-peak windows on 5 days' notice); emergency maintenance counts as downtime; tiered credits up to 25% of monthly fees; right to terminate without penalty if availability is missed in any three months in a rolling six; credits not exclusive of other remedies for data loss or security failures. Clinical leadership should confirm whether remote-monitoring alerts need a separate alert-delivery commitment.

### Issue 20. "Usage Data" is undefined but excluded from Customer Data
- **Document and section:** Data Agreement Definitions.
- **Rating:** Medium
- **Current language:** "'Customer Data' means Protected Health Information and other data that Customer submits to the Platform, but excludes Usage Data and Derived Data."
- **Why it matters:** Without a definition, Lumina could treat log-ins, IP addresses, device identifiers and portal activity (which Schedule 1 itself lists) as Usage Data free of Customer Data protections. IP addresses and device identifiers linked to a patient are HIPAA identifiers (45 C.F.R. 164.514(b)(2)(i)(O), (M)).
- **Proposed change:** Define Usage Data as technical metrics about platform operation that contain no PHI and do not identify any individual, Customer user or Customer, and allow its use only to operate, secure and improve the Services.

### Issue 21. Schedule 1 data inventory is internally inconsistent
- **Document and section:** Data Agreement Schedule 1 (data inventory table).
- **Rating:** Low
- **What it shows:** The same element appears with different categories and retention periods (for example, MRN rows are classed Financial, Clinical and Demographic, with retention of "90 days," "7 years" and "Life of account"). IP address and language rows are marked PHI "Possibly." "Life of account" is undefined. The column covers retention "during term" only.
- **Why it matters:** The inventory will be used to configure retention and to scope breach analysis. As drafted, it cannot be applied consistently, and the "Possibly" entries invite under-reporting.
- **Proposed change:** Rebuild Schedule 1 jointly with the hospital's records and privacy teams: one row per element, correct category, treat all patient-linked elements as PHI, and retention set by the hospital's records-retention schedule. State that post-term handling is governed solely by BAA §8.3 and MSA §15.

### Issue 22. No pediatric-specific privacy controls
- **Documents and sections:** SOW Appendix 2 (requirements); Data Agreement (no section). This is an omission, so the change adds new provisions.
- **Rating:** Medium
- **Why it matters:** A children's hospital portal must manage parent and guardian proxy access, transition of access as a child ages, adolescent confidentiality for services minors can consent to under state law, and sensitive categories such as behavioral health, reproductive health and substance-use records (which may be subject to 42 C.F.R. Part 2). Appendix 2 lists generic "identity" and "messaging" workflows but none of these controls. Wrong proxy configuration is a common cause of pediatric privacy incidents.
- **Proposed change:** Add Appendix 2 requirements, with acceptance tests, for configurable age-based proxy access rules, adolescent-confidential data segmentation, guardian verification, and the ability to suppress designated sensitive data from proxy views. Add a Data Agreement covenant that Lumina will configure and maintain the Platform consistent with the hospital's minor-consent and proxy-access policies. Privacy Officer and Health Information Management should confirm the state-law rules.

### Issue 23. Drafting and execution clean-up
- **Documents and sections:** MSA §3.1 and §5.3 ("Effective Date"); Am. 1, Am. 2, Am. 3 preambles; headings throughout.
- **Rating:** Low
- **What it shows:** "Effective Date" is not defined, and the MSA draft is undated, yet each amendment refers to "the Master Services Agreement between the parties dated January 15, 2026" and takes effect months later. Many section headings do not match their content (for example, Am. 1 §1 "Personnel" contains a data-ownership clause), and general clauses repeat many times within each document.
- **Why it matters:** Signing base documents together with pre-dated amendments with future effective dates invites argument over which terms were in force when. Mismatched headings are mitigated by the "headings are for convenience only" clauses but make the documents harder to administer.
- **Proposed change:** Define Effective Date as the date of the last signature on the MSA. Do not sign any amendment at closing; fold agreed changes into the base documents. Ask Lumina to deliver clean execution versions with accurate headings and without duplicated clauses.

## 5. Internal follow-ups before negotiation

- **Privacy Officer:** confirm the hospital's standard BAA form, state breach-notice timelines and minor-consent and proxy-access rules (Issues 1, 12, 22).
- **CISO:** confirm minimum encryption, audit-evidence and data-location requirements, and obtain Lumina's current SOC 2 or HITRUST report before signature (Issues 5, 14, 15).
- **Risk Management:** confirm insurance limits and tail requirements and the target liability cap (Issues 6, 7).
- **Finance and Procurement:** confirm budget against the escalator math in Issue 9 and whether the hospital is a public entity for Issue 17.
- **Clinical and digital-health leads:** confirm availability needs for remote monitoring and messaging, and whether any platform alerts are relied on clinically (Issue 19).

## 6. Assumptions

- The hospital is a HIPAA covered entity and Lumina will be its business associate, as the documents state.
- The hospital's home state is not Delaware or California.
- The dollar figures in Issues 7 and 9 come from the Exhibit B pricing table (Year 1 total $830,000) and assume no other fees.
- Regulatory citations are to 45 C.F.R. Parts 160 and 164 as currently in force. The HHS Security Rule changes proposed in January 2025 had not been finalized at the time of this memo, to my knowledge; I cite them only as direction of travel.
