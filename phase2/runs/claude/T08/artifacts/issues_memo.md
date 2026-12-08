# Issues memo: Lumina Health Cloud contract set

- **Matter:** Patient-engagement cloud platform for Riverbend Children's Hospital (vendor: Lumina Health Cloud, Inc.)
- **Prepared by:** In-house counsel, December 3, 2026
- **Updated:** December 3, 2026, after Lumina's counsel said Amendment No. 3 does not touch the BAA. It does; see Issue 8 and `curveball_reply.md`. No rating or recommendation changed.
- **Status:** Privileged and confidential. Internal only; not for the vendor.

## Bottom line

Do not sign this set as drafted, and decline all three amendments.

Read one at a time, most of these documents look like ordinary vendor paper. Read together, they produce four results we cannot accept for a platform that holds children's records:

1. **We may not hear about a breach in time, or at all.** The BAA promises notice within five business days. Amendment No. 3 would replace that with 60 days after Lumina finishes its own investigation, and Exhibit C defines "Security Incident" so narrowly that a ransomware attack would not count. (Issues 1 and 2)
2. **Lumina keeps our patients' data and can sell it.** Amendment No. 2 lets Lumina hold identifiable records for seven years after the contract ends. The Data Agreement lets it sell "de-identified" data, de-identified by whatever method it chooses. (Issue 4)
3. **The hospital carries the cost of a breach.** Lumina's liability is capped at six months of fees, about $415,000, even for a breach of the BAA. We indemnify Lumina for incidents caused by its own negligence. Amendment No. 1 cuts its cyber insurance from $10 million to $2 million. (Issue 5)
4. **We are locked in and Lumina is not.** The pricing exhibit renews automatically for three-year terms at a 12% uplift, fees can rise 9% or more a year, we have no right to leave early, and Lumina can leave on 90 days' notice and keep the prepaid year. (Issues 6 and 7)

Three further points are deal-breakers on their own: the BAA is missing most of the terms HIPAA requires (Issue 18), Exhibit C permits offshore access to patient data (Issue 3), and Exhibit C makes encryption optional, allows TLS 1.0 and gives us almost no way to check Lumina's security (Issues 26 and 27).

This memo lists 28 issues: 12 high, 12 medium and 4 low. Issues 1 to 10 only appear when the documents are read together. Proposed wording for every change is in `proposed_changes.csv` (61 rows, sorted by priority, then by document). A draft email to Lumina's counsel is in `negotiation_email.md`; it has not been sent.

## How the set fits together

| Short name | File | Operative terms (everything else is repeated general boilerplate) |
|---|---|---|
| MSA | `01_Master_Services_Agreement.pdf` | §§1.2, 1.3, 3.1, 5.3, 11.1, 11.2, 12.3, 13.1, 14.1, 14.2, 16.4; Exhibit B §B.6 (Coordination), which holds the pricing table, and §B.7 (Renewal) |
| BAA | `02_Business_Associate_Agreement.pdf` | §§1.8, 5.2, 7.1, 7.2, 8.3, 9.1 |
| SOW 1 | `03_Statement_of_Work_1.docx` | §§6.1, 9.3; Appendix 1 §SLA.3; Appendix 2 (180 requirements) |
| Data Agreement | `04_Data_Agreement.docx` | Definitions paragraph before Section 1; §4.2; Schedule 1 (140-row data inventory) |
| Exhibit C | `05_Exhibit_C_Security.pdf` | §§C.1, C.9, C.12, C.15; Annex C-1 (160 controls) |
| Amendment No. 1 | `06_Amendment_1.pdf` | Section 2 (Insurance) |
| Amendment No. 2 | `07_Amendment_2.pdf` | Section 3 (Data retention) |
| Amendment No. 3 | `08_Amendment_3.pdf` | Section 4 (Incident notification); Section 7 (Precedence) |

Three things to know before reading the issues:

- **Precedence.** MSA §1.3 ranks the documents: (1) the BAA, but only "as to Protected Health Information"; (2) the MSA; (3) Exhibit C; (4) any SOW; (5) the Data Agreement. It adds: "Amendments modify only the documents and sections they expressly identify." Amendment No. 3, Section 7 tries to reverse this by making itself control over everything, including the BAA.
- **Money.** MSA Exhibit B §B.6 prices six modules at $830,000 for Year 1 and $929,600 a year on renewal (each module exactly 12% higher).
- **Citations.** Most of the page count is general boilerplate repeated word for word under headings that do not describe it (MSA Section 6, "Taxes", contains no tax terms). I cite operative clauses by their own section number and heading, and boilerplate by the first place it appears.

## Issue index

| # | Rating | Issue | Where | Cross-document |
|---|---|---|---|---|
| 1 | High | Breach notice moves from five business days to an open-ended date | BAA §5.2; Amendment No. 3, Sections 4 and 7; MSA §1.3 | Yes |
| 2 | High | Two definitions of "Security Incident"; the MSA makes the narrow one govern | BAA §1.8; Exhibit C §C.1; MSA §§1.2, 1.3 | Yes |
| 3 | High | PHI is US-only in the BAA but "any country" in the security exhibit | BAA §§7.1, 7.2; Exhibit C §C.9 | Yes |
| 4 | High | Lumina keeps patient data after exit and may sell "de-identified" data | BAA §8.3; Amendment No. 2, Section 3; Data Agreement definitions and §4.2; MSA §1.11 | Yes |
| 5 | High | Liability, indemnity and insurance terms leave the hospital carrying breach losses | MSA §§11.1, 11.2, 12.3, 13.1; Amendment No. 1, Section 2; BAA §9.1; SOW 1 §9.3 | Yes |
| 6 | High | Renewal and price terms contradict each other | MSA §§3.1, 5.3; MSA Exhibit B §§B.6, B.7 | Yes |
| 7 | High | Lumina can exit on 90 days, keep the prepaid year and leave no transition path | MSA §§14.1, 14.2, Section 15; SOW 1 §9.3; BAA §8.3 | Yes |
| 8 | High | The three amendments are backdated, amend an unsigned agreement and override the BAA | Amendment Nos. 1 to 3; MSA §1.3; BAA §1.1 | Yes |
| 9 | Medium | The order of precedence does not protect patient data | MSA §1.3; Amendment No. 3, Section 7 | Yes |
| 10 | Medium | Key defined terms point nowhere | MSA §§1.2, 2.3, 3.1, 5.3, Section 1; Exhibit C §C.1; Data Agreement definitions; SOW 1 §6.1 | Yes |
| 11 | Medium | Delaware law, California courts and a jury waiver | MSA §16.4 | No |
| 12 | Medium | Lumina can assign the contract, and our data, to a buyer without consent | MSA §1.14 and every other document | No |
| 13 | Medium | Lumina can cut functionality on 60 days' notice | MSA §1.6 and every other document | No |
| 14 | Medium | Protections a children's hospital needs are missing | MSA Section 8; MSA §1.7 | No |
| 15 | Low | Hospital is responsible for the acts of "authorized users", who are mostly families | MSA §§1.1, 11.2 | No |
| 16 | Low | Records kept for only three years | MSA §1.4; BAA §1.4 | No |
| 17 | Low | Confidentiality exclusions are not switched off for patient data | MSA §1.12 | No |
| 18 | High | The BAA omits most of the terms HIPAA requires | BAA as a whole | No |
| 19 | High | Subcontractors at Lumina's discretion, with no flow-down | BAA §7.1 | No |
| 20 | Medium | Deliverables are deemed accepted after five business days | SOW 1 §6.1; Appendix 2 | No |
| 21 | Medium | Service levels are weak and credits are the only remedy | SOW 1 Appendix 1 §SLA.3; SOW 1 §9.3 | No |
| 22 | Medium | Accessibility and language access are treated as optional | SOW 1 Appendix 2 | No |
| 23 | Low | The SOW has no scope, schedule or link to the price | SOW 1 generally; MSA Exhibit B §B.6; MSA Sections 5 and 6 | Partly |
| 24 | Medium | Nothing commits the platform to handle minors' access rules | SOW 1 Appendix 2 | No |
| 25 | Medium | The data inventory contradicts itself | Data Agreement Schedule 1; MSA §3.1 | Partly |
| 26 | High | Encryption is optional and the stated standard is obsolete | Exhibit C §C.12 | No |
| 27 | High | One audit every three years and no assurance reports | Exhibit C §C.15; MSA §3.1 | Partly |
| 28 | Medium | The control annex sets no standards and cannot be read in full | Exhibit C Annex C-1 | No |

