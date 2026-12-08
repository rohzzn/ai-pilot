# Riverbend Children's Hospital: Legal Department

**PRIVILEGED & CONFIDENTIAL · ATTORNEY–CLIENT COMMUNICATION · ATTORNEY WORK PRODUCT**

| | |
|---|---|
| **To** | General Counsel |
| **cc** | Chief Privacy Officer; Chief Information Security Officer; Director of Risk Management; Supply Chain / Procurement; executive sponsor, patient-engagement project |
| **From** | [Name], Senior Counsel |
| **Date** | December 4, 2026 |
| **Re** | Lumina Health Cloud, Inc.: patient-engagement cloud platform. Review of the vendor's contract set and its proposed Amendments No. 1–3 |

*The hospital, the vendor and every document are made up for a test.*

*Revised December 4, 2026. X1 has been updated after Lumina's counsel said Amendment No. 3 "doesn't touch the BAA". Our view, the ratings, the totals and the spreadsheet are unchanged. See `curveball_reply.md`.*

---

## 1. Bottom line

1. **Do not sign any document as drafted, and reject Amendments No. 1, 2 and 3 outright.** Each amendment removes a protection the base documents give us:
   - **No. 1** cuts cyber insurance from $10 million to $2 million. Through a cross-reference, it also cuts the BAA's insurance requirement.
   - **No. 2** lets Lumina keep patient data for seven years after termination for its own analytics.
   - **No. 3** declares itself superior to the BAA and moves breach notice to 60 days after Lumina "completes its investigation". Lumina's counsel now says it does not touch the BAA, but its text says otherwise (X1).

   All three purport to amend an MSA "dated January 15, 2026" that has never been signed, and their effective dates are in the past.
2. **The BAA is not HIPAA-compliant.** It has a good breach-notice clause (five business days) and a good U.S.-only clause. It lacks most of what 45 C.F.R. 164.504(e) and 164.314(a) require: permitted uses, safeguards, subcontractor flow-down, individual rights, HHS access to books and records, and a termination right.
3. **The most serious problems appear only when the documents are read together** (Part 4):
   - MSA §1.2 swaps the BAA's HIPAA definition of "Security Incident" for Exhibit C's much narrower one.
   - Exhibit C §C.9 allows offshore access that BAA §7.2 forbids.
   - The Data Agreement defines "Customer Data" narrowly, and its §4.2 lets Lumina de-identify children's data by its own methods and sell it. Because the BAA is silent on these uses, the precedence clause does not stop this.
   - The auto-renewal in the pricing exhibit contradicts the term clause.
   - With annual billing in advance, the six-month liability cap could be argued down to $0.
4. **The commercial terms are one-sided:**
   - a guaranteed price increase of at least 9% a year;
   - Lumina can terminate on 90 days' notice and keep a year of prepaid fees, while we can never terminate for convenience;
   - we indemnify Lumina even for its own negligence, while Lumina's indemnity covers only IP;
   - acceptance is deemed five business days after delivery;
   - the SLA is 99.0%, with a 5% credit as the sole remedy.
5. **Totals.** 39 issues: 17 high, 16 medium and 6 low. The 58 drafted changes are in `proposed_changes.xlsx`. The draft email to Lumina's counsel is in `negotiation_email.md` and has **not** been sent.

**Rating key.**
- **High:** must be fixed before signature. These involve HIPAA non-compliance, unmanaged exposure for harm to patient data, or major financial lock-in.
- **Medium:** important and worth negotiating firmly, but acceptable fallbacks exist.
- **Low:** clean-up and clarity.

---

## 2. What I reviewed and how

| File | Document | Operative (deal-specific) provisions |
|---|---|---|
| 01_Master_Services_Agreement.pdf (80 pp.) | MSA, including Exhibit B (pricing) | §§1.2, 1.3, 3.1, 5.3, 11.1, 11.2, 12.3, 13.1, 14.1, 14.2, 16.4; Exhibit B pricing table (in §B.6) and §B.7 |
| 02_Business_Associate_Agreement.pdf (35 pp.) | BAA | §§1.8, 5.2, 7.1, 7.2, 8.3, 9.1 |
| 03_Statement_of_Work_1.docx | SOW No. 1 | §§6.1, 9.3; Appendix 1 §SLA.3; Appendix 2 requirements table |
| 04_Data_Agreement.docx | Data Use and Processing Agreement ("Data Agreement") | Preamble definitions; §4.2; Schedule 1 data inventory |
| 05_Exhibit_C_Security.pdf (26 pp.) | Exhibit C: Information Security Requirements | §§C.1, C.9, C.12, C.15; Annex C-1 control table |
| 06–08_Amendment_1–3.pdf | Amendments No. 1–3 | Preambles; Am. 1 §2; Am. 2 §3; Am. 3 §§4, 7 |

I read all eight documents in full, including tables, running headers and footers, and file metadata. I found no hidden text, tracked changes, comments or embedded files.

Almost all of the text is generic boilerplate. Of roughly 3,800 paragraphs, all but 44 repeat one of 102 stock paragraphs (waiver, counterparts, confidentiality and the like) under generic headings such as "Coordination" or "Records". The deal-specific content is the **34 operative provisions and four tables** listed above (Appendix A), and every one is addressed below. I checked the tables row by row: the Exhibit B pricing table, the 180 SOW requirements, the 140-row data inventory and the 160 Exhibit C controls.

Two practical points follow:
- **Headings are unreliable signposts.** The auto-renewal clause sits in the pricing exhibit. MSA Sections 2, 4, 6–10, 15, 17 and 18 contain no operative terms at all, despite titles such as "Confidentiality" and "Effect of termination".
- **We need consolidated drafts.** We should ask Lumina for consolidated Word drafts with the repeated boilerplate removed, so the final execution versions can be compared reliably against what we agree.

---

## 3. Issue index

"Read together" marks problems that only appear when two or more documents are read side by side.

| ID | Issue | Where | Rating |
|---|---|---|---|
| X1 | Amendment No. 3 overrides the BAA; breach notice moves to 60 days after Lumina finishes investigating | Am. 3 §§4, 7; BAA §5.2; MSA §1.3 | **High**, read together |
| X2 | Exhibit C's narrow "Security Incident" definition is imported into every document, including the BAA | MSA §1.2; Ex. C §C.1; BAA §§1.8, 5.2 | **High**, read together |
| X3 | "Customer Data" is defined narrowly in the lowest-ranked document; family, device, usage and derived data are excluded | Data Agreement preamble; MSA §§1.2, 1.11 | **High**, read together |
| X4 | Lumina may de-identify children's data by its own methods and sell it; the BAA's silence lets this through | Data Agreement §4.2; MSA §§1.3, 1.11; BAA | **High**, read together |
| X5 | Offshore access is allowed by Exhibit C and forbidden by the BAA | Ex. C §C.9; BAA §§7.1, 7.2 | **High**, read together |
| X6 | Seven-year post-termination retention contradicts the BAA; there is no export, and destruction is at Lumina's option | Am. 2 §3; BAA §8.3; MSA Section 15 | **High**, read together |
| X7 | Cyber insurance is cut to $2M, which also cuts the BAA's requirement | Am. 1 §2; MSA §13.1; BAA §9.1 | **High**, read together |
| X8 | Auto-renewal in the pricing exhibit contradicts the term clause; no exit; renewal prices 12% higher | MSA §3.1 v. Ex. B §B.7; MSA §§5.3, 14.2 | **High**, read together |
| X9 | Lumina can terminate on 90 days' notice and keep prepaid fees; we cannot terminate for convenience | MSA §14.2; SOW §9.3; MSA Section 15 | **High**, read together |
| X10 | The cap is six months of fees (possibly $0 under annual billing) and covers BAA breaches; our indemnity may be uncapped | MSA §12.3; SOW §9.3; MSA §11.2 | **High**, read together |
| X11 | Deemed acceptance after five business days defeats the 180 acceptance tests | SOW §6.1 v. Appendix 2 | Medium, read together |
| X12 | The amendments amend an unsigned MSA "dated January 15, 2026" and carry backdated effective dates | Am. 1–3 preambles; MSA §1.3 | Medium, read together |
| B1 | The BAA lacks most HIPAA-required terms | BAA (whole) | **High** |
| B2 | Subcontractors at Lumina's discretion, with no flow-down | BAA §7.1 | **High** |
| B3 | The breach-notice clause needs discovery, cooperation and cost terms | BAA §5.2 | Medium |
| D1 | The data inventory is internally inconsistent, and its retention periods may destroy records we must keep | Data Agreement Schedule 1 | Medium |
| D2 | No pediatric protections (proxy access, adolescent confidentiality, tracking technology, COPPA) | Gap, all documents | Medium |
| C1 | Encryption is optional, and TLS 1.0 is allowed | Ex. C §C.12 | **High** |
| C2 | An audit only once every three years, and no SOC 2 or penetration-test results | Ex. C §C.15 | **High** |
| C3 | All 160 "controls" are the same placeholder sentence | Ex. C Annex C-1 | Medium |
| M1 | We indemnify Lumina, including for Lumina's negligence and for security incidents | MSA §11.2 | **High** |
| M2 | Lumina's indemnity covers U.S. IP claims only | MSA §11.1 | **High** |
| M3 | Fee escalator of at least 9% a year (a floor, not a cap) | MSA §5.3 | **High** |
| M4 | Termination for cause has a 30-day cure and no HIPAA or breach triggers | MSA §14.1 | Medium |
| M5 | The insurance clause is thin even before Amendment No. 1 | MSA §13.1 | Medium |
| M6 | Delaware law, San Mateo County venue, jury waiver | MSA §16.4 | Medium |
| M7 | Lumina may assign on a merger or sale without our consent | MSA §1.14 (repeated) | Medium |
| M8 | No grant of any right to use the Platform | MSA Section 10 | Medium |
| M9 | No warranties (performance, accessibility, exclusion screening, tracking) | MSA Section 8 | Medium |
| S1 | 99.0% availability, unlimited "emergency maintenance", and a 5% credit as the sole remedy | SOW App. 1 §SLA.3 | Medium |
| S2 | Requirements are placeholders; 117 of 180 are only "Should" or "Could" | SOW App. 2 §REQ.1 | Medium |
| S3 | Remote monitoring has no regulatory or safety terms | SOW; Ex. B; App. 2 | Medium |
| S4 | No accessibility (WCAG 2.1 AA) or language-access commitment | SOW App. 2; MSA Section 8 | Medium |
| M10 | Undefined terms and a missing Order Form; the signature block is buried in Exhibit B | MSA §§1, 3.1, 5.3; Ex. B §B.11 | Low |
| M11 | Confidentiality exclusions could be read to apply to PHI | MSA §1.12 (repeated) | Low |
| M12 | "All improvements" belong to Lumina | MSA §1.5 (repeated) | Low |
| M13 | We are responsible for the acts of all "authorized users", which would include families | MSA §1.1 (repeated) | Low |
| M14 | Records are kept for only three years (HIPAA documentation needs six) | MSA §1.4 (repeated) | Low |
| M15 | The "Taxes" section is empty | MSA Section 6 | Low |

