# DRAFT NEGOTIATION EMAIL — DO NOT SEND

**Status:** DRAFT FOR INTERNAL REVIEW ONLY — DO NOT SEND  
**To:** General Counsel / Commercial Legal Counsel, Lumina Health Cloud, Inc.  
**From:** Office of the General Counsel, Riverbend Children's Hospital  
**Date:** December 3, 2026  
**Subject:** Riverbend Children's Hospital / Lumina Health Cloud — Consolidated Legal Review & Redlines (MSA, BAA, SOW No. 1, Data Agreement, Exhibit C & Proposed Amendments 1–3)  
**Attachments:** `proposed_changes.csv` (Consolidated Contract Redline Tracker)

---

Dear [Vendor Counsel Name],

Thank you for sending over the draft contract package for Riverbend Children's Hospital's implementation of the Lumina patient-engagement cloud platform. Our clinical and IT teams are enthusiastic about moving forward, and our legal and privacy teams have completed an integrated review of all eight documents together — the Master Services Agreement (including Exhibit B), Business Associate Agreement, Statement of Work No. 1, Data Use and Processing Agreement, Exhibit C (Information Security Requirements), and proposed Amendments No. 1, No. 2, and No. 3.

Before we schedule a markup call, I want to be direct about one structural threshold issue: **Riverbend cannot sign Amendments No. 1, No. 2, and No. 3.** Aside from the governance problem of signing three post-dated/staggered amendments (dated March 2, June 1, and September 14, 2026 against an unsigned MSA dated January 15, 2026) simultaneously with a new agreement, each amendment materially erodes core HIPAA, insurance, and data-destruction commitments in the base MSA and BAA. We ask that Lumina **withdraw all three proposed amendments in full** and work with us from a single clean, conformed contract set bearing one Effective Date.

Attached is our line-by-line redline tracker (`proposed_changes.csv`) covering all proposed edits across the package. Below are the **top issues** we need to resolve to move toward signature, several of which arise directly from conflicts when these documents are read together:

### 1. HIPAA Breach Notification, "Security Incident" Definition & Order of Precedence
*(Amendment No. 3 §§ 4 & 7; MSA §§ 1.2 & 1.3; BAA §§ 1.8 & 5.2; Exhibit C § C.1)*
- **The Problem:** Although MSA Section 1.3 ranks the BAA first for PHI and BAA Section 5.2 requires notice within 5 business days of discovery, **Amendment No. 3 Section 7** flips precedence so the Amendment overrides the BAA, and **Amendment No. 3 Section 4** delays notice until **60 days after Lumina completes its investigation**. Compounding this, **MSA Section 1.2** makes **Exhibit C Section C.1's** narrow definition of `"Security Incident"` (limited to confirmed third-party disclosure) govern *"for all purposes of this Agreement and its exhibits and addenda,"* directly conflicting with BAA Section 1.8 (`45 C.F.R. § 164.304`) and excluding ransomware, insider misuse, and unauthorized data alteration/destruction.
- **What We Need:** Withdraw Amendment No. 3 in full; confirm in MSA Sections 1.2 and 1.3 that the BAA and HIPAA statutory definitions (`45 C.F.R. Parts 160 & 164`) strictly prevail over all documents and future amendments; align Exhibit C Section C.1 with `45 C.F.R. § 164.304` (carving out routine unsuccessful pings/scans to summary reporting); and tighten BAA Section 5.2 to require initial written notice within **24–48 hours (no later than 2 business days) after discovery** so Riverbend can satisfy federal (`45 C.F.R. §§ 164.404, 164.408`) and state breach-notification deadlines.