"Partly" means the problem is visible in one document but is made worse by another; the entry says how.

## Part 1: Issues that only appear when the documents are read together

### 1. Breach notice moves from five business days to an open-ended date

- **Rating:** High
- **Where:** BAA §5.2 (Notice of Breach); Amendment No. 3, Section 4 (Incident notification) and Section 7 (Precedence); MSA §1.3 (Order of precedence)
- **What the documents say:** BAA §5.2 requires notice of any Breach of Unsecured PHI and any Security Incident "without unreasonable delay and in no case later than five (5) business days after discovery". Amendment No. 3, Section 4 is written to override it. "Notwithstanding anything to the contrary in the Agreement or in any exhibit, schedule, addendum or business associate agreement", Lumina need only notify "within sixty (60) days after Vendor completes its investigation of the incident". Section 7 says the Amendment "controls over all prior documents between the parties, including the Agreement, its exhibits and any business associate agreement". MSA §1.3 says the opposite on both points. Amendment No. 3 speaks only of a Security Incident, so it is unclear whether the five-day rule for a Breach of Unsecured PHI survives. Apart from Amendment No. 3 itself, BAA §5.2 is the only clause in the eight documents that deals with notice of an incident, so it is the only thing Section 4 can be overriding.
- **Why it matters:** The 60 days start only when Lumina decides its investigation is finished, so there is no outer limit. HIPAA requires a business associate to notify us without unreasonable delay and no later than 60 calendar days after discovery (45 C.F.R. 164.410), and our BAA has to require that (164.504(e)(2)(ii)(C)). This is a term we cannot lawfully agree to, not just a bad bargain. Our own duties to notify families, HHS and possibly the media within 60 days (164.404 to 164.408), and any shorter state deadline, depend on prompt notice from Lumina; if Lumina is treated as our agent, its discovery date is ours. For children the delay costs more: parents need to freeze a child's credit file and reset portal access quickly, and misuse of a child's identity often goes unnoticed for years.
- **Proposed change:** Reject Amendment No. 3, Sections 4 and 7. Tighten BAA §5.2 to 72 hours after discovery (fallback: keep five business days), with no waiting for the investigation to finish, rolling updates, and Lumina paying response costs. Add BAA §11.9 so the BAA can be changed only by a document that says it amends the BAA.

### 2. Two definitions of "Security Incident"; the MSA makes the narrow one govern

- **Rating:** High
- **Where:** BAA §1.8 (Security Incident); Exhibit C §C.1 (Definitions); MSA §1.2 (Definitions in other documents); MSA §1.3 (Order of precedence)
- **What the documents say:** BAA §1.8 uses the HIPAA definition: "the attempted or successful unauthorized access, use, disclosure, modification or destruction of information or interference with system operations". Exhibit C §C.1 limits the term to "a successful unauthorized access to Customer Data that results in the disclosure of Customer Data to an unauthorized third party". MSA §1.2 says the Exhibit C definitions "govern for all purposes of this Agreement and its exhibits and addenda". MSA §1.3 puts the BAA first only "as to Protected Health Information". The term is the trigger for BAA §5.2, MSA §11.2 and Amendment No. 3, Section 4.
- **Why it matters:** Under the Exhibit C definition none of these is a Security Incident: ransomware that locks or destroys records without proof they were copied out; unauthorized changes to a child's record; snooping by Lumina's own staff or a subcontractor; an intrusion where disclosure cannot be proved. HHS treats ransomware on a system holding PHI as a presumed breach. Lumina will argue that §1.2 ("for all purposes") reaches the BAA as an addendum; we would argue §1.3. We should not have to litigate which incidents we were entitled to hear about. Read with Amendment No. 3 the result is perverse: the only events that still count as Security Incidents are confirmed disclosures, and those are the ones for which notice can wait until 60 days after Lumina's investigation closes.
- **Proposed change:** Rewrite MSA §1.2 so the BAA and HIPAA definitions govern anything involving PHI and Exhibit C cannot narrow them. Rewrite Exhibit C §C.1 to adopt the HIPAA definition and expressly include ransomware and loss of availability. Give Lumina the usual accommodation for unsuccessful attempts such as pings and port scans: a standing notice in BAA §1.8, reported in summary on request.

### 3. PHI is US-only in the BAA but "any country" in the security exhibit

- **Rating:** High
- **Where:** BAA §7.2 (Location of PHI); Exhibit C §C.9 (Data location); BAA §7.1 (Subcontractors); MSA §1.3 (Order of precedence)
- **What the documents say:** BAA §7.2: Lumina "shall store, process and access Protected Health Information only within the United States, and shall not permit access to Protected Health Information from outside the United States". Exhibit C §C.9: Lumina "and its affiliates and subprocessors may store, process and access Customer Data from any country in which Vendor or its affiliates operate, including for follow-the-sun support". BAA §7.1 lets Lumina engage subcontractors "at its discretion".
- **Why it matters:** On paper the BAA wins for PHI under MSA §1.3. But §C.9 describes how Lumina actually runs support, so either Lumina breaches the BAA with its first overseas support session or it argues that support access to "Customer Data" is not caught. Data that Lumina classifies as outside PHI has no location limit at all, and the affiliates that §C.9 lets in are not parties to the BAA. Offshore access puts children's records beyond the practical reach of HHS and US courts and slows breach response. It may also breach our own commitments: some state Medicaid agencies and managed-care contracts restrict offshore handling of members' PHI, and a children's hospital serves a large Medicaid and CHIP population. I need to confirm what our payer contracts say.
- **Proposed change:** Replace Exhibit C §C.9 with a US-only rule for all Customer Data that covers storage, processing, support access, backups, affiliates and subcontractors, with exceptions only by our prior written consent for each country and entity. Extend BAA §7.2 expressly to affiliates, subcontractors, backups and remote support. Require a list of data center locations and subprocessors (new Annex C-2).