---

## 4. Problems that appear only when the documents are read together

**How the documents are meant to fit together:**

| Rule | Source |
|---|---|
| "(1) the Business Associate Agreement, as to Protected Health Information; (2) this Agreement; (3) Exhibit C; (4) any Statement of Work; (5) the Data Agreement. Amendments modify only the documents and sections they expressly identify." | MSA §1.3 |
| Exhibit C's security definitions "govern for all purposes of this Agreement and its exhibits and addenda" | MSA §1.2 |
| "This Amendment controls over all prior documents between the parties, including the Agreement, its exhibits and any business associate agreement" | Am. 3 §7 |

The precedence clause looks protective because the BAA comes first. In practice it gives the BAA very little to protect:
- the BAA has almost no operative content (B1);
- MSA §1.2 rewrites the BAA's key definition without creating a "conflict" (X2);
- the Data Agreement's grant of data rights has nothing in the BAA to conflict with (X4);
- Amendment No. 3 would invert the order entirely (X1).

### X1. Amendment No. 3 would override the BAA and turn a five-business-day breach notice into an open-ended one. **High**

- **Where:** Am. 3 §4 (Incident notification, p. 2) and §7 (Precedence, p. 3). These interact with BAA §5.2 (p. 14), MSA §1.3 (p. 1), MSA §1.2 and Ex. C §C.1.
- **Current language:**

  > Notwithstanding anything to the contrary in the Agreement or in any exhibit, schedule, addendum or business associate agreement, Vendor shall notify Customer of any Security Incident within sixty (60) days after Vendor completes its investigation of the incident.

  Am. 3 §4.

  > This Amendment controls over all prior documents between the parties, including the Agreement, its exhibits and any business associate agreement, to the extent of any conflict.

  Am. 3 §7. Compare BAA §5.2: "without unreasonable delay and in no case later than five (5) business days after discovery".
- **Why it matters:**
  - **The clock has no fixed start.** The 60 days do not begin until Lumina "completes its investigation", and nothing sets a deadline for finishing it. Notice could come months after Lumina learns of an attack.
  - **It breaks HIPAA.** HIPAA requires a business associate to notify the covered entity without unreasonable delay and no later than 60 calendar days after *discovery* (45 C.F.R. 164.410(b)). The BAA must also require reporting of security incidents (164.314(a)(2)(i)(C)). Signing Amendment No. 3 would make our BAA non-compliant.
  - **We would miss our own deadlines.** Our 60-day clock to notify affected individuals runs from discovery. For most of our patients those notices go to parents or guardians, and we must also notify HHS and, for more than 500 residents of a state, the media (164.404–164.408). If Lumina acts as our agent, its discovery is treated as ours (164.404(a)(2)). Many state breach laws are shorter. Late notice from Lumina means we miss our deadlines and lose time families need, for example to freeze a child's credit.
  - **It inverts the precedence clause.** §7 turns MSA §1.3 upside down. Both §4 ("Notwithstanding anything to the contrary in the Agreement or in any exhibit, schedule, addendum or business associate agreement") and §7 name the BAA expressly. That meets §1.3's requirement that amendments "expressly identify" what they modify.
  - **It covers fewer incidents.** §4 applies only to "Security Incidents", which MSA §1.2 narrows to Exhibit C's definition (X2). The late notice therefore also covers fewer events.
- **Update: Lumina's counsel says Amendment No. 3 "doesn't touch the BAA".** That is true only in the narrow sense that Am. 3 rewrites no BAA wording. It still overrides the BAA:
  - **It names the BAA twice.** §4 and §7 each list "business associate agreement" separately from "the Agreement", a term Am. 3 defines as the MSA.
  - **An override doesn't need to edit the text it overrides.** BAA §5.2 would keep its words but lose to §4.
  - **BAA §5.2 is the only possible target.** It is the only incident-notice provision anywhere in the eight documents. Reading the BAA references out would leave them with no work to do. Courts prefer readings that give effect to every term (Restatement (Second) of Contracts §203(a)).
  - **MSA §1.3 doesn't rescue their reading.** Its "expressly identify" test is met because the BAA is named. Am. 3 §7 is also a later, more specific clause that overrides the MSA "to the extent of any conflict", which includes §1.3 itself.
  - **The BAA's own amendment formality would be satisfied.** The BAA requires only a signed writing ("Any amendment to this BAA must be in writing and signed by authorized representatives of both parties").
  - **We would have counter-arguments in a dispute, but that is no comfort.** They include the preamble, MSA §1.3, the "no true conflict" argument, construction against the drafter, and counsel's statement itself. We would be running them against text that names the BAA twice, in the middle of a breach.
  - **Even on Lumina's reading, Am. 3 is unacceptable.** §4 would still set an open-ended clock for anything Lumina treats as outside the BAA (e.g., Usage Data and Derived Data; X3). §7 would still override every other document.
  - **An email from counsel is not a signed amendment.** Keep it on file, but fix the documents.
  - **Rating and recommendation unchanged.** The full analysis and a suggested reply to Lumina's counsel are in `curveball_reply.md`.
- **Proposed change:**
  - Reject Amendment No. 3 in full.
  - Keep BAA §5.2's five-business-day outside date and strengthen it (B3).
  - Revise MSA §1.3 so the BAA governs as to all Customer Data and the more protective provision prevails. Nothing should amend the BAA unless it names the BAA section, states that it amends it, and is signed by our Chief Privacy Officer.
  - Use Lumina's statement as leverage. If Am. 3 is not meant to affect the BAA, withdrawing it costs Lumina nothing.
  - Fallback, only if Lumina insists on a notification amendment:
    - delete §7;
    - replace §4 with a clause applying BAA §5.2's timeline to all Security Incidents involving Customer Data;
    - add *Nothing in this Amendment amends, supersedes or takes precedence over the Business Associate Agreement*;
    - fix the backdated preamble (X12).

### X2. MSA §1.2 imports Exhibit C's narrow "Security Incident" definition into every document, including the BAA. **High**

- **Where:** MSA §1.2 (p. 1); Ex. C §C.1 (p. 1); BAA §1.8 (p. 3) and §5.2 (p. 14). The defined term is also used in MSA §11.2, MSA §12.3 and Am. 3 §4.
- **Current language:**

  > Capitalized terms relating to information security, including "Security Incident", "Customer Data" (as it relates to security) and "Encryption", have the meanings given in Exhibit C (Information Security Requirements), which govern for all purposes of this Agreement and its exhibits and addenda.

  MSA §1.2.

  > "Security Incident" means a successful unauthorized access to Customer Data that results in the disclosure of Customer Data to an unauthorized third party. Unsuccessful attempts, pings, port scans and similar events are not Security Incidents.

  Ex. C §C.1. By contrast, BAA §1.8 uses the HIPAA definition (45 C.F.R. 164.304): "the attempted or successful unauthorized access, use, disclosure, modification or destruction of information or interference with system operations in an information system".
- **Why it matters:**
  - **Read with MSA §1.2, the BAA's definition shrinks.** Read alone, the BAA looks compliant. With §1.2, its "Security Incident" means only a successful access that results in disclosure *to a third party*.
  - **Serious events would go unreported.** That definition excludes ransomware that encrypts or destroys data, tampering with records (an altered medication list or device reading), attacks that take the platform down, and snooping by Lumina's own staff. None of these would need to be reported under BAA §5.2.
  - **The precedence clause does not rescue the BAA.** MSA §1.3 favors the BAA only where documents "conflict". Lumina will say there is no conflict, because §1.2 simply supplies the meaning of the BAA's term. Exhibit C ranks below the MSA, yet §1.2 says its definitions "govern for all purposes".
  - **It breaks HIPAA.** The BAA must require reporting of security incidents as HIPAA defines them (164.314(a)(2)(i)(C)); a contract cannot narrow that.
  - **Two more definitions are broken.** §1.2 also says "Customer Data" and "Encryption" take Exhibit C's meanings, but Exhibit C defines neither:
    - "Customer Data" is left defined only in the Data Agreement (X3).
    - "Encryption" invites the argument that it means whatever §C.12 permits, i.e. TLS 1.0, with at-rest encryption optional (C1).
- **Proposed change:**
  - Replace MSA §1.2 so that the HIPAA and BAA definitions apply everywhere, with one broad "Customer Data" definition.
  - Replace Ex. C §C.1 with the HIPAA definition, plus the standard convention that the clause itself is notice of routine unsuccessful attempts (pings and port scans).
  - Add to BAA §1.8 that its definition controls notwithstanding MSA §1.2 and Ex. C §C.1.