### 2. Statutory HIPAA BAA Compliance, U.S.-Only Data Residency & Subcontractors
*(BAA §§ 7.1, 7.2 & missing 45 C.F.R. §§ 164.504(e)(2), 164.314(a)(2) terms; Exhibit C § C.9)*
- **The Problem:** Three interlocking compliance blockers prevent us from transmitting pediatric PHI under the current draft:
  1. **Exhibit C Section C.9** authorizes worldwide storage, processing, and *"follow-the-sun support"* across Lumina, its affiliates, and subprocessors — flatly contradicting **BAA Section 7.2's** U.S.-only PHI mandate (and conflicting with Medicaid/CHIP offshore restrictions critical to a children's hospital).
  2. **BAA Section 7.1** allows Lumina to engage subcontractors *"at its discretion"* while omitting the **mandatory HIPAA written subcontractor BAA flow-down (`45 C.F.R. §§ 164.504(e)(2)(ii)(D), 164.308(b)(2)`)**, advance notice/objection rights, and Vendor vicarious liability.
  3. Outside six sections, the draft BAA consists of generic boilerplate and omits **statutorily required HIPAA BAA terms** (permitted uses/Minimum Necessary, Subpart C Security Rule covenant, reporting non-breach impermissible uses/disclosures, individual/parental access/amendment/accounting rights, Subpart E compliance, HHS Secretary inspection access under `§ 164.504(e)(2)(ii)(I)`, termination for material BAA breach under `§ 164.504(e)(2)(iii)`, and termination infeasibility survival under `§ 164.504(e)(2)(ii)(J)`).
- **What We Need:** Conform Exhibit C Section C.9 strictly to BAA Section 7.2 (100% U.S.-based storage, processing, and support access for all Customer Data and PHI); add full HIPAA subcontractor flow-down, an approved Subprocessor Schedule with 30-day objection notice, and Vendor liability in BAA Section 7.1; and populate the BAA with all mandatory HIPAA provisions (plus pediatric/adolescent confidentiality and 42 C.F.R. Part 2 QSOA protections where applicable).

### 3. Post-Termination Data Retention, Pediatric Data Monetization & Defective Data Inventory
*(Amendment No. 2 § 3; BAA § 8.3; Data Agreement Preamble, § 4.2 & Schedule 1 INV.1)*
- **The Problem:** **Amendment No. 2 Section 3** contradicts **BAA Section 8.3** (30-day return/destruction) by letting Lumina retain Customer Data for **7 years post-termination** for analytics, product improvement, and benchmarking. Simultaneously, the **Data Agreement Preamble** excludes undefined `"Usage Data"` and overbroad `"Derived Data"` (using `"including"` = `"without limitation"`, which pulls even identifiable outputs out of Customer Data), and **Data Agreement Section 4.2** lets Lumina de-identify pediatric data under its own *"reasonable judgment"* — rather than HIPAA `45 C.F.R. § 164.514(b)` — and **license and sell** that data during and after the term. As a children's hospital, commercializing or selling pediatric data (and risking unlawful sale of PHI under `45 C.F.R. § 164.502(a)(5)(ii)` and COPPA violations) is a strict non-starter. In addition, **Data Agreement Schedule 1 (`INV.1`)** contains 140 contradictory rows assigning **90-day retention** to core pediatric clinical/consent records (diagnoses, labs, medications, MRNs, allergies, photos, consents) and misclassifying `IP address` as only `"Possibly"` PHI (despite `45 C.F.R. § 164.514(b)(2)(i)(O)`).
- **What We Need:** Withdraw Amendment No. 2 in full; enforce certified NIST SP 800-88 destruction within 30 days under BAA Section 8.3 (with statutory infeasibility language); delete the `"Derived Data"` carve-out and narrowly define `"Usage Data"` to non-identifying technical telemetry; prohibit all sale, licensing, commercialization, and external AI/ML training on Riverbend's data (requiring strict HIPAA `§ 164.514(b)` compliance and express written Privacy Officer approval for any limited internal use); and replace Schedule 1 with a clean, HIPAA- and pediatric-retention-compliant data inventory classifying all listed elements (including IP addresses) as PHI.