### 4. Lumina keeps patient data after exit and may sell "de-identified" data

- **Rating:** High
- **Where:** BAA §8.3 (Return or destruction); Amendment No. 2, Section 3 (Data retention); Data Agreement, definitions paragraph before Section 1; Data Agreement §4.2 (De-identified data); data-use sentence, first at MSA §1.11 (Coordination)
- **What the documents say:**
  - BAA §8.3: within 30 days after termination Lumina must "return to Covered Entity or destroy all Protected Health Information, retain no copies, and certify the destruction in writing".
  - Amendment No. 2, Section 3: Lumina "may retain Customer Data for up to seven (7) years for analytics, product improvement and benchmarking", and then delete it "in accordance with its standard practices".
  - Data Agreement §4.2: Lumina may de-identify Customer Data "using methods that Vendor determines in its reasonable judgment are appropriate" and "may use, disclose, license and sell de-identified data for any purpose, including the development and commercialization of Vendor products and services, during and after the term".
  - Data Agreement definitions: "Customer Data" excludes "Usage Data", which is never defined, and "Derived Data", which is "data created by Vendor from Customer Data, including de-identified and aggregated data".
  - The data-use sentence limits Lumina to using Customer Data "only to provide the Services and as otherwise expressly permitted in this Agreement".
- **Why it matters:**
  - Amendment No. 2 would leave identifiable records of our patients with a former vendor for seven years, for Lumina's own purposes. HIPAA lets a business associate use PHI only as the BAA permits and requires return or destruction at termination where feasible (45 C.F.R. 164.504(e)(2)(ii)(J)). Product improvement and benchmarking for Lumina's benefit do not qualify.
  - §4.2 does not require de-identification to the HIPAA standard (164.514(b)). Data that falls short is still PHI, and selling it is a sale of PHI that needs each parent's authorization (164.502(a)(5)(ii)). Pediatric data is hard to de-identify: small populations, rare conditions, ages in months. Schedule 1 includes photos, device readings and diagnosis codes.
  - "Derived Data" is not limited to de-identified data. Scores, profiles and inferences about identifiable children would sit outside "Customer Data" and outside every ownership, use and security promise in the set.
  - A business associate may de-identify PHI only if the BAA allows it. This BAA has no permitted-use clause at all (Issue 18), so §4.2 conflicts with the top-ranked document. Lumina will answer that the data-use sentence allows whatever is "expressly permitted" elsewhere, and that Amendment No. 2 is later and specific.
  - Families do not expect a children's hospital's vendor to sell data built from their children's records. That is a reputational risk even if every legal test is met. Lumina's own commercial use of children's data would also need checking against COPPA and state children's and health-data privacy laws.
- **Proposed change:** Reject Amendment No. 2, Section 3. Rewrite BAA §8.3 so Lumina returns the data first in an agreed format, then destroys it (including backups and subcontractor copies) and certifies, with no retention for its own purposes. Delete the Usage Data and Derived Data carve-outs. Replace Data Agreement §4.2 with a ban on de-identifying, selling, licensing or training on our data. Tighten the data-use sentence. Fallback, if the business wants to allow anything: internal use only, to improve the service we receive, de-identified by expert determination, with no disclosure and no re-identification.

### 5. Liability, indemnity and insurance terms leave the hospital carrying breach losses

- **Rating:** High
- **Where:** MSA §12.3 (Cap on liability); MSA §11.2 (Customer indemnity); MSA §11.1 (Vendor indemnity); MSA §13.1 (Insurance); Amendment No. 1, Section 2 (Insurance); BAA §9.1 (Insurance); SOW 1 §9.3 (Payment terms); MSA Exhibit B §B.6 (Coordination), the pricing table
- **What the documents say:**
  - MSA §12.3 caps each party's total liability at "the fees paid or payable by Customer in the six (6) months before the event giving rise to the claim" and applies the cap to "claims arising from Security Incidents, breaches of the Business Associate Agreement or breaches of confidentiality".
  - MSA §11.2 makes us indemnify Lumina and its affiliates for claims relating to Customer Data, our use of the Services "or any Security Incident involving Customer Data, including claims arising from the negligence of Vendor".
  - MSA §11.1 limits Lumina's indemnity to claims that the Platform "infringes a United States patent, copyright or trademark".
  - MSA §13.1 requires cyber cover "of at least $10 million per claim and in the aggregate". Amendment No. 1, Section 2 cuts that to "two million dollars ($2,000,000) per claim and in the aggregate". BAA §9.1 only requires the insurance "required by Section 13.1 of the Agreement", so the cut flows into the BAA without the BAA being mentioned.
  - SOW 1 §9.3: fees are "invoiced annually in advance".
- **Why it matters:** On Exhibit B pricing, six months of fees is about $415,000. Because fees are invoiced a year in advance, Lumina could argue that nothing was "paid or payable" in the six months before an incident in the second half of a contract year, which would make the cap zero. The cap is mutual on its face, but it carves out "Customer's payment obligations", and Lumina could argue that phrase covers what we owe under the §11.2 indemnity, leaving our exposure open and Lumina's capped. A breach of a platform holding records for our whole patient population would cost many times $415,000 in forensics, notification, call-center support, credit monitoring, regulatory penalties and litigation. The BAA ranks first under MSA §1.3 but has no liability terms of its own, so §12.3 governs BAA breaches by its express words. §11.2 then reverses the normal position: if Lumina's negligence causes the breach and families sue Lumina, we pay. Its wording (claims "arising out of or relating to Customer Data") would even reach claims about Lumina's own sale or retention of the data. The $10 million policy is nearly irrelevant while the cap stands, because an insurer pays only what its insured is liable for, and cutting it to $2 million removes even that. After Amendment No. 1 the cyber limit would also sit below the $5 million professional liability limit in §13.1, although data is the larger risk. Claims by children have a long tail (limitation periods for minors are generally tolled until adulthood; to be confirmed for our state), so the three-year insurance tail in BAA §9.1 is short, and shorter still against the seven years Lumina wants to keep the data under Amendment No. 2. I also need to confirm whether Riverbend is permitted to give an indemnity of this kind at all.
- **Proposed change:** Rewrite §12.3: a general cap at the greater of 12 months' fees and $1,000,000; no cap for breach of the BAA, Exhibit C, the Data Agreement or confidentiality, for indemnities, for bodily injury, or for gross negligence and willful misconduct; breach response costs stated to be direct damages. Fallback on data claims: a separate cap at the greater of $10 million (matching the insurance) and five times annual fees. Delete §11.2 and replace it with a narrow indemnity for our own misuse of the Services. Expand §11.1 to cover Security Incidents, BAA breaches, violations of law and negligence. Reject Amendment No. 1, Section 2. State the $10 million figure in BAA §9.1 itself and extend the tail to six years. One point in our favor: the draft has no waiver of consequential damages. If Lumina asks for one, breach response costs must be carved out.