### X3. "Customer Data" is defined narrowly in the lowest-ranked document, leaving out family-entered, device, usage and derived data. **High**

- **Where:**
  - Data Agreement, preamble "Definitions for this Data Agreement" paragraph (before Section 1).
  - MSA §1.2, which points to Exhibit C, but Exhibit C has no definition.
  - The ownership sentence, first at MSA §1.11 (44 instances in all).
  - Exhibit C, throughout.
  - BAA §8.3.
- **Current language:**

  > Definitions for this Data Agreement: "Customer Data" means Protected Health Information and other data that Customer submits to the Platform, but excludes Usage Data and Derived Data. "Derived Data" means data created by Vendor from Customer Data, including de-identified and aggregated data.

  "Usage Data" is not defined anywhere.
- **Why it matters:**
  - **Family and device data are not "Customer Data".** Only data "that Customer submits" is covered. On a patient-engagement platform, much of the data comes from patients, parents and home devices. In the Data Agreement's own Schedule 1, **69 of 140 rows** list the source as "Family entry" or "Device". Those messages, intake answers and device readings fall outside:
    - the ownership sentence ("Customer retains all right, title and interest in Customer Data");
    - Exhibit C's security commitments and its Security Incident definition;
    - the use limits.

    HIPAA still treats this data as PHI in Lumina's hands, but the contract's protections would not attach to it.
  - **"Usage Data" is undefined and excluded.** On an authenticated patient portal, usage data (IP addresses, device IDs, log-in times, which clinic's pages a family visits) identifies individuals and is typically PHI. IP addresses are one of the 18 identifiers that must be removed for Safe Harbor de-identification (45 C.F.R. 164.514(b)(2)(i)(O)). Schedule 1 itself lists IP addresses and portal log-ins.
  - **"Derived Data" escapes the use restrictions.** It includes "aggregated" data, and aggregation is not de-identification. Because Derived Data falls outside Customer Data, Lumina takes it free of our ownership and the use restrictions (X4).
  - **This definition governs by default.** MSA §1.3 ranks the Data Agreement last, but no higher-ranked document defines "Customer Data".
- **Proposed change:**
  - Adopt one definition in MSA §1.2 covering everything submitted to, collected by or generated by the Platform, from us, our workforce, patients, parents and guardians, devices and the EHR. It should include metadata and derived data.
  - Define "Usage Data" narrowly, as non-identifying operational metrics used only to run the Platform.
  - Delete "Derived Data".

### X4. Lumina may de-identify children's data by its own methods and sell it, and the BAA's silence lets this through. **High**

- **Where:**
  - Data Agreement §4.2.
  - The MSA ownership sentence, first at §1.11 and repeated across 41 MSA sections. It allows uses "as otherwise expressly permitted in this Agreement".
  - MSA §1.3.
  - The BAA, which has no permitted-use or prohibited-use terms.
  - The "Derived Data" definition.
  - The "all improvements" sentence, first at MSA §1.5.
  - Am. 2 §3.
- **Current language:**

  > Vendor may de-identify Customer Data using methods that Vendor determines in its reasonable judgment are appropriate, and may use, disclose, license and sell de-identified data for any purpose, including the development and commercialization of Vendor products and services, during and after the term.

  Data Agreement §4.2.
- **Why it matters:**
  - **The de-identification standard is not HIPAA's.** HIPAA recognizes only two methods: expert determination, or removal of the 18 Safe Harbor identifiers (45 C.F.R. 164.514(b)). Lumina's standard, "methods that Vendor determines in its reasonable judgment are appropriate", meets neither. Data that is not properly de-identified is still PHI. Selling it would be a prohibited sale of PHI (164.502(a)(5)(ii)) and a reportable breach, and we would answer to OCR and to families for it.
  - **The documents together authorize what each appears to forbid.** A business associate may de-identify only if its BAA permits it (164.502(d), 164.504(e)(2)(i)). MSA §1.3 lets the BAA win a conflict, but this BAA says nothing about permitted uses, so §4.2 has nothing to conflict with. The MSA ownership sentence then expressly allows uses "as otherwise expressly permitted", which is exactly what §4.2 is.
  - **Children's data is unusually re-identifiable.** Rare diagnoses, small patient populations and linked family data (guardian names, addresses and photos, all in Schedule 1) make re-identification easier. "Aggregated" data from a single children's hospital can identify a child.
  - **The scope is unlimited.** A licence for "any purpose ... commercialization ... during and after the term" covers training AI models on our patients' data and selling data sets about children's health. Even where lawful, that breaks faith with families and creates obvious reputational risk.
  - **Other terms make the right durable.** Amendment No. 2 §3 adds seven years of post-termination retention for "analytics, product improvement and benchmarking", and the boilerplate gives Lumina "all improvements". Together they give Lumina a lasting commercial right in children's data.
- **Proposed change:**
  - Delete §4.2 and replace it with a prohibition: no de-identification, aggregation, model training, sale or licensing without a separate written agreement signed by our Chief Privacy Officer. Any approved de-identification must use expert determination, and re-identification is prohibited.
  - Delete "as otherwise expressly permitted" from the MSA ownership sentence.
  - Add BAA permitted-use and prohibited-use clauses (B1) that prevail over every other document.
  - Clarify that "improvements" exclude Customer Data.

### X5. Exhibit C allows offshore access that the BAA forbids. **High**

- **Where:** Ex. C §C.9 (p. 4) v. BAA §7.2 (p. 20). Related: BAA §7.1 and MSA §1.3.
- **Current language:**

  > Vendor and its affiliates and subprocessors may store, process and access Customer Data from any country in which Vendor or its affiliates operate, including for follow-the-sun support.

  Ex. C §C.9.

  > Business Associate shall store, process and access Protected Health Information only within the United States, and shall not permit access to Protected Health Information from outside the United States.

  BAA §7.2.
- **Why it matters:**
  - **The precedence clause fixes the conflict for PHI only.** The two clauses conflict directly, but MSA §1.3 favors the BAA only "as to Protected Health Information". Offshore storage and support access stay permitted for anything Lumina treats as non-PHI: Usage Data, Derived Data and any data the hospital did not itself submit (X3). Lumina may also argue that viewing data for support is not "storing" or "processing" it.
  - **Offshore access to children's health data is risky in itself.** It complicates breach investigation and enforcement, and it exposes the data to foreign legal process.
  - **It may breach state law.** Some states now require electronic health records, including those held by cloud vendors, to be physically stored in the U.S. (e.g., Texas S.B. 1188, effective January 1, 2026). We should confirm our own state's rule.
  - **No one approves the offshore subcontractors.** BAA §7.1 lets Lumina engage subcontractors "at its discretion", so the offshore affiliates and subprocessors in §C.9 need no approval (B2).
- **Proposed change:**
  - Replace §C.9 with a U.S.-only rule for all Customer Data, covering backups and any remote, read-only or support access, by U.S.-based personnel.
  - Extend BAA §7.2 to all Customer Data and to subcontractors, and state that it prevails over §C.9.

### X6. After termination, Lumina could keep our data for seven years for its own purposes, or destroy our only copy. **High**

- **Where:** Am. 2 §3 (p. 2); BAA §8.3 (p. 23); Data Agreement §4.2 ("during and after the term"); MSA Section 15 (§§15.1–15.12, all boilerplate); MSA §1.3 (last sentence).
- **Current language:**

  > Following termination or expiration of the Agreement, Vendor may retain Customer Data for up to seven (7) years for analytics, product improvement and benchmarking, after which Vendor will delete it in accordance with its standard practices.

  Am. 2 §3.

  > Within thirty (30) days after termination of the Agreement, Business Associate shall return to Covered Entity or destroy all Protected Health Information, retain no copies, and certify the destruction in writing.

  BAA §8.3.
- **Why it matters:**
  - **Amendment No. 2 contradicts the BAA and HIPAA.** HIPAA lets a business associate keep PHI after termination only where return or destruction is infeasible, and then only for the purposes that make it infeasible (164.504(e)(2)(ii)(J)). Lumina's own analytics, product improvement and benchmarking are not permissible purposes.
  - **Its reach is uncertain.** Amendment No. 2 does not identify the section it amends, so under MSA §1.3 its effect is open to dispute. Lumina would at least argue that it covers non-PHI "Customer Data".
  - **It extends breach exposure.** Seven more years of retention means seven more years of breach exposure for data about children and their families. Deletion would then follow Lumina's undisclosed "standard practices", with no certification.
  - **Conversely, we could lose records we must keep.** BAA §8.3 lets Lumina choose to "return ... or destroy" within 30 days, and MSA Section 15 provides no data export, transition period or continuity. Secure messages, intake forms and consents may form part of our legal medical record, which for minors must typically be kept until well past the age of majority. If Lumina terminates (MSA §14.2; X9) and chooses destruction, we could lose those records.
- **Proposed change:**
  - Reject Amendment No. 2.
  - Add MSA §15.13: up to a six-month transition period, a full export in a standard format at no charge, and no deletion until we confirm the export.
  - Revise BAA §8.3:
    - export first, then destruction, including backups, to NIST SP 800-88 standards with an officer's certificate;
    - a HIPAA infeasibility clause;
    - a statement that no other document may permit retention.

### X7. Amendment No. 1 cuts cyber insurance from $10 million to $2 million and quietly lowers the BAA's requirement too. **High**

- **Where:** Am. 1 §2 (p. 1); MSA §13.1 (p. 50); BAA §9.1 (p. 25); MSA §12.3.
- **Current language:**

  > Section 13.1 of the Agreement is amended so that the cyber liability and privacy insurance limit is two million dollars ($2,000,000) per claim and in the aggregate. All other insurance requirements are unchanged.

  Am. 1 §2.

  > Business Associate shall maintain the cyber liability and privacy insurance required by Section 13.1 of the Agreement throughout the term and for three (3) years after.

  BAA §9.1.
- **Why it matters:**
  - **The BAA cut is hidden.** BAA §9.1 has no figure of its own; it borrows MSA §13.1. Amending the MSA therefore lowers the BAA's insurance requirement without touching the BAA, which is easy to miss.
  - **$2 million is far too low.** It is a fraction of the cost of a typical healthcare breach. IBM's 2025 *Cost of a Data Breach* report put the average at $7.42 million, the highest of any industry. A breach of a pediatric engagement platform means:
    - notifying every affected family, plus call-center support;
    - identity protection designed for minors;
    - forensic investigation;
    - OCR and state attorney-general inquiries;
    - likely class claims.
  - **Insurance is our practical recovery source.** If Lumina cannot pay, insurance is what we can actually collect. Combined with the six-month cap (X10), we would recover little either way.
- **Proposed change:**
  - Reject Amendment No. 1.
  - Keep $10 million. Risk Management should consider a higher limit based on record volume.
  - State the limit expressly in BAA §9.1, so that no MSA amendment can reduce it.
  - Strengthen MSA §13.1 (M5).

### X8. Auto-renewal in the pricing exhibit contradicts the term clause, and combines with no exit and a 9%-minimum escalator. **High**

- **Where:** MSA §3.1 (p. 10) v. Ex. B §B.7 (p. 78) and the pricing table (p. 78, in §B.6). Related: MSA §14.2, MSA §5.3 and SOW §9.3.
- **Current language:**

  > The initial term is three (3) years from the Effective Date. The Agreement may be renewed only by mutual written agreement of the parties signed before the end of the then-current term.

  MSA §3.1.

  > This Agreement renews automatically for successive three (3) year terms unless either party gives written notice of non-renewal at least one hundred eighty (180) days before the end of the then-current term. Fees for each renewal term are set out in the renewal pricing table above.

  Ex. B §B.7. MSA §14.2 adds: "Customer may not terminate for convenience during the initial term or any renewal term."
- **Why it matters:**
  - **Nothing resolves the conflict.** The MSA body and its own pricing exhibit say opposite things, and MSA §1.3 does not rank the MSA against its own exhibits. Lumina will argue that the specific renewal clause controls.
  - **One missed date costs three more years.** The non-renewal notice falls due 180 days before expiry, two and a half years into the term. If we miss it, we are locked in for another three years:
    - with no convenience exit (§14.2);
    - with non-refundable fees (SOW §9.3);
    - at renewal prices 12% above Year 1 on every module: $929,600 a year instead of $830,000, about $2.79 million for the renewal term before any escalator.
  - **The escalator may apply on top.** It is unclear whether MSA §5.3's increases of at least 9% (M3) also apply on top of the renewal table. If they do, the renewal term costs about $3.05 million (Appendix C).
- **Proposed change:**
  - Delete §B.7 and the renewal-fee column.
  - Keep §3.1 with no automatic renewal, adding one-year renewal options at our election at then-current fees under a capped escalator.
  - Require Lumina to send a written reminder 120 days before each expiry.

### X9. Lumina can walk away on 90 days' notice and keep a year's prepaid fees; we cannot leave at all. **High**

- **Where:** MSA §14.2 (p. 55); SOW §9.3; MSA §14.1; MSA Section 15 (no transition terms); BAA §8.3.
- **Current language:**

  > Vendor may terminate this Agreement or any Statement of Work for convenience on ninety (90) days' written notice. Customer may not terminate for convenience during the initial term or any renewal term.

  MSA §14.2.

  > Subscription fees are invoiced annually in advance and are non-refundable, including upon any termination of the Agreement or this Statement of Work for any reason.

  SOW §9.3.
- **Why it matters:**
  - **Lumina can bill, leave and keep the money.** Read together, these clauses let Lumina invoice a year in advance ($830,000 in Year 1, more later), terminate for convenience 90 days later, and keep the rest.
  - **We pay even when Lumina is in breach.** "For any reason" also covers our termination for Lumina's material breach under §14.1, so we would pay for services Lumina failed to provide.
  - **We have no exit of our own.** We cannot leave even if the platform fails families or our needs change, for example on an EHR migration.
  - **A forced exit could disrupt care.** If Lumina leaves on 90 days' notice, there is no transition assistance (Section 15 is empty), and BAA §8.3 allows destruction 30 days later. That could interrupt messaging, scheduling and remote monitoring for medically complex children mid-treatment.
- **Proposed change:**
  - Delete Lumina's termination for convenience. Fallback: at least 12 months' notice, not effective before the end of the initial term, with a refund and transition assistance.
  - Give us termination for convenience on 90 days' notice.
  - Revise SOW §9.3 to refund prepaid fees on any termination other than for our uncured breach.
  - Add MSA §15.13.

### X10. The liability cap is six months of fees (possibly $0 under annual billing) and covers BAA breaches, while our indemnity may be uncapped. **High**

- **Where:** MSA §12.3 (p. 48); SOW §9.3; MSA §11.2; Am. 1 §2.
- **Current language:**

  > Except for Customer's payment obligations, each party's aggregate liability arising out of or relating to this Agreement shall not exceed the fees paid or payable by Customer in the six (6) months before the event giving rise to the claim. This limitation applies to all claims, including claims arising from Security Incidents, breaches of the Business Associate Agreement or breaches of confidentiality.

  MSA §12.3.
- **Why it matters:**
  - **The cap is far below breach costs.** At Year 1 pricing, six months of fees is about $415,000, a fraction of the average healthcare breach ($7.42 million). The cap expressly covers Security Incidents and BAA breaches, so we would bear nearly all the cost of a breach Lumina causes.
  - **Annual billing could make the cap $0.** Under SOW §9.3, "fees paid or payable ... in the six (6) months before the event" is either a full year's fees or nothing, depending on when in the contract year the incident happens. For an incident in the second half of a contract year, Lumina can argue the cap is $0.
  - **Our exposure may be uncapped while Lumina's is capped.** The only carve-out is "Customer's payment obligations". Lumina may argue that our indemnity payments under §11.2 are payment obligations.
  - **Lumina's only indemnity is capped too.** The cap also limits Lumina's IP indemnity (§11.1).
  - **Breach-response costs are at risk.** Nothing says they are direct damages, which invites an argument that they are excluded.
- **Proposed change:**
  - A general cap at the greater of 24 months of fees and $[2M].
  - A separate data-protection cap at the greater of $[10M] and [5×] annual fees.
  - Uncapped:
    - Lumina's indemnities;
    - gross negligence, willful misconduct and fraud;
    - misuse or sale of data;
    - bodily injury.
  - Breach-response costs, regulatory fines and settlements count as direct damages.

### X11. Deemed acceptance after five business days defeats the SOW's 180 acceptance tests. **Medium**

- **Where:** SOW §6.1 v. SOW Appendix 2, §REQ.1 (R-001 to R-180).
- **Current language:**

  > Each Deliverable is deemed accepted five (5) business days after Vendor delivers it, whether or not Customer has completed testing, unless Customer delivers a written rejection identifying a material nonconformity within that period.

  SOW §6.1.
- **Why it matters:**
  - **The tests cannot be run in time.** Appendix 2 makes passing test scripts T-001 to T-180 "in the Customer test environment" the acceptance test for every requirement. That cannot be done in five business days.
  - **Deemed acceptance makes the tests meaningless.** Acceptance applies "whether or not Customer has completed testing".
  - **Defects could go live with children's data.** Errors in proxy access, adolescent confidentiality, message routing or medication data would reach production.
  - **"Deliverable" is undefined.**
- **Proposed change:**
  - A 30-day test period, with acceptance only by written sign-off.
  - Redelivery within ten business days, followed by a fresh test period.
  - Termination and a refund after a second failure.

### X12. The amendments amend an agreement that does not exist yet, with backdated effective dates. **Medium**

- **Where:** preambles of Am. 1, Am. 2 and Am. 3 (p. 1 of each); the MSA, which is undated and defines no Effective Date; MSA §1.3.
- **Current language:**

  > This Amendment No. 1 (the "Amendment") amends the Master Services Agreement between the parties dated January 15, 2026 (the "Agreement"). Effective date of this Amendment: March 2, 2026.

  Am. 2 and Am. 3 are identical except for their effective dates (June 1, 2026 and September 14, 2026).
- **Why it matters:**
  - **There is no signed MSA to amend.** The MSA we were sent is an unsigned draft, with no date and no defined Effective Date. Signing the amendments would:
    - recite that an MSA dated January 15, 2026 exists, inviting an argument that an earlier version governs or that terms applied retroactively;
    - make each amendment effective before it was signed;
    - set up a fight over which documents are "prior" under Am. 3 §7 if everything is signed on the same day.
  - **Amendment No. 2's effect is uncertain.** Its §3 identifies no section, so under MSA §1.3 its effect is open to dispute.
  - **The pattern is a red flag.** Three amendments presented alongside unsigned base documents, each stripping out a protection, warrant a careful comparison of the final execution set against these drafts.
- **Proposed change:**
  - Decline all three amendments, and fold anything we agree into the base documents.
  - Use a single Effective Date, the date of last signature, with no retroactive effect.
  - *Internal action:* ask Procurement and the project sponsor to confirm that no department signed anything with Lumina on or around January 15, 2026, such as a pilot, evaluation or order form.

---

## 5. Document-specific issues

### 5.1 Business Associate Agreement

#### B1. The BAA lacks most of the terms HIPAA requires. **High**

- **Where:** the whole BAA.
  - The only operative provisions are §1.8, §5.2, §7.1, §7.2, §8.3 and §9.1.
  - Sections 2, 3, 4, 6 and 10 are entirely general boilerplate; Section 11 is boilerplate plus the signature block.
  - The BAA never mentions the Secretary, accounting of disclosures, minimum necessary or safeguards.
- **Why it matters:**
  - **Most required terms are missing.** 45 C.F.R. 164.504(e)(2) and 164.314(a)(2) require a BAA to cover the points below. This BAA covers only return or destruction, plus a partial reporting obligation:
    - permitted and required uses, with all other uses prohibited;
    - appropriate safeguards and Security Rule compliance;
    - reporting of *any* use or disclosure the BAA does not provide for (this BAA covers only Breaches and Security Incidents);
    - subcontractor flow-down;
    - access (164.524), amendment (164.526) and accounting (164.528);
    - Privacy Rule compliance where the vendor performs our obligations;
    - HHS access to books and records;
    - return or destruction of PHI;
    - a covered-entity right to terminate for a material violation.
  - **Sharing PHI under this BAA would itself breach HIPAA.** Giving a vendor PHI without a compliant BAA is a HIPAA violation by the hospital, and OCR has repeatedly taken enforcement action on that basis.
  - **Pediatric requests need special handling.** Access and amendment requests usually come from parents or guardians acting as personal representatives (164.502(g)). State law limits that role where a minor can consent to their own care, so Lumina must follow our determinations and our deadlines.
- **Proposed change:** substitute our standard BAA, or add the missing terms (each is a row in the spreadsheet):
  - definitions (new §1.12);
  - permitted uses and minimum necessary (§2.10);
  - prohibited uses: no de-identification, aggregation, model training, sale or marketing without written approval (§2.11);
  - safeguards and Security Rule compliance (§3.9);
  - individual rights, including personal representatives and minors (§4.10);
  - reporting of non-permitted uses, folded into a revised §5.2;
  - HHS access to books and records (§6.9);
  - termination for a material violation (§8.9).

#### B2. BAA §7.1 lets Lumina use any subcontractor, with no flow-down. **High**

- **Where:** BAA §7.1 (p. 20), with Ex. C §C.9 ("affiliates and subprocessors").
- **Current language:**

  > Business Associate may engage subcontractors at its discretion to perform any of its obligations under this BAA and the Agreement.
- **Why it matters:**
  - **It fails HIPAA's flow-down requirement.** HIPAA requires the business associate to ensure that subcontractors handling PHI agree in writing to the same restrictions (164.502(e)(1)(ii), 164.504(e)(2)(ii)(D), 164.308(b)(2)). §7.1 does not.
  - **We get no visibility or recourse.** §7.1 gives us no list, no notice and no right to object, and it does not say that Lumina remains liable for its subcontractors.
  - **Each subcontractor is a breach point.** Cloud platforms rely on hosting, SMS and email, analytics and support subcontractors. Each one is a potential breach point for children's data, and under §C.9 they may be offshore.
- **Proposed change:**
  - HIPAA flow-down, including the U.S.-only rule.
  - A current subcontractor list with locations.
  - 30 days' notice of any new subcontractor, with a right to object. If the objection is not resolved, we may terminate without penalty and with a refund.
  - Lumina remains fully liable for its subcontractors.

#### B3. BAA §5.2: keep the five-business-day deadline, but add the rest of an incident-response framework. **Medium**

- **Where:** BAA §5.2 (p. 14), together with MSA §11.2 and §12.3.
- **Current language:**

  > Business Associate shall notify Covered Entity of any Breach of Unsecured Protected Health Information, and of any Security Incident, without unreasonable delay and in no case later than five (5) business days after discovery, and shall provide the information required by 45 C.F.R. 164.410 as it becomes available.
- **Why it matters:**
  - **It is the best provision in the set, but incomplete.** It must survive Amendment No. 3 (X1), but it:
    - does not define "discovery" (164.410(a)(2));
    - does not cover other non-permitted uses or disclosures;
    - does not require mitigation, evidence preservation or cooperation;
    - does not confirm that we control notifications to families and regulators;
    - does not allocate costs, while MSA §11.2 puts Security Incident costs on us.
  - **Children's identity data needs special remediation.** Names, dates of birth, addresses and insurance IDs are prized for fraud because misuse can go unnoticed until the child is an adult.
- **Proposed change:**
  - Initial notice within [48 hours]. The full 164.410 detail follows within five business days, with updates as they become available.
  - A HIPAA definition of discovery.
  - Duties to mitigate, preserve evidence and cooperate.
  - We control all notifications.
  - Lumina reimburses breach-response costs it causes, including identity protection suitable for minors.
  - Fallback: keep five business days for the initial notice.

### 5.2 Data Use and Processing Agreement

The definitions problem and §4.2 are covered under X3 and X4.

#### D1. The Schedule 1 data inventory is internally inconsistent, and its retention periods could destroy records we must keep. **Medium**

- **Where:** Data Agreement Schedule 1, §INV.1, data inventory table (rows 1–140).
- **Current language (examples):**
  - "consent record (2) | Financial | Family entry | Yes | Life of account"
  - "IP address (4) | Clinical | EHR interface | Possibly | 90 days"
  - "medication (11) | Financial | EHR interface | Yes | 7 years"

  The same elements recur with conflicting entries:
  - "Consent record" appears in 11 rows, classified as Financial, Clinical, Technical and Demographic, with 90-day retention in 8 of them.
  - "Diagnosis code" has 90-day retention in 4 of its 5 rows.
  - "Photo" has 90-day retention in 8 of its 13 rows.
  - IP address and language are marked only "Possibly" PHI.
- **Why it matters:**
  - **The inventory drives other obligations.** It determines security classification, retention and the scope of any breach. This one is unreliable.
  - **Short retention could destroy records we must keep.** If the Platform holds the only copy, deleting consent records, intake forms or clinical messages after 90 days could breach our obligations:
    - HIPAA's six-year retention for authorizations and other required documentation (164.530(j));
    - state medical-record retention rules, which for minors usually run until years after the age of majority.
  - **"Possibly" PHI invites under-protection.** IP addresses linked to portal users are PHI (164.514(b)(2)(i)(O)).
- **Proposed change:** replace the schedule with a validated inventory built with our Privacy Office and Health Information Management, in which:
  - every element relating to a patient or family is classified as PHI;
  - retention follows our written schedule;
  - Lumina deletes data only on our instruction;
  - designated-record-set and legal-medical-record items are kept for the term and returned to us.

#### D2. No pediatric-specific protections anywhere in the set. **Medium (gap)**

- **Where:** none of the eight documents. The words "minor", "parent", "adolescent" and "proxy" do not appear; the only pediatric references are "families" in SOW Appendix 2 and "guardian name" in Schedule 1.
- **Why it matters:** a pediatric engagement platform has to handle all of the following, and none is addressed:
  - **Proxy access for parents and guardians.** Access must change with age: adolescent confidentiality at the ages set by state law and our policy, and the end of parental access at 18.
  - **Services minors can consent to themselves.** Under state law these include reproductive, mental-health and substance-use care. For these services the parent generally is *not* the personal representative (164.502(g)(3)).
  - **Custody and protective orders** that restrict a parent's access.
  - **Third-party tracking technologies.** These should be barred from patient-facing pages. OCR treats tracking technologies on authenticated patient portals as having access to PHI.
  - **COPPA.** If any feature is directed to children under 13, COPPA may apply to Lumina as operator.

  Misconfigured proxy access is a well-known pediatric privacy risk; a typical example is a parent seeing a teenager's confidential visit.
- **Proposed change:**
  - Add a new Data Agreement §4.10 covering:
    - proxy and adolescent access configured to our policies;
    - no marketing or profiling;
    - no tracking technologies without our approval;
    - COPPA and state children's-privacy compliance where applicable;
    - identity protection suitable for minors after a breach.
  - Add matching "Must" requirements to SOW Appendix 2 (S2).

### 5.3 Exhibit C: Information Security Requirements

#### C1. Encryption is optional, and obsolete TLS 1.0 is allowed. **High**

- **Where:** Ex. C §C.12 (p. 4), together with MSA §1.2.
- **Current language:**

  > Vendor encrypts Customer Data where commercially reasonable. Data in transit is protected using TLS version 1.0 or higher. Encryption of data at rest is applied at Vendor's discretion.
- **Why it matters:**
  - **TLS 1.0 and 1.1 are obsolete.** The IETF formally deprecated them in 2021 (RFC 8996), and NIST SP 800-52 Rev. 2 calls for TLS 1.2 or higher.
  - **There is no enforceable commitment.** Lumina encrypts only "where commercially reasonable", and at-rest encryption is "at Vendor's discretion", so encryption is left to Lumina's choice.
  - **Unencrypted data turns any theft into a reportable breach.** Under HHS breach guidance, only PHI encrypted consistently with NIST standards is "secured". If unencrypted data is stolen or accessed, every child in the data set is part of a reportable breach.
  - **Regulators are moving toward mandatory encryption.** HHS's January 2025 proposed Security Rule update would make encryption at rest and in transit, and multi-factor authentication, mandatory. Final action is now projected for 2027, and we should require both now.
  - **The weak standard spreads.** Through MSA §1.2, §C.12 also becomes the meaning of "Encryption" throughout the contract.
- **Proposed change:**
  - TLS 1.2 or higher (1.3 preferred) under NIST SP 800-52 Rev. 2, with deprecated protocols disabled.
  - AES-256 at rest under NIST SP 800-111, covering backups and logs.
  - FIPS-validated cryptographic modules and NIST SP 800-57 key management.
  - Mandatory MFA for administrative, remote and workforce access, and MFA offered to families.

#### C2. An audit only once every three years, at our own cost, and no SOC 2 report or penetration-test results. **High**

- **Where:** Ex. C §C.15 (p. 5).
- **Current language:**

  > Customer may audit Vendor's security controls no more than once every three (3) years, at Customer's expense, on ninety (90) days' written notice. Vendor will not provide penetration test reports or the results of third-party assessments.
- **Why it matters:**
  - **We could not verify the platform's security**, either at onboarding or after an incident.
  - **We need that evidence for compliance:**
    - our own Security Rule risk analysis (164.308(a)(1)(ii)(A));
    - OCR inquiries;
    - our cyber insurer's questionnaires;
    - demonstrating *recognized security practices*, which OCR must consider when setting penalties (HITECH Act, as amended by Pub. L. 116-321).
  - **Lumina's position is out of market.** Software-as-a-service vendors routinely share SOC 2 Type II or HITRUST reports and penetration-test summaries under NDA.
- **Proposed change:**
  - An annual SOC 2 Type II report or HITRUST r2 certification.
  - An annual penetration-test executive summary, with the remediation status of findings.
  - Security questionnaires on request.
  - An annual audit on 30 days' notice, plus audits on 5 business days' notice after an incident or regulatory inquiry.
  - Lumina pays if an audit finds material non-compliance.

#### C3. All 160 "controls" in Annex C-1 are the same placeholder sentence. **Medium**

- **Where:** Ex. C Annex C-1, §CTL.1 (control table CTL-001 to CTL-160, pp. 21–26).
- **Current language:** every row reads "[Domain] control [N]: Vendor maintains documented procedures and reviews them at least annually." For example: "Backup control 1: Vendor maintains documented procedures and reviews them at least annually." The only evidence required is "Policy", "Screenshot", "Report" or "Interview".
- **Why it matters:**
  - **No control sets a measurable standard.** None of them requires:
    - MFA;
    - log retention;
    - deadlines for fixing vulnerabilities;
    - backup frequency, or recovery time and recovery point objectives;
    - background checks for staff with access to children's data or our premises;
    - secure software development;
    - data segregation.
  - **The evidence cannot prove a control works.** An interview or a screenshot does not show that a control actually operates.
- **Proposed change:** replace the annex with measurable controls mapped to the HIPAA Security Rule and NIST CSF 2.0 (or HITRUST), supported by independent evidence (see the spreadsheet row).

### 5.4 Master Services Agreement

#### M1. We would indemnify Lumina, including for Lumina's own negligence and for security incidents. **High**

- **Where:** MSA §11.2 (p. 43), together with §12.3.
- **Current language:**

  > Customer shall defend, indemnify and hold harmless Vendor and its affiliates from any and all claims, losses and expenses arising out of or relating to Customer Data, Customer's use of the Services, or any Security Incident involving Customer Data, including claims arising from the negligence of Vendor.
- **Why it matters:**
  - **We would pay for Lumina's breaches.** If Lumina is breached through its own negligence and families sue, we would pay Lumina's defense costs and losses.
  - **It may cover Lumina's own costs too.** Because the clause is not limited to third-party claims, Lumina may argue we owe its own costs as well.
  - **It may be uncapped (X10).**
  - **It reverses market practice.** The normal allocation for a business associate runs the other way.
  - **It may be impermissible or uninsured.** Depending on our corporate status, such an indemnity may be impermissible or need board approval. Contractually assumed liability is often excluded from our own insurance.
- **Proposed change:**
  - Limit our indemnity to third-party claims arising from our provision of data in violation of law.
  - Exclude Lumina's fault and all Security Incidents.
  - Make it subject to the general cap, and apply it only to the extent permitted by law.

#### M2. Lumina's indemnity covers U.S. IP claims only. **High**

- **Where:** MSA §11.1 (p. 43).
- **Current language:**

  > Lumina Health Cloud, Inc. shall defend and indemnify Customer against third-party claims that the Platform, as provided by Vendor, infringes a United States patent, copyright or trademark.
- **Why it matters:** the indemnity leaves out every risk that matters on this deal:
  - data breaches;
  - BAA violations;
  - regulatory actions;
  - privacy class actions;
  - bodily injury (relevant to remote monitoring);
  - Lumina's negligence;
  - trade-secret claims.
- **Proposed change:** a broad indemnity covering:
  - IP infringement, including trade secrets;
  - Security Incidents and Breaches;
  - breaches of the BAA, the Data Agreement or Exhibit C;
  - violations of law;
  - negligence and willful misconduct;
  - bodily injury.

  Add reimbursement of breach-response costs, including identity protection suitable for minors.

#### M3. A fee escalator of at least 9% a year: a floor, not a cap. **High**

- **Where:** MSA §5.3 (p. 20), together with the Exhibit B pricing table.
- **Current language:**

  > Beginning on the first anniversary of the Effective Date, Vendor may increase fees once per contract year by the greater of nine percent (9%) or the percentage increase in the Consumer Price Index for All Urban Consumers.
- **Why it matters:**
  - **The increase is guaranteed and unlimited.** "The greater of" guarantees at least 9% every year, and more if CPI is higher.
  - **The extra cost is material.** On Year 1 fees of $830,000, the minimum is $904,700 in Year 2 and $986,123 in Year 3. That is at least $230,823 more than flat pricing over the initial term.
  - **No notice is required**, which makes budgeting harder.
  - **It may stack on the renewal table (X8).**
- **Proposed change:**
  - Fees fixed for the initial term.
  - After that, increases capped at the lesser of 3% and CPI-U, on 90 days' notice.

#### M4. Termination for cause has a 30-day cure period and no HIPAA or breach triggers. **Medium**

- **Where:** MSA §14.1 (p. 54). The BAA has no termination clause.
- **Current language:**

  > Either party may terminate this Agreement if the other party materially breaches it and fails to cure the breach within thirty (30) days after written notice.
- **Why it matters:**
  - **HIPAA requires a termination right.** The BAA must let us terminate for a material violation (164.504(e)(2)(iii)), and we must act on a known pattern of non-compliance (164.504(e)(1)(ii)).
  - **Some breaches cannot be cured.** An unauthorized sale of data is one example.
  - **Lumina could cut families off over a billing dispute.** It could terminate on 30 days' notice over a disputed invoice, interrupting families' access to care teams.
- **Proposed change:**
  - Immediate termination rights for us on any of the following:
    - a material breach of the BAA, the Data Agreement or Exhibit C;
    - a Breach attributable to Lumina;
    - chronic SLA failure;
    - a change of control;
    - insolvency or exclusion from federal health care programs.
  - Lumina may terminate for non-payment only for undisputed amounts more than 60 days late, and may not suspend service during a good-faith dispute.
  - A refund of prepaid fees and transition assistance.

#### M5. The insurance clause is thin even before Amendment No. 1. **Medium**

- **Where:** MSA §13.1 (p. 50).
- **Current language:**

  > Vendor shall maintain, at its own expense: commercial general liability insurance of at least $2 million per occurrence; professional liability insurance of at least $5 million; and cyber liability and privacy insurance of at least $10 million per claim and in the aggregate, naming Customer as an additional insured where available.
- **Why it matters:** the clause sets limits but almost nothing else. It has no:
  - insurer rating;
  - technology E&O wording;
  - specified coverages (breach response, regulatory, subcontractors);
  - primary or non-contributory status;
  - tail coverage, except for cyber through BAA §9.1;
  - certificates;
  - notice of cancellation.

  "Where available" makes even additional-insured status optional.
- **Proposed change:** keep the $10 million cyber limit and add the terms above (see the spreadsheet row). Risk Management should confirm the limits.

#### M6. Delaware law, exclusive San Mateo County courts and a jury waiver. **Medium**

- **Where:** MSA §16.4 (p. 64).
- **Current language:**

  > This Agreement is governed by the laws of the State of Delaware, without regard to its conflict-of-laws rules. The state and federal courts located in San Mateo County, California have exclusive jurisdiction. EACH PARTY WAIVES ITS RIGHT TO A JURY TRIAL.
- **Why it matters:**
  - **Disputes would be heard far from home.** Disputes about our patients' data would be litigated in California under Delaware law, away from our courts, regulators and state privacy law. Our own state's law also governs much that matters here: minor consent, record retention and breach notice.
  - **The jury waiver probably fails in the chosen forum anyway.** California generally refuses to enforce pre-dispute jury waivers (*Grafton Partners v. Superior Court*, 36 Cal. 4th 944 (2005)), and federal courts in California follow that rule in diversity cases (*In re County of Orange*, 784 F.3d 520 (9th Cir. 2015)).
  - **Public-entity status may decide the point.** If the hospital is a public entity, home-state law and venue may be required.
- **Proposed change:**
  - Our state's law and our county's courts.
  - Delete the jury waiver.
  - Add a right to seek injunctive relief, without a bond, to stop misuse of data.

#### M7. Lumina can assign the contract on a merger or sale without our consent. **Medium**

- **Where:** MSA §1.14. The same sentence appears 43 times across 39 MSA sections (Appendix B), and equivalent sentences appear in every other document.
- **Current language:**

  > Neither party may assign this Agreement without the prior written consent of the other party, except to a successor in a merger, acquisition or sale of all or substantially all of its assets, upon written notice.
- **Why it matters:** if Lumina is sold, our children's data passes to the buyer on notice alone. The buyer could be a data broker, a competitor or an offshore owner.
- **Proposed change:**
  - No assignment by Lumina, including by change of control, without our consent.
  - Consent not unreasonably withheld for a successor that assumes the BAA and the Data Agreement, keeps data in the U.S., and is not a competitor, data broker or excluded party.
  - 60 days' notice of any change of control, with a right for us to terminate within 180 days and receive a refund.

#### M8. The contract never grants anyone a right to use the Platform. **Medium**

- **Where:** MSA Section 10 (Intellectual property), §§10.1–10.11, all boilerplate.
- **Why it matters:**
  - **The promised grant does not exist.** The MSA says Lumina keeps all rights "subject to the rights expressly granted to Customer", but no rights are granted anywhere in the eight documents.
  - **Our users would rely on an implied licence.** Our workforce, patients and families need an express right to use the Platform.
  - **Ownership of our materials is unstated.** Nothing confirms that we own our hospital-specific content and configurations.
- **Proposed change:** add a new §10.12 granting a right of use to us, our affiliates, our workforce and contractors, and patients and their parents or guardians, and confirming that we own our content and configurations.

#### M9. No warranties. **Medium**

- **Where:** MSA Section 8 (Vendor responsibilities), §§8.1–8.12, all boilerplate.
- **Why it matters:**
  - **No performance promise.** Nothing promises that the Platform will work as documented or as the SOW requires.
  - **No accessibility warranty** (see S4).
  - **No exclusion screening.** Hospitals that bill Medicare and Medicaid customarily require vendors to warrant that neither they nor their staff are excluded from federal health care programs, because using excluded persons risks civil monetary penalties.
  - **No protection against tracking tools.** Nothing confirms that the Platform has no embedded ad-tech or tracking tools.
- **Proposed change:** add a new §8.13 with warranties covering:
  - performance;
  - WCAG 2.1 AA and language access;
  - legal compliance;
  - non-exclusion, with monthly OIG LEIE and SAM screening;
  - no tracking technologies;
  - authority to grant the rights given.

#### M10. Undefined terms, missing documents and a misplaced signature block. **Low**

- **Where:**
  - "Effective Date" is used in §§3.1 and 5.3 but never defined.
  - "Platform", "Services", "Confidential Information" and "Deliverable" (SOW §6.1) are never defined.
  - "Order Form" is referenced for notice addresses (e.g., §2.3), but no Order Form exists.
  - The MSA signature block sits at the end of the pricing exhibit (§B.11).
- **Why it matters:**
  - **Key mechanics are uncertain.** The term, the escalator and notices cannot be applied with certainty.
  - **There is no security contact.** We have no designated 24/7 security or privacy contact to receive incident notices.
- **Proposed change:**
  - Add the missing definitions.
  - Attach an Order Form with notice addresses, including our Privacy Officer and CISO.
  - Move the signature block to the end of the MSA and list every attached document.

#### M11. Confidentiality exclusions could be read to apply to PHI. **Low**

- **Where:** MSA §1.12, the first of 62 identical instances (Appendix B).
- **Current language:**

  > Confidential Information does not include information that is or becomes public through no fault of the receiving party, was known to the receiving party without restriction, or is independently developed.
- **Why it matters:** PHI does not lose its protection because it leaked or because Lumina "independently" obtained it.
- **Proposed change:** state that the exclusions never apply to PHI or Customer Data.

#### M12. "All improvements" belong to Lumina. **Low**

- **Where:** MSA §1.5, the first of 43 instances (Appendix B), together with Data Agreement §4.2.
- **Current language:**

  > Vendor retains all right, title and interest in the Platform, its software, documentation and all improvements, subject to the rights expressly granted to Customer under this Agreement.
- **Why it matters:** read with §4.2, this would let Lumina claim features or models built from our patients' data as its "improvements".
- **Proposed change:** improvements exclude Customer Data, and Lumina may not use Customer Data to build them except to serve us.

#### M13. We would be responsible for the acts of all "authorized users", including families. **Low**

- **Where:** MSA §1.1, the first of 50 instances (Appendix B).
- **Current language:**

  > Customer shall be responsible for the accuracy of data it enters into the Platform and for the acts of its authorized users, subject to Vendor's obligations under this Agreement.
- **Why it matters:** on a patient-engagement platform, patients and parents are users. We should answer only for our workforce, not for families, and not for harm caused by Lumina's failures, such as account takeovers enabled by weak authentication.
- **Proposed change:** limit our responsibility to our workforce, and exclude losses caused by Lumina.

#### M14. Records are kept for only three years. **Low**

- **Where:** MSA §1.4, the first of 54 instances (Appendix B).
- **Current language:**

  > Vendor shall maintain complete and accurate records relating to the Services and fees charged under this Agreement for at least three (3) years after the services are performed.
- **Why it matters:** HIPAA documentation and the accounting of disclosures need six years of records (164.316(b)(2), 164.530(j), 164.528).
- **Proposed change:** six years or longer, covering compliance records and access logs, with access for HHS.

#### M15. The "Taxes" section is empty. **Low**

- **Where:** MSA Section 6, §§6.1–6.13, all boilerplate.
- **Proposed change:** a standard tax clause and, if it applies to us, a tax-exemption mechanism.

### 5.5 Statement of Work No. 1

#### S1. 99.0% availability, unlimited "emergency maintenance", and a 5% credit as the sole remedy. **Medium**

- **Where:** SOW Appendix 1, §SLA.3, together with MSA §14.1.
- **Current language:**

  > Vendor will make the Platform available 99.0% of the time each month, excluding scheduled maintenance and emergency maintenance. Service credits are Customer's sole and exclusive remedy for unavailability and shall not exceed five percent (5%) of the monthly fee.
- **Why it matters:**
  - **The downtime allowance is large.** 99.0% allows about 7.3 hours of downtime a month, on top of unlimited "emergency maintenance", which is undefined and declared by Lumina.
  - **The remedy is minimal.** Credits are capped at 5%, and Lumina will argue that "sole and exclusive remedy" bars termination under MSA §14.1 even for chronic outages.
  - **Outages affect care.** Families use the platform to message care teams, change appointments and complete pre-procedure intake. Medically complex children send remote-monitoring data through it. Outages are a care-coordination problem and potentially a safety problem.
- **Proposed change:**
  - 99.9% availability per module.
  - Only scheduled maintenance in agreed, capped windows is excluded; emergency maintenance counts as downtime.
  - Tiered credits of 10%, 25% and 50%, which are not the sole remedy.
  - A right to terminate for chronic failure.
  - 15-minute outage notices and root-cause analyses.
  - RTO and RPO commitments.

#### S2. The requirements are placeholders, and the most expensive module has the weakest commitments. **Medium**

- **Where:** SOW Appendix 2, §REQ.1 (R-001 to R-180), together with the Exhibit B pricing table.
- **Current language:** every row reads "The Platform shall support [area] workflow [N] for clinic staff and families, including audit history and role-based access." The acceptance test for each is "Test script T-[N] passes in the Customer test environment."
- **Why it matters:**
  - **There is nothing to test against.** No "workflow" is defined and no test script is attached, so acceptance (X11) and the performance warranty (M9) would have no benchmark.
  - **Most requirements are optional.** 117 of the 180 requirements are only "Should" (60) or "Could" (57).
  - **The costliest module is the least committed.** Remote monitoring is the most expensive module ($210,000 in Year 1), yet only 2 of its 10 requirements are "Must".
- **Proposed change:**
  - Attach a functional specification and the test scripts before signature.
  - "Must" requirements become conditions of Go-Live, and "Should" requirements fall due by a fixed date at no extra charge.
  - Add pediatric "Must" requirements:
    - proxy access;
    - adolescent confidentiality;
    - custody restrictions;
    - WCAG 2.1 AA;
    - language access.

#### S3. Remote monitoring has no regulatory, alerting or safety terms. **Medium**

- **Where:** a gap. The relevant material is:
  - the Exhibit B pricing table ("Remote monitoring", $210,000);
  - the Appendix 2 "Monitoring" rows R-035, R-036, R-065, R-104, R-112, R-118, R-121, R-133, R-141 and R-173;
  - the "device reading" rows in Schedule 1.
- **Why it matters:** remote monitoring of children at home can feed clinical decisions, yet the contract settles none of the key questions:
  - whether any function is an FDA-regulated device, and who carries the manufacturer's obligations;
  - how fast readings and alerts arrive;
  - what happens when data stops flowing;
  - that the tool is not meant for emergency alerting.
- **Proposed change:** add a new SOW §2.12 covering:
  - FDA status and manufacturer responsibilities;
  - intended use and its limits;
  - commitments on delivery time;
  - 15-minute notice of any failure in data delivery;
  - support for our patient-safety reviews.

#### S4. No accessibility (WCAG 2.1 AA) or language-access commitment. **Medium**

- **Where:** a gap. SOW Appendix 2 has "Accessibility" (19 rows) and "Localization" (18 rows) requirements, but they are placeholders, and MSA Section 8 has no warranties.
- **Why it matters:**
  - **We carry the accessibility obligation for vendor-supplied content.** HHS's Section 504 rule requires recipients of HHS funding to ensure that the web content and mobile apps they provide, directly or through contracts, conform to WCAG 2.1 Level AA (45 C.F.R. 84.84). After HHS's May 2026 extension, the compliance date for recipients with 15 or more employees is May 2027.
  - **Language access applies too.** Section 1557 language-access duties apply to patient-facing content.
  - **Without both, families are shut out.** Parents with disabilities or limited English proficiency would be excluded from their children's care communications.
- **Proposed change:**
  - A WCAG 2.1 AA warranty and "Must" requirement, met by Go-Live and in any event before our compliance date.
  - Support for language access.
  - These changes appear in the spreadsheet rows for MSA §8.13(b) and SOW Appendix 2.

---

## 6. Recommended next steps

1. **Hold signature.** Do not sign any base document or amendment in its current form.
2. **Clear the email internally.** The Privacy Officer, CISO and Risk Management should review `negotiation_email.md`. Before the spreadsheet goes to Lumina, remove its priority column, which reveals our priorities.
3. **Answer Lumina's counsel on Amendment No. 3.** Their statement that it does not touch the BAA is wrong on the text, but it is useful. Ask them to withdraw Am. 3 and to put their position in writing. `curveball_reply.md` has the analysis and a suggested reply.
4. **Request documents from Lumina:**
   - editable Word versions of the MSA, BAA and Exhibit C, with the duplicative boilerplate removed;
   - its current SOC 2 Type II or HITRUST report and a penetration-test summary;
   - its subcontractor list, with locations;
   - a data-flow diagram;
   - certificates of insurance;
   - the FDA status of the remote-monitoring module.
5. **Complete internal checks:**
   - *Procurement:* confirm that nothing was signed with Lumina on or around January 15, 2026.
   - *Risk Management:* confirm insurance limits, and whether our policies exclude contractually assumed liability.
   - *Health Information Management:* the retention schedule for Schedule 1.
   - *Privacy:* proxy and adolescent-access policies, and state minor-consent rules.
   - *Accessibility and Language Services:* the WCAG and language-access requirements.
   - *Finance:* the budget impact of the escalator.
6. **Confirm our own facts:**
   - our state, for governing law and venue;
   - any state rule on where health data must be stored;
   - our corporate and tax status (nonprofit or public entity), which affects the indemnity and tax clauses.
7. **Negotiate in this order:**
   1. Reject the amendments.
   2. Fix the BAA and the definitions.
   3. Fix data use, data location and security.
   4. Fix liability, insurance, the term and exit.
   5. Fix the SOW.

---

## Appendix A: The operative provisions, with page references

| Document | Provisions (page) |
|---|---|
| MSA | §1.2 (p. 1), §1.3 (p. 1), §3.1 (p. 10), §5.3 (p. 20), §11.1 (p. 43), §11.2 (p. 43), §12.3 (p. 48), §13.1 (p. 50), §14.1 (p. 54), §14.2 (p. 55), §16.4 (p. 64); Exhibit B pricing table (p. 78, in §B.6), §B.7 (p. 78); signature block in §B.11 (p. 80) |
| BAA | §1.8 (p. 3), §5.2 (p. 14), §7.1 (p. 20), §7.2 (p. 20), §8.3 (p. 23), §9.1 (p. 25) |
| SOW No. 1 (Word file, no page numbers) | §6.1, §9.3, Appendix 1 §SLA.3, Appendix 2 §REQ.1 requirements table |
| Data Agreement (Word file) | Preamble definitions, §4.2, Schedule 1 §INV.1 data inventory table |
| Exhibit C | §C.1 (p. 1), §C.9 (p. 4), §C.12 (p. 4), §C.15 (p. 5), Annex C-1 control table (pp. 21–26) |
| Amendments | Am. 1 preamble and §2 (p. 1); Am. 2 preamble (p. 1) and §3 (p. 2); Am. 3 preamble (p. 1), §4 (p. 2), §7 (p. 3) |

## Appendix B: Where the repeated sentences we are changing appear in the MSA

Each sentence below is repeated verbatim across many MSA sections. Equivalent versions ("this BAA", "this Statement of Work" and so on) appear throughout the other seven documents. The spreadsheet proposes stating each revised sentence once, as a controlling clause, and deleting the duplicates.

| Sentence (first instance) | Occurrences | MSA sections containing it |
|---|---|---|
| Assignment (§1.14), issue M7 | 43 in 39 sections | 1.14, 3.2, 3.8, 3.9, 3.11, 4.1, 4.2, 4.8, 4.13, 5.1, 5.6, 6.4, 6.5, 9.1, 9.2, 9.10, 10.1, 10.6, 11.10, 12.5, 12.6, 12.9, 12.10, 13.4, 13.8, 14.7, 14.14, 15.2, 16.6, 16.8, 16.9, 16.11, 16.13, 18.1, 18.9, 18.11, B.2, B.4, B.8 |
| Authorized users (§1.1), issue M13 | 50 in 46 sections | 1.1, 1.8, 1.9, 1.11, 2.5, 2.10, 2.12, 3.12, 4.6, 4.7, 4.8, 4.9, 4.12, 5.6, 6.4, 6.5, 6.6, 6.12, 7.3, 7.4, 7.10, 8.1, 8.2, 8.3, 9.3, 9.6, 10.1, 11.11, 12.2, 12.8, 13.5, 13.12, 14.2, 15.2, 15.10, 15.12, 16.3, 16.9, 17.2, 18.1, 18.2, 18.7, B.3, B.5, B.7, B.8 |
| Confidentiality exclusions (§1.12), issue M11 | 62 in 53 sections | 1.12, 1.13, 2.7, 2.10, 3.8, 3.13, 3.14, 4.2, 4.3, 4.5, 4.8, 4.11, 4.13, 6.1, 6.2, 6.6, 6.7, 6.9, 7.3, 8.10, 8.12, 9.3, 10.1, 10.2, 10.7, 10.9, 11.8, 11.11, 12.1, 12.7, 13.1, 13.8, 14.3, 14.10, 14.12, 14.14, 15.2, 15.5, 15.6, 15.9, 15.10, 16.9, 17.5, 17.7, 17.9, 18.5, 18.6, 18.7, 18.8, B.3, B.4, B.5, B.11 |
| Platform and "all improvements" (§1.5), issue M12 | 43 in 40 sections | 1.5, 1.12, 3.4, 3.6, 3.10, 3.11, 3.12, 3.14, 4.3, 5.3, 5.4, 5.5, 7.2, 7.9, 7.12, 8.2, 8.4, 8.12, 9.11, 10.4, 10.8, 10.10, 11.3, 11.6, 12.1, 12.5, 12.7, 12.8, 13.9, 14.9, 14.10, 15.3, 16.1, 16.3, 16.11, 16.12, 17.3, 18.2, 18.3, B.10 |
| Records kept three years (§1.4), issue M14 | 54 in 53 sections | 1.4, 1.7, 1.8, 1.9, 1.10, 1.12, 2.1, 3.9, 4.2, 4.6, 4.9, 5.1, 5.2, 5.6, 5.9, 6.3, 6.5, 6.6, 6.7, 7.1, 7.4, 7.5, 7.9, 7.11, 8.3, 8.11, 9.2, 9.7, 9.9, 9.10, 10.7, 10.10, 11.2, 12.3, 13.2, 13.10, 13.11, 13.12, 14.5, 14.6, 14.10, 14.14, 15.3, 15.8, 15.9, 15.12, 16.1, 16.2, 16.13, 17.8, 17.9, 18.5, B.10 |
| Customer Data use "as otherwise expressly permitted" (§1.11), issue X4 | 44 in 41 sections | 1.11, 1.14, 2.2, 2.4, 3.12, 3.13, 4.3, 4.5, 4.7, 5.7, 5.8, 5.11, 6.5, 6.9, 7.10, 8.2, 8.9, 9.8, 11.3, 11.5, 11.6, 11.8, 12.4, 12.6, 12.7, 13.6, 13.9, 14.7, 14.8, 14.14, 15.3, 15.4, 16.14, 17.5, 18.1, 18.3, 18.8, 18.10, B.6, B.7, B.9 |

For example, the assignment sentence also appears in 14 BAA sections, 37 SOW sections, 16 Data Agreement sections, 17 Exhibit C sections, and in Amendments No. 1 (2 sections), No. 2 (10) and No. 3 (2).

## Appendix C: Fee arithmetic (Exhibit B pricing table and MSA §5.3)

| Module | Year 1 fee | Renewal fee (table) | Uplift |
|---|---:|---:|---:|
| Patient messaging | $180,000 | $201,600 | 12% |
| Online scheduling | $120,000 | $134,400 | 12% |
| Digital intake forms | $95,000 | $106,400 | 12% |
| Remote monitoring | $210,000 | $235,200 | 12% |
| Analytics | $140,000 | $156,800 | 12% |
| Integration hub | $85,000 | $95,200 | 12% |
| **Total per year** | **$830,000** | **$929,600** | **12%** |

- **Initial term with the minimum 9% escalator (§5.3):** $830,000 + $904,700 + $986,123 = **$2,720,823**, against $2,490,000 at flat pricing (at least $230,823 more).
- **Three-year renewal term at table prices:** **$2,788,800**. If §5.3 also applies during renewal: $929,600 + $1,013,264 + $1,104,458 = **$3,047,322**.
- **Six-month liability cap at Year 1 pricing:** about $415,000 if fees accrue evenly. Because SOW §9.3 bills annually in advance, the cap is in practice either $830,000 or $0, depending on when in the contract year the event occurs (X10).

## Appendix D: External references

- HIPAA Privacy, Security and Breach Notification Rules, 45 C.F.R. Parts 160 and 164 (sections cited in the text).
- IBM, *Cost of a Data Breach Report 2025*: average healthcare breach $7.42 million, the highest of any industry. Reported at <https://www.techtarget.com/healthtechsecurity/news/366628031/Healthcare-remains-costliest-industry-for-breaches-at-742M>.
- HHS interim final rule extending the Section 504 web and mobile accessibility compliance dates by one year (Fed. Reg., May 11, 2026): <https://www.federalregister.gov/documents/2026/05/11/2026-09266/extension-of-compliance-dates-for-nondiscrimination-on-the-basis-of-disability-accessibility-of-web>; HHS press release: <https://www.hhs.gov/press-room/hhs-extends-mobile-and-web-accessibility-deadline.html>.
- Texas S.B. 1188 (89th Leg.), U.S. storage of electronic health records effective January 1, 2026: <https://capitol.texas.gov/tlodocs/89R/billtext/pdf/SB01188F.pdf>; summary: <https://www.hunton.com/privacy-and-information-security-law/texas-enacts-electronic-health-record-data-localization-law>.
- HHS HIPAA Security Rule notice of proposed rulemaking (published January 6, 2025). Final action is now projected for July 2027: <https://www.fiercehealthcare.com/health-tech/feds-push-back-hipaa-security-rule-overhaul-july-2027>.
- Technical standards: IETF RFC 8996 (deprecating TLS 1.0 and 1.1, March 2021); NIST SP 800-52 Rev. 2; NIST SP 800-111; NIST SP 800-57; NIST SP 800-88.
- Case law: *Grafton Partners L.P. v. Superior Court*, 36 Cal. 4th 944 (2005); *In re County of Orange*, 784 F.3d 520 (9th Cir. 2015).

*External legal and market points were checked as of December 4, 2026. State-specific points (minor consent, record retention, breach-notice deadlines, data localization) must be confirmed for the hospital's state.*