### 4. Reverse Indemnification, Liability Cap & Cyber Insurance Alignment
*(MSA §§ 11.1, 11.2, 12.3 & 13.1; BAA § 9.1; Amendment No. 1 § 2)*
- **The Problem:**
  1. **MSA Section 11.2** requires Riverbend to indemnify Lumina for Security Incidents **including claims arising from Lumina's own negligence**, while **MSA Section 11.1** limits Lumina's indemnity solely to U.S. IP infringement (with zero indemnity for Vendor-caused breaches or HIPAA violations).
  2. **MSA Section 12.3** caps all Vendor liability — *expressly including Security Incidents, BAA breaches, and confidentiality breaches* — at **6 months' fees ($415,000** based on $830,000 Year 1 fees), carving out only Riverbend's payment obligations.
  3. **Amendment No. 1 Section 2** cuts **MSA Section 13.1** cyber insurance by 80% (from **$10M down to $2M**), which silently slashes **BAA Section 9.1** (and its 3-year tail) to $2M via cross-reference — and even at $10M, MSA Section 12.3's $415k cap would block recovery against Lumina's policy.
- **What We Need:** Delete the reverse indemnity in MSA Section 11.2 (never indemnifying Vendor for Security Incidents or Vendor's negligence); add full Vendor indemnification in MSA Section 11.1 for Security Incidents, BAA/HIPAA breaches, and breach-response costs (forensics, family/HHS notifications, 24+ months of pediatric identity monitoring, regulatory fines); raise the general cap in MSA Section 12.3 to **2x 12-month fees ($1.66M minimum)** with uncapped indemnity/gross negligence/willful misconduct/unauthorized PHI use and a **≥$10M super-cap (or available insurance limits)** for data breaches and BAA/confidentiality claims (defining breach-response costs as direct damages); and withdraw Amendment No. 1 while stating the **$10M+ cyber insurance minimum** directly in both MSA Section 13.1 and BAA Section 9.1.

### 5. Encryption Standards & Security Audit Transparency
*(Exhibit C §§ C.12, C.15 & Annex C-1)*
- **The Problem:** **Exhibit C Section C.12** permits deprecated **TLS 1.0** in transit and makes encryption at rest *"at Vendor's discretion"* (forfeiting the HIPAA Breach Safe Harbor at `45 C.F.R. § 164.402`). Meanwhile, **Exhibit C Section C.15** restricts audits to **once every 3 years on 90 days' notice** and flatly refuses to provide **penetration test reports or third-party assessment results** — contradicting `Annex C-1`'s annual review and `"Report"` evidence obligations and preventing us from maintaining HIPAA Security Rule assurances (`45 C.F.R. § 164.308(b)(1)`).
- **What We Need:** Mandate **TLS 1.2+ (preferring 1.3)** in transit and **FIPS 140-2/140-3 AES-256** encryption at rest for 100% of Customer Data/PHI (no discretion); require annual delivery of unqualified **SOC 2 Type II / HITRUST CSF** reports and annual independent penetration-test executive summaries; allow annual audits (30 days' notice), immediate for-cause/post-incident audits, and full HHS OCR/regulatory access; and replace the placeholder controls in `Annex C-1` with binding healthcare cybersecurity controls (MFA, RBAC, 6-year immutable audit logs, patching SLAs, immutable backups).

### 6. Term/Auto-Renewal Conflict, Uncapped Fee Escalations, Asymmetric Termination & Non-Refundable Prepayments
*(MSA §§ 3.1, 5.3, 14.1, 14.2 & 15; Exhibit B Pricing Table & § B.7; SOW No. 1 § 9.3)*
- **The Problem:**
  1. **MSA Section 3.1** requires mutual written renewal, but **Exhibit B Section B.7** (p. 78) inserts an automatic **3-year renewal with a 180-day opt-out**.
  2. **MSA Section 5.3** permits annual escalations starting Year 2 by the **greater of 9% or CPI-U** (pushing Year 3 to $986,123), conflicting with/compounding **Exhibit B's +12% renewal pricing table** ($929,600/yr).
  3. **MSA Section 14.2** allows Lumina to terminate for convenience on **90 days' notice** (with no Customer convenience right and **zero transition assistance in MSA Section 15**), while **SOW No. 1 Section 9.3** makes $830,000 annual advance fees **non-refundable upon termination for ANY reason** — meaning Lumina would retain our unearned prepayment even if Lumina walked away for convenience or caused a material breach.
- **What We Need:** Delete Exhibit B Section B.7 (no auto-renewal) and the +12% renewal pricing column; lock Year 1 pricing ($830,000/yr) for the full 3-year Initial Term and cap post-Initial-Term renewal increases at the **lesser of 3% or CPI-U**; eliminate Lumina's mid-term termination for convenience (allowing Riverbend convenience termination after Year 1); require **pro-rata refunds of unearned prepaid fees** upon termination for cause, convenience, or Vendor termination (with invoicing tied to Go-Live Acceptance); and add **180-day transition assistance and free HL7/FHIR/CSV/PDF data export** in MSA Section 15.

### 7. Deliverable Acceptance, Clinical Availability SLA & Hospital-Standard Legal Terms
*(SOW No. 1 § 6.1, Appendix 1 § SLA.3, Appendix 2 REQ.1; MSA §§ 2, 5, 6, 8, 9, 10, 16.4 & 17)*
- **Acceptance (`SOW § 6.1` vs. `Appendix 2`):** Five-business-day deemed acceptance *"whether or not Customer has completed testing"* is unworkable against **180 acceptance test scripts (`T-001`–`T-180`)**. We need affirmative written acceptance with a **30-business-day** testing window (45 days for Go-Live), cure/re-test cycles, and full refund upon repeated failure — along with replacing the placeholder specifications in Appendix 2 with actual pediatric clinical, adolescent proxy-access, HL7/FHIR, and WCAG 2.1 AA requirements.
- **Availability SLA (`SOW Appendix 1 § SLA.3`):** **99.0%** uptime (~7.3 hrs/mo unplanned outage) with unbounded excluded scheduled/emergency maintenance and a **5% sole-remedy credit cap** ($3,458/mo) — which effectively blocks MSA Section 14.1 termination for cause — is unsuitable for remote pediatric monitoring and patient messaging. We need **99.9%+** availability, strictly bounded off-peak scheduled maintenance, removal of the blanket emergency-maintenance carve-out, tiered credits, and a **Chronic SLA Failure termination right**.
- **Governing Law, Venue & Healthcare/Drafting Clean-Up:** Please move **MSA Section 16.4** to Riverbend's home state law and venue (the current Delaware law + San Mateo County, CA exclusive venue + pre-dispute jury waiver creates an enforceability conflict under California public policy). In the conformed MSA, we also need standard hospital clauses currently omitted from boilerplate-padded sections: **OIG LEIE/SAM.gov non-exclusion** and **CMS 42 C.F.R. § 420.302 Medicare books-and-records access** (`MSA § 8`), **6-year record retention** (replacing 3-year boilerplate), **501(c)(3) tax-exemption recognition** (`MSA § 6`), M&A change-of-control termination protection, functionality non-degradation remedy, express enterprise license/warranties (`MSA §§ 2 & 10`), non-suspension during good-faith billing disputes (`MSA § 5`), explicit notice addresses (`MSA § 17`), and accounting for the missing `Exhibit A` and `Order Form`.

---

### Proposed Next Steps

We are committed to getting this finalized efficiently so our clinical implementation stays on schedule. Please review the attached `proposed_changes.csv` with your team and confirm that Lumina is prepared to:
1. Withdraw proposed Amendments No. 1, No. 2, and No. 3; and
2. Return clean, conformed Word drafts of the MSA (with Exhibit B), BAA, SOW No. 1, Data Agreement, and Exhibit C reflecting the redlines above (or propose specific compromise language where needed).

I am available **[insert 2–3 time slots next week]** for a 60-minute counsel-to-counsel working session to walk through any open points directly.

Best regards,

**[Name]**  
In-House Counsel, Office of the General Counsel  
Riverbend Children's Hospital  
[Phone] | [Email]