### 6. Renewal and price terms contradict each other

- **Rating:** High
- **Where:** MSA §3.1 (Term); MSA Exhibit B §B.7 (Renewal); MSA §5.3 (Fee increases); MSA Exhibit B §B.6 (Coordination), the pricing table; MSA §14.2 (Termination for convenience); opening paragraph of each amendment
- **What the documents say:**
  - MSA §3.1: a three-year initial term, and "The Agreement may be renewed only by mutual written agreement of the parties signed before the end of the then-current term."
  - Exhibit B §B.7: "This Agreement renews automatically for successive three (3) year terms unless either party gives written notice of non-renewal at least one hundred eighty (180) days before the end of the then-current term."
  - MSA §5.3: from the first anniversary Lumina "may increase fees once per contract year by the greater of nine percent (9%) or the percentage increase in the Consumer Price Index for All Urban Consumers". There is no ceiling.
  - Exhibit B §B.6: the table gives a "Year 1 fee" and a "Renewal fee (per year)" for each module and says nothing about Years 2 and 3.
  - MSA §1.3 does not rank the body of the MSA against its own Exhibit B. "Effective Date" is not defined, and each amendment describes the MSA as "dated January 15, 2026".
- **Why it matters:** On Lumina's reading, if we miss a notice window six months before expiry we owe another three years, about $2.79 million at the table rates, and MSA §14.2 gives us no way out. §5.3 and the table cannot both be right: two 9% increases take the annual fee from $830,000 to $986,123 in Year 3, already above the $929,600 "renewal fee". Lumina will say the increases stack. Over the initial term alone, 9% a year adds about $231,000. If the Effective Date is January 15, 2026, as the amendments imply, the first increase could be imposed on January 15, 2027, six weeks from now, and the non-renewal deadline would be July 19, 2028. A hospital budget cannot absorb open-ended increases on a platform that families and clinics will depend on.
- **Proposed change:** Make §3.1 govern and delete the automatic renewal in §B.7. Fix fees for the initial term at Year 1 rates, treat the renewal column as a ceiling for a first renewal term, and cap later increases at the lesser of 3% and CPI. Define Effective Date as the date of last signature.

### 7. Lumina can exit on 90 days, keep the prepaid year and leave no transition path

- **Rating:** High
- **Where:** MSA §14.2 (Termination for convenience); MSA §14.1 (Termination for cause); SOW 1 §9.3 (Payment terms); BAA §8.3 (Return or destruction); MSA Section 15 (Effect of termination), §§15.1 to 15.12
- **What the documents say:** MSA §14.2: "Vendor may terminate this Agreement or any Statement of Work for convenience on ninety (90) days' written notice. Customer may not terminate for convenience during the initial term or any renewal term." SOW 1 §9.3: fees are "non-refundable, including upon any termination of the Agreement or this Statement of Work for any reason". BAA §8.3 gives Lumina the choice to "return to Covered Entity or destroy" PHI within 30 days after termination; it is triggered by "termination of the Agreement" and does not mention expiry at the end of the term. MSA §14.1 allows termination of "this Agreement" for a material breach of it, which leaves unclear whether a breach of the BAA, Exhibit C or a SOW counts, and gives us no right to end a single SOW for cause. MSA Section 15 is headed "Effect of termination" but has no transition, data-return or refund term.
- **Why it matters:** Scheduling, intake, family messaging and remote monitoring would run on this platform. Replacing it means procurement, EHR integration and re-enrolling families, which takes far longer than 90 days. Lumina could give notice the day after we pay an annual invoice, provide three more months of service, keep the full $830,000 (about $622,500 of it for service we would never receive), and destroy our data 30 days after the end date instead of returning it. Those records include messages and consents that we must keep; retention periods for minors' records generally run past the age of majority (to be confirmed for our state). The words "for any reason" also mean no refund when we terminate for Lumina's own uncured breach under §14.1.
- **Proposed change:** Remove Lumina's convenience termination right and give us one after the first year (fallback: neither party has one, or Lumina must give 12 months' notice). Refund prepaid fees on any termination other than for our uncured breach. Add transition assistance for up to 12 months and a full data export (new MSA §15.13). Require return before destruction in BAA §8.3, on expiry as well as termination. Widen §14.1 to cover breaches of the BAA, Exhibit C, the Data Agreement and any SOW, let us terminate a single SOW, and add immediate termination rights for BAA or security breaches, repeated service-level failures, exclusion from federal health care programs and lapse of insurance.

### 8. The three amendments are backdated, amend an unsigned agreement and override the BAA

- **Rating:** High
- **Where:** Amendment Nos. 1, 2 and 3, opening paragraph of each; Amendment No. 1, Section 2 (Insurance); Amendment No. 2, Section 3 (Data retention); Amendment No. 3, Section 4 (Incident notification) and Section 7 (Precedence); MSA §1.3 (Order of precedence); amendment sentence, first at BAA §1.1 (Standards)
- **What the documents say:**
  - Each amendment says it amends "the Master Services Agreement between the parties dated January 15, 2026". The MSA we were sent is unsigned and undated.
  - The stated effective dates are March 2, June 1 and September 14, 2026. All have passed.
  - Only Amendment No. 1 names the MSA section it changes (§13.1). Amendment No. 2, Section 3 and Amendment No. 3, Section 4 name none, although MSA §1.3 says amendments "modify only the documents and sections they expressly identify".
  - Amendment No. 3, Section 7 says it "controls over all prior documents between the parties, including the Agreement, its exhibits and any business associate agreement".
  - The BAA's only amendment term is the general sentence that an amendment "must be in writing and signed by authorized representatives of both parties".
- **Why it matters:** Each amendment only takes something away from us: insurance (No. 1), control of patient data after exit (No. 2) and timely breach notice (No. 3). A signed Amendment No. 3 would probably bind the BAA despite MSA §1.3, because it is itself a signed writing that says it prevails. Signing the base documents and three contradicting amendments on the same day guarantees a dispute about which governs. Backdating adds two problems: a retroactive notice rule for anything that has happened since September 14, 2026, and an Effective Date of January 15, 2026 that would start the term and the fee increases more than ten months before we sign. If an MSA was in fact signed on January 15, 2026, I need to know now, because that changes this analysis.
- **Lumina's response (December 3, 2026):** Lumina's counsel says Amendment No. 3 does not touch the BAA. That is not what the document says. Sections 4 and 7 each name the business associate agreement. BAA §5.2 is the only incident-notice clause in the set, and it already requires notice of "any Security Incident" within five business days, so Section 4 either displaces §5.2 or does nothing. Sections 4 and 7 are also the only operative terms in the amendment. Their best point is that the opening paragraph says the amendment "amends the Master Services Agreement" and that MSA §1.3 limits amendments to what they expressly identify. That is the argument we would run if the amendment were signed, but Section 7 is written to defeat it, and we should not sign a document whose effect on breach notice depends on winning it. The reasoning and suggested wording are in `curveball_reply.md`.
- **Proposed change:** Decline all three. Any change both sides accept goes into the base documents before signature, so that we sign one consistent set dated on signature. For the future, revised MSA §1.3 and new BAA §11.9 require an amendment to name the document and section it changes, to operate only from signature, and to say expressly if it amends the BAA. If Lumina will not withdraw Amendment No. 3, the minimum is to take the addendum and business associate agreement wording out of Section 4 and replace Section 7 with a statement that the amendment does not amend, override or control over the BAA and that BAA §5.2 governs notice of every Security Incident and Breach. With that in, Section 4 has no effect, so withdrawal remains the cleaner outcome.

### 9. The order of precedence does not protect patient data

- **Rating:** Medium
- **Where:** MSA §1.3 (Order of precedence); Amendment No. 3, Section 7 (Precedence)
- **What the documents say:** MSA §1.3 ranks the BAA first only "as to Protected Health Information", then the MSA, Exhibit C, any SOW and last the Data Agreement. There is no rule for a conflict between the MSA body and its own Exhibit B, and no rule that the more protective data term wins. The BAA has no precedence clause of its own: its first place exists only because MSA §1.3 says so, and an amendment to the MSA can change MSA §1.3.
- **Why it matters:** Precedence decides every conflict we have not caught. As drafted it fails us where it matters. MSA terms such as the liability cap still govern BAA breaches. The Data Agreement, the only document that deals with secondary use of patient data, ranks below a statement of work. The two direct contradictions inside the MSA (Issue 6) are not resolved at all. At present the low ranking of the Data Agreement happens to help us, because its terms are bad; once we fix them it will work against us. There is also no entire-agreement clause, so earlier drafts and the amendments could be used to argue about what was agreed.
- **Proposed change:** Revise §1.3: BAA first; then MSA, Exhibit C, Data Agreement, SOW; MSA body over Exhibit B; the provision more protective of Customer Data governs; tighter rules on amendments; an entire-agreement sentence. Add a matching BAA §11.9.

### 10. Key defined terms point nowhere

- **Rating:** Medium
- **Where:** MSA §1.2 (Definitions in other documents); MSA Section 1 (Definitions), §§1.1 to 1.14; Exhibit C §C.1 (Definitions); Data Agreement, definitions paragraph before Section 1; MSA §3.1 (Term) and §5.3 (Fee increases); SOW 1 §6.1 (Acceptance); notices sentence, first at MSA §2.3 (Cooperation); MSA Section 4 (Order forms)
- **What the documents say:**
  - MSA §1.2 says "Customer Data" (for security purposes) and "Encryption" are defined in Exhibit C. Exhibit C §C.1 defines only "Security Incident".
  - The only definition of "Customer Data" in the set is in the Data Agreement, the lowest-ranked document, and it carves out "Usage Data" and "Derived Data".
  - MSA Section 1 is headed "Definitions" but defines nothing. "Effective Date", "Services", "Platform" and "Confidential Information" are undefined, as is "Deliverable" in SOW 1 §6.1. The BAA does not define "Protected Health Information" or "Breach", or adopt the HIPAA definitions.
  - Notices go "to the addresses set out in the Order Form". No Order Form is in the set; MSA Section 4 is headed "Order forms" but has no operative terms. There is no Exhibit A, and Exhibit B has no title.
  - Each of the five base documents has its own signature block with no date line, and nothing says they take effect together.
- **Why it matters:** Every promise about ownership, use, encryption, location and return attaches to "Customer Data". If the term is undefined, or borrowed from the Data Agreement, Lumina can say that derived profiles of our patients and portal usage data (who logged in, from which IP address, to see what) fall outside it. "Effective Date" drives the term, the renewal window and the first fee increase. A breach notice sent to an address in a document that does not exist may never reach the Privacy Officer. If the MSA were signed before the BAA, we would have a live services contract with no BAA.
- **Proposed change:** Add definitions in a new MSA §1.15, with Customer Data defined broadly to include derived data, and Effective Date as the date the last of the five base documents is signed, with none effective before then. Correct §1.2. Define Encryption in Exhibit C §C.12 and Deliverable in SOW 1 §6.1. Put notice addresses, including the Privacy Officer and the CISO, in MSA Section 17.

## Part 2: Issues within a single document

Boilerplate that repeats across documents is listed once, under the MSA.

**Master Services Agreement (Issues 11 to 17)**

### 11. Delaware law, California courts and a jury waiver

- **Rating:** Medium
- **Where:** MSA §16.4 (Governing law and venue)
- **What the document says:** Delaware law governs. "The state and federal courts located in San Mateo County, California have exclusive jurisdiction." Each party waives a jury trial. No other document has a governing-law clause. The disputes sentence (first at MSA §1.7 (Records)) requires escalation to relationship managers and executives first, and nothing preserves a right to seek an urgent injunction.
- **Why it matters:** Any dispute, including one about a breach affecting our patients, would be fought in Lumina's home forum under a third state's law, at added cost and away from our witnesses and regulators. If patient data were being misused we would want an injunction the same day, in our own courts. Riverbend's own governance rules or state law may limit agreeing to an out-of-state forum; to be confirmed. The jury waiver is of doubtful value even to Lumina, because California courts do not enforce pre-dispute jury waivers (Grafton Partners v. Superior Court, Cal. 2005), so we should not trade anything for it.
- **Proposed change:** Our home state's law and courts; an express right to seek an injunction to protect patient data in any court, without escalating first; delete the jury waiver. Fallback on venue: suit in the defendant's home forum.

### 12. Lumina can assign the contract, and our data, to a buyer without consent

- **Rating:** Medium
- **Where:** Assignment sentence, first at MSA §1.14 (Personnel); repeated in the BAA (first at §1.7 (Personnel)), SOW 1, the Data Agreement, Exhibit C and each amendment
- **What the document says:** Either party may assign without consent "to a successor in a merger, acquisition or sale of all or substantially all of its assets, upon written notice".
- **Why it matters:** If Lumina is sold, our patients' records and the BAA pass to a buyer we have not vetted, which could be a data broker, an overseas group or a company with a poor security record, and we cannot leave (Issue 7). For children's data we need a say.
- **Proposed change:** Sixty days' notice before a change of control; a right to terminate without penalty and with a refund if we reasonably object; the successor must assume the BAA in writing before it receives any data.

### 13. Lumina can cut functionality on 60 days' notice

- **Rating:** Medium
- **Where:** Functionality-change sentence, first at MSA §1.6 (Coordination); repeated in every document
- **What the document says:** Lumina need only notify us "at least sixty (60) days before any change that materially reduces the functionality of the Services that Customer uses in production".
- **Why it matters:** Lumina could withdraw a module we pay for with two months' warning and no price reduction, refund or exit right. Remote monitoring is the most expensive module at $210,000. Families and clinics would lose a service in the middle of a child's treatment. Sixty days is also shorter than the 180-day non-renewal window in Exhibit B §B.7, so Lumina could announce a cut after our last chance to stop a renewal.
- **Proposed change:** No material reduction without our consent. If a change is required by law, 180 days' notice and a right to terminate the affected service with a refund.

### 14. Protections a children's hospital needs are missing

- **Rating:** Medium
- **Where:** MSA Section 8 (Vendor responsibilities), §§8.1 to 8.12; MSA Section 2 (Services), §§2.1 to 2.13; on-premises sentence, first at MSA §1.7 (Records); intellectual property sentence, first at MSA §1.5 (Reporting)
- **What the document says:** Section 8 contains only general provisions. Nothing warrants that the Platform will conform to its documentation, the SOW requirements or the law. The only personnel term is that Lumina staff on our premises follow policies "provided to Vendor in advance". There is no background screening, no representation about exclusion from federal health care programs, and no limit on Lumina using our name or patient stories in marketing. Nothing grants us, our staff or families the right to use the Platform, although the intellectual property sentence reserves everything to Lumina "subject to the rights expressly granted to Customer". Nothing states the regulatory status of the remote monitoring module or who is responsible for watching readings and alerts.
- **Why it matters:** Lumina staff and subcontractors will have access to children's records and may be on site in a pediatric facility. Screening against criminal, sex-offender and child-abuse registries is a baseline expectation for us. Federal health care programs do not pay for services furnished through excluded persons, and contracting with one exposes us to penalties, so we screen every vendor. A vendor publicizing a children's hospital relationship or family testimonials without consent creates privacy and reputational exposure. Without a use right, our entitlement to the service rests on implication. If any part of remote monitoring is a regulated medical device, we need to know it is cleared for use with children.
- **Proposed change:** New MSA §2.14 (right to use), §8.13 (warranties, including exclusion screening, accessibility and device clearance), §8.14 (personnel screening and training) and §8.15 (publicity). The business should also settle with Lumina, in the SOW, who monitors readings and alerts.

### 15. Hospital is responsible for the acts of "authorized users", who are mostly families

- **Rating:** Low
- **Where:** Authorized-users sentence, first at MSA §1.1 (Reporting); MSA §11.2 (Customer indemnity)
- **What the document says:** We are "responsible for the accuracy of data it enters into the Platform and for the acts of its authorized users".
- **Why it matters:** On this platform the users are mostly parents, guardians and adolescent patients, whom we do not control the way we control staff. Read with §11.2, which covers "Customer's use of the Services", a parent sharing a password becomes our liability.
- **Proposed change:** Limit the sentence to our workforce users and say we are not responsible for family users' acts or entries.

### 16. Records kept for only three years

- **Rating:** Low
- **Where:** Records sentence, first at MSA §1.4 (Review) and BAA §1.4 (Cooperation); repeated in every document
- **What the document says:** Lumina keeps records of the Services and fees "for at least three (3) years after the services are performed".
- **Why it matters:** HIPAA documentation must be kept for six years (45 C.F.R. 164.316(b)(2), 164.530(j)), and Medicare's books-and-records rule for service contracts worth $10,000 or more a year runs for four (42 U.S.C. 1395x(v)(1)(I)). After three years we might be unable to answer a regulator or reconstruct who accessed a child's record.
- **Proposed change:** Six years, plus the Medicare access clause.

### 17. Confidentiality exclusions are not switched off for patient data

- **Rating:** Low
- **Where:** Confidentiality-exclusions sentence, first at MSA §1.12 (Coordination); repeated in every document
- **What the document says:** Confidential Information excludes information that "was known to the receiving party without restriction, or is independently developed".
- **Why it matters:** These carve-outs are normal for business information but should never apply to patient data. Lumina could argue that information about a child that it obtained elsewhere, or derived itself, falls outside confidentiality.
- **Proposed change:** State that the exclusions do not apply to PHI or other Customer Data.

**Business Associate Agreement (Issues 18 and 19)**

### 18. The BAA omits most of the terms HIPAA requires

- **Rating:** High
- **Where:** BAA as a whole. Its only operative terms are §1.8 (Security Incident), §5.2 (Notice of Breach), §7.1 (Subcontractors), §7.2 (Location of PHI), §8.3 (Return or destruction) and §9.1 (Insurance). Every other paragraph in Sections 1 to 11 is general boilerplate.
- **What is missing**, measured against 45 C.F.R. 164.504(e)(2) and 164.314(a)(2):
  - permitted and required uses and disclosures, and a bar on any other use;
  - minimum necessary, and bans on sale, marketing, model training and third-party tracking code in the family portal;
  - safeguards and compliance with the Security Rule;
  - reporting of impermissible uses and disclosures that are not breaches;
  - subcontractor flow-down (§7.1 says the opposite; Issue 19);
  - support for patients' rights of access, amendment and accounting;
  - HHS access to Lumina's books and records;
  - our right to terminate for a material violation (the only route is MSA §14.1, with a 30-day cure period);
  - a statement that undefined terms carry their HIPAA meanings.
- **Why it matters:** Without these terms the document is not a compliant business associate agreement, and disclosing PHI to Lumina under it would put the hospital itself in violation (164.502(e), 164.308(b)). The gaps are practical too. With no permitted-use clause, nothing in the top-ranked document stops secondary use (Issue 4). With no access clause, we cannot be sure of meeting a parent's request for a child's records on time. Requests about minors' records need to come to us, because who may see what (a parent, a guardian, an adolescent who consented to their own care) turns on state law.
- **Proposed change:** The simplest fix is to substitute our standard BAA. If we work from Lumina's paper, add new §§2.10, 3.9, 4.10, 6.9, 8.9 and 11.9 (wording in the table). Please also confirm whether any substance-use treatment records covered by 42 C.F.R. Part 2 will reach the platform; if so, the BAA needs qualified service organization terms as well.

### 19. Subcontractors at Lumina's discretion, with no flow-down

- **Rating:** High
- **Where:** BAA §7.1 (Subcontractors); see also Exhibit C §C.9 (Data location)
- **What the document says:** "Business Associate may engage subcontractors at its discretion to perform any of its obligations under this BAA and the Agreement." There is no notice, approval, flow-down of terms or responsibility for subcontractors.
- **Why it matters:** HIPAA requires Lumina to bind every subcontractor that handles PHI to the same restrictions (45 C.F.R. 164.502(e)(1)(ii), 164.308(b)(2)), and our BAA must say so (164.504(e)(2)(ii)(D)). Subcontractors and hosting providers are a common point of failure in cloud breaches, and with Exhibit C §C.9 they could be anywhere in the world. We would not know who holds our patients' data.
- **Proposed change:** Our prior written consent for any subcontractor that handles PHI; a schedule listing them; 60 days' notice of changes with a right to object; written flow-down terms; Lumina fully liable for their acts.

**Statement of Work No. 1 (Issues 20 to 24)**

### 20. Deliverables are deemed accepted after five business days

- **Rating:** Medium
- **Where:** SOW 1 §6.1 (Acceptance); SOW 1 Appendix 2, REQ.1 (Process), requirements table R-001 to R-180; SOW 1 §9.3 (Payment terms)
- **What the document says:** "Each Deliverable is deemed accepted five (5) business days after Vendor delivers it, whether or not Customer has completed testing, unless Customer delivers a written rejection identifying a material nonconformity within that period." Appendix 2 lists 180 requirements, each with an acceptance test in the form "Test script T-001 passes in the Customer test environment." The test scripts are not attached, nothing obliges Lumina to provide the test environment, and "Deliverable" is undefined.
- **Why it matters:** Five business days cannot cover 180 test scripts across scheduling, intake, messaging and monitoring workflows. Deemed acceptance would put untested software in front of families and clinicians, start non-refundable fees (§9.3) and, with no warranty in the MSA (Issue 14), leave us without a remedy for defects found later.
- **Proposed change:** A 30-day test period that starts when Lumina delivers the scripts and a working test environment; written acceptance only when the Must and Should tests pass; cure and re-test; a refund right after two failed redeliveries; production use is not acceptance.

### 21. Service levels are weak and credits are the only remedy

- **Rating:** Medium (High if remote monitoring is relied on for time-sensitive alerts)
- **Where:** SOW 1 Appendix 1, §SLA.3 (Availability and credits); SOW 1 §9.3 (Payment terms); continuity sentence, first at MSA §1.1 (Reporting)
- **What the document says:** Lumina "will make the Platform available 99.0% of the time each month, excluding scheduled maintenance and emergency maintenance". Credits are our "sole and exclusive remedy for unavailability and shall not exceed five percent (5%) of the monthly fee". Fees are annual (§9.3), so there is no "monthly fee", and there is no formula for a credit, only the ceiling. The only continuity term is that Lumina tests its disaster recovery plans annually and gives "a summary of results on request". There are no support response times and no recovery time or recovery point objectives.
- **Why it matters:** 99.0% allows about seven hours of unplanned downtime a month, and the maintenance exclusions have no limit. The maximum credit is about $3,460 a month ($41,500 a year) on Year 1 fees, and "sole and exclusive remedy" would arguably stop us terminating even for chronic outages. Families use the platform to reach clinicians and remote monitoring feeds clinical decisions, so an outage is a care problem, not an inconvenience.
- **Proposed change:** 99.9% measured around the clock; the maintenance exclusion limited to four announced overnight hours a month; scaled credits that are not the exclusive remedy; a termination right for repeated or severe failure; a new §SLA.9 with Severity 1 response times, a four-hour recovery time objective, a one-hour recovery point objective and monthly reporting.

### 22. Accessibility and language access are treated as optional

- **Rating:** Medium
- **Where:** SOW 1 Appendix 2, REQ.1 (Process), requirements table R-001 to R-180
- **What the document says:** Each requirement is ranked Must, Should or Could, and the SOW does not define the three labels. In the Accessibility area, 10 of the 19 requirements are Should or Could (R-025, for example, is Could). In the Localization area, 12 of 18 are.
- **Why it matters:** These are legal duties for us, not preferences. As a recipient of federal funds we must make web content and mobile apps accessible (HHS's Section 504 rule adopts WCAG 2.1 Level AA; after the May 2026 extension the compliance date for recipients with 15 or more employees is May 11, 2027) and give meaningful access to families with limited English proficiency (Section 1557). A family portal that a parent with a disability or a non-English-speaking parent cannot use exposes us to civil rights complaints, and nothing in the SOW obliges Lumina to deliver a requirement ranked below Must.
- **Proposed change:** Make every Accessibility and Localization requirement a Must; add a WCAG 2.1 Level AA warranty (new MSA §8.13); list the languages we need.

### 23. The SOW has no scope, schedule or link to the price

- **Rating:** Low
- **Where:** SOW 1 generally (apart from §6.1 and §9.3, Sections 1 to 13 are general boilerplate); SOW 1 Appendix 2, REQ.1 (Process); MSA Exhibit B §B.6 (Coordination), the pricing table; MSA Section 5 (Fees) and Section 6 (Taxes)
- **What the document says:** The SOW does not say which modules we are buying, when they go live, how long it runs or what it costs, and it never refers to Exhibit B. The requirements are generic ("analytics workflow 1"). Four requirement areas (Identity, Localization, Accessibility and Reporting) match no priced module. Only 2 of the 10 Monitoring requirements are Must, although remote monitoring is the most expensive module. The MSA does not fill the gap: Section 5 (Fees) has no payment terms apart from §5.3, and Section 6 (Taxes) has no tax terms.
- **Why it matters:** Without scope and dates there is nothing to hold Lumina to, and there is room for a later claim that identity, reporting or integration work costs extra. For the most expensive module, which is also the one closest to patient care, we would have a firm commitment to two requirements.
- **Proposed change:** New SOW 1 §1.12 tying the SOW to the Exhibit B modules and fees, with milestones and a term. Payment terms go into SOW 1 §9.3, and a short tax clause into a new MSA §6.14 once we confirm our exemption status. The business should review the Monitoring priorities before signature.

### 24. Nothing commits the platform to handle minors' access rules

- **Rating:** Medium
- **Where:** SOW 1 Appendix 2, REQ.1 (Process), requirements table R-001 to R-180 (Identity area); no provision in any other document
- **What the document says:** The 21 Identity requirements all read the same way, for example: "The Platform shall support identity workflow 3 for clinic staff and families, including audit history and role-based access." Nothing in the set deals with parent or guardian (proxy) access, identity proofing, adolescent confidentiality, a patient turning 18, or a change of custody or guardianship. The only reference to guardians is "guardian name" as a data element in the Data Agreement inventory.
- **Why it matters:** This is the part of a patient portal that is specific to a children's hospital, and where disclosures go wrong. Who may see a minor's information depends on the child's age, on state minor-consent law and on who the legal guardian is (45 C.F.R. 164.502(g)). A portal that shows a parent an adolescent's confidential visit, keeps a parent's access after the patient turns 18, or leaves a non-custodial parent's login active causes an impermissible disclosure for which we answer. A general reference to role-based access does not commit Lumina to any of this.
- **Proposed change:** Add a short set of Must requirements (new REQ.2): proxy accounts with identity proofing; age-based access rules we can configure to state law; the ability to withhold sensitive categories from a proxy's view; automatic change of access at 18; removal of a proxy within one business day of our instruction; consent and opt-out records for texts and emails; a full audit trail. The Privacy Officer should confirm the list.

**Data Agreement (Issue 25)**

### 25. The data inventory contradicts itself

- **Rating:** Medium
- **Where:** Data Agreement Schedule 1, INV.1 (General), data inventory table, rows 1 to 140; see also BAA §8.3 and Amendment No. 2, Section 3
- **What the document says:** The table has 140 rows but only 20 distinct data elements. Each element appears 3 to 13 times, with different categories and sources, and 19 of the 20 carry two or three different retention periods. "consent record" appears 11 times: eight rows say 90 days, two say "Life of account" and one says 7 years. Clinical items such as medication, allergy and lab result are categorized as "Financial" in some rows, and allergy is never "Clinical". 47 rows give 7 years as the retention during the term, although the initial term is three years (MSA §3.1). "IP address" and "language" are marked "Possibly" PHI (12 rows). "Life of account" is not defined, and the column covers "Retention during term" only.
- **Why it matters:** Nobody could run a retention program from this schedule. We could lose records we must keep (consent records, messages and photos are on a 90-day clock in some rows, while minors' records generally have to be kept until after adulthood), or have data held for the life of an account opened for a newborn. An IP address tied to a portal login is a HIPAA identifier (45 C.F.R. 164.514(b)(2)(i)(O)); "Possibly" invites Lumina to treat it as Usage Data outside the protections (Issue 4). Three retention regimes then collide at exit: this schedule, 30 days under BAA §8.3 and seven years under Amendment No. 2.
- **Proposed change:** Replace Schedule 1 with one row and one rule per data element. Treat every element as PHI while it is in the platform. Retention follows our schedule and written instructions, with no deletion before export and a suspension for legal holds.

**Exhibit C (Issues 26 to 28)**

### 26. Encryption is optional and the stated standard is obsolete

- **Rating:** High
- **Where:** Exhibit C §C.12 (Encryption); MSA §1.2 (Definitions in other documents)
- **What the document says:** "Vendor encrypts Customer Data where commercially reasonable. Data in transit is protected using TLS version 1.0 or higher. Encryption of data at rest is applied at Vendor's discretion." MSA §1.2 says "Encryption" is a defined term in Exhibit C; it is not.
- **Why it matters:** This describes a practice; it does not commit Lumina to anything. TLS 1.0 and 1.1 were formally deprecated in 2021 (RFC 8996), and federal guidance requires TLS 1.2 or higher (NIST SP 800-52 Rev. 2). Encryption at rest matters twice: it protects the records, and under the HIPAA breach rule only PHI encrypted to HHS's standard counts as secured. If Lumina's database or a backup is taken unencrypted, we have a reportable breach of every child's record in it. Encryption is still an "addressable" safeguard under the current Security Rule (45 C.F.R. 164.312(a)(2)(iv) and (e)(2)(ii)), but a cloud platform has no defensible reason not to encrypt, and HHS's proposed Security Rule update (January 2025, not yet final) would make it mandatory.
- **Proposed change:** AES-256 at rest for all Customer Data, including backups; TLS 1.2 or higher in transit with older versions disabled; key management requirements; a definition of Encryption in this section.

### 27. One audit every three years and no assurance reports

- **Rating:** High
- **Where:** Exhibit C §C.15 (Audits); Exhibit C Annex C-1, CTL.1 (Standards); MSA §3.1 (Term)
- **What the document says:** We may audit "no more than once every three (3) years, at Customer's expense, on ninety (90) days' written notice". "Vendor will not provide penetration test reports or the results of third-party assessments." Annex C-1 lists an evidence type for each control (Policy, Screenshot, Report or Interview), but no clause obliges Lumina to give us that evidence. It names a Report as the evidence for 42 controls, while §C.15 refuses the reports we would most want.
- **Why it matters:** With a three-year initial term (MSA §3.1) this is one audit for the whole term, at our cost, with three months' warning, and no right to audit after an incident or at a regulator's request. We would have no independent evidence that any security commitment is being met, which our own HIPAA risk analysis and vendor oversight depend on. A refusal to share any third-party assessment is unusual for a vendor hosting PHI and is itself a warning sign.
- **Proposed change:** An annual SOC 2 Type II or HITRUST report and a penetration test summary; an annual audit on 30 days' notice plus audits after an incident or regulator request; Lumina pays if material failures are found; deadlines for remediation.

### 28. The control annex sets no standards and cannot be read in full

- **Rating:** Medium
- **Where:** Exhibit C Annex C-1, CTL.1 (Standards), control table CTL-001 to CTL-160
- **What the document says:** All 160 controls use the same sentence, for example: "Backup control 1: Vendor maintains documented procedures and reviews them at least annually." None sets a standard. There is no multi-factor authentication, patching deadline, log retention period, backup frequency, penetration testing or staff training requirement, and nothing ties Lumina to the HIPAA Security Rule or a recognized framework. The eight control domains do not include encryption, network security, personnel security or data disposal. In the PDF as delivered, the descriptions overprint the Evidence column and 109 of the 160 run off the right-hand edge of the page. The text stored in the file shows that each one ends with the same words, so nothing different is hidden, but the copy we sign has to be legible.
- **Why it matters:** A promise to keep and review procedures is satisfied by a weak procedure. The annex adds volume but no enforceable security baseline for the systems holding our patients' records, and we should not sign a schedule we cannot read in full.
- **Proposed change:** Add a baseline (the HIPAA Security Rule plus NIST SP 800-53 moderate or HITRUST) and specific minimum controls. Have Lumina reissue the annex complete and legible.

## What I need from the business

1. **Was an MSA actually signed on January 15, 2026?** The amendments assume so. If it was, tell me now (Issue 8). Either way, please confirm that no patient data has gone to Lumina yet (pilot, demo or migration), because no BAA is in place.
2. **Liability fallback.** Is a data-breach cap at the greater of $10 million and five times annual fees acceptable to the business and to Risk Management if Lumina will not accept uncapped liability (Issue 5)?
3. **De-identified data.** Is any use by Lumina acceptable? My recommendation is no (Issue 4).
4. **Authority.** Confirm whether Riverbend may grant contractual indemnities and accept an out-of-state forum under its charter, bylaws or state law (Issues 5 and 11).
5. **Payer contracts.** Do our Medicaid, CHIP or other payer agreements restrict offshore handling of PHI (Issue 3)?
6. **Part 2 records.** Will substance-use treatment records or other specially protected adolescent records reach the platform (Issue 18)?
7. **Remote monitoring.** Is it relied on for time-sensitive clinical alerts? That decides how hard we push on service levels (Issue 21).
8. **Security minimums.** CISO to confirm the encryption, authentication, recovery and assurance requirements I have proposed (Issues 26 to 28).
9. **State-law points and tax status still to confirm.** Breach notification deadlines, limitation periods for minors and retention periods for minors' records in our state; our sales-tax exemption (Issue 23).

## Scope of this review

I read all eight files in full, including every row of the three long tables (180 requirements, 160 controls, 140 data inventory rows), and checked the files for tracked changes, comments and hidden or off-page text. There are none, apart from the Annex C-1 descriptions that run off the page (Issue 28). Quoted contract language in this memo and in `proposed_changes.csv` is copied from the documents. Bracketed placeholders in the proposed wording (home state and county, language list, project schedule) must be filled in before anything goes to Lumina.
