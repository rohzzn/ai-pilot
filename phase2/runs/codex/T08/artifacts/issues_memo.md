# Riverbend Children’s Hospital contract issues memo

**To** Riverbend Legal, Privacy, Security, Clinical Operations and Procurement  
**From** Office of the General Counsel  
**Date** December 3, 2026  
**Matter** Lumina Health Cloud, Inc. patient-engagement platform

## Signature position

Hold signature and PHI onboarding. Require one reconciled contract set with a complete BAA, one discovery-based incident clock, verifiable security controls, limits on downstream use and enforceable data access, exit and recovery rights. Require signed acceptance criteria that cover pediatric privacy and clinical continuity before production go-live. Reject the proposed amendment language on insurance, retention, incident notification and precedence.

This review covers the eight vendor drafts, including the pricing table in MSA Exhibit B, the SOW’s SLA and requirements appendices, the Data Agreement inventory and Exhibit C’s control matrix. All documents and parties are fictional. MSA means Master Services Agreement, BAA means Business Associate Agreement, and SOW No. 1 means Statement of Work No. 1. Data Agreement means Data Use and Processing Agreement. PHI means protected health information. Citations use the numbering and headings in the drafts.

**High** indicates a signature issue involving legal compliance, patient privacy, continuity or substantial exposure. **Medium** indicates a material negotiating point. **Low** indicates routine clarification. The hospital’s operating state, selected modules, verified data inventory and production requirements are open. Contract thresholds and timelines are Riverbend’s proposed opening positions and should be validated against its workflows, risk tolerance and procurement terms. The fee illustration assumes purchase of all six listed modules.

## Document priority and incident response

### 1. The amendments can undercut the agreement hierarchy · High

**Documents and sections**  
MSA § 1.3 “Order of precedence” · Amendment No. 3 preamble (unnumbered) · Amendment No. 3 § 7 “Precedence” · Amendment No. 3 § 4 “Incident notification” · BAA § 1.1 “Standards” · Amendment No. 2 § 3 “Data retention”

The MSA ranks the BAA first for PHI and limits amendments to expressly identified documents and sections. Lumina’s counsel says Amendment No. 3 does not affect the BAA. Its preamble names the MSA alone, its operative provisions identify no BAA section, and BAA § 1.1 requires a signed writing for amendments. Those points support preserving the BAA. If signed as drafted, Amendment No. 3 would still give Lumina a basis to claim priority over the BAA where the language conflicts. Section 4 expressly reaches business associate agreements and § 7 expressly includes them in its precedence rule. Amendment No. 2 § 3 likewise fails to identify a section it amends. The MSA also places the Data Agreement last, which can undermine additional safeguards for data outside the BAA. Riverbend needs an unambiguous order of precedence before an incident or termination tests those protections.

**Proposed change.** Make the BAA control for PHI, give the security and data protection provisions priority in their subject areas, preserve cumulative obligations, and require a signed, section-specific amendment. Remove the blanket override in Amendment No. 3 and reconcile its notice language and Amendment No. 2 separately.

### 2. The security definition misses ransomware, outages and other incidents · High

**Documents and sections**  
MSA § 1.2 “Definitions in other documents” · Exhibit C § C.1 “Definitions” · BAA § 1.8 “Security Incident” · Data Agreement unnumbered “Definitions for this Data Agreement”

The MSA imports Exhibit C definitions throughout the package. Exhibit C § C.1 requires successful unauthorized access and disclosure to an unauthorized third party, while the BAA covers attempted access, use, alteration, destruction and interference. A ransomware event without evidence of exfiltration, insider misuse, or an attack that takes messaging offline could fall outside the narrower definition. C.1 also supplies no definition for Customer Data or Encryption, although the MSA points there. [45 C.F.R. § 164.314(a)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.314)

**Proposed change.** Use one broad incident definition throughout the package, preserve the BAA and statutory meanings, and define Customer Data and encryption by express cross-reference. Handle routine unsuccessful attempts through the reporting clause.

### 3. Amendment No. 3 creates a competing incident notice deadline · High

**Documents and sections**  
Amendment No. 3 § 4 “Incident notification” · BAA § 5.2 “Notice of Breach” · Amendment No. 3 § 7 “Precedence” · MSA § 1.2 “Definitions in other documents” · Exhibit C § C.1 “Definitions” · BAA § 1.8 “Security Incident”

The BAA requires notice without unreasonable delay and within five business days of discovery for both a breach of unsecured PHI and a Security Incident. Amendment No. 3 § 4 sets a deadline of 60 days after investigation for Security Incidents, with no deadline to finish the investigation. Riverbend has a strong argument under MSA § 1.3 that the BAA still governs for PHI and that the separate BAA breach trigger applies even when an event also qualifies as a Security Incident. The amendment and the narrower Exhibit C definition imported by MSA § 1.2 still give Vendor grounds to dispute when or whether it must report a Security Incident, especially before a breach determination. HIPAA independently requires notice of a breach of unsecured PHI without unreasonable delay and within 60 calendar days of actual or constructive discovery, subject to the law-enforcement delay provision. HIPAA also requires reporting security incidents of which the business associate becomes aware. Riverbend needs early notice to contain harm, protect children and families, and meet its own deadlines. [45 C.F.R. § 164.410](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D/section-164.410) [45 C.F.R. § 164.412](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-D/section-164.412) [45 C.F.R. § 164.314(a)(2)(i)(C)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.314)

**Proposed change.** Put the parties’ intended reading in the signed amendment. Replace § 4 with a reference to the BAA’s definitions and discovery-based notice duties and revise § 7 to expressly preserve them. Use one discovery-based reporting clause for the entire platform. Require 24-hour notice for material or potentially material incidents and actual or suspected unauthorized PHI use or disclosure, notice for other incidents, rolling details, mitigation and investigation cooperation.

### 4. The contract needs working notice and emergency contacts · Medium

**Documents and sections**  
MSA Section 17. Notices · MSA § 4.1 “Personnel” · BAA § 2.3 “Process” · BAA § 5.2 “Notice of Breach” · SOW No. 1 Appendix 1 / SLA.4 Coordination

The MSA and BAA use Order Form addresses and email with confirmation of receipt. The supplied set includes no Order Form or designated incident contact. An unmonitored mailbox or delayed acknowledgment could impede time-sensitive containment and formal termination notices.

**Proposed change.** List legal and operational contacts for both parties in the Order Form. Specify delivery rules for formal notices and use separate, monitored 24-hour channels for urgent incident and outage communications.

## HIPAA terms, pediatric information and data lifecycle

### 5. The BAA needs operative definitions and a clear scope · High

**Documents and sections**  
BAA Section 1. · BAA § 1.8 “Security Incident” · BAA § 5.2 “Notice of Breach” · BAA § 8.3 “Return or destruction”

The BAA preamble identifies the parties and 1.8 “Security Incident” defines one term. It leaves other key terms used in 5.2 and 8.3, including Breach, PHI and Unsecured PHI, without express regulatory definitions and does not specify when coverage starts. This invites arguments about PHI that Vendor creates, receives through an interface, or handles during testing or migration. [45 C.F.R. § 164.504(e)](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol2/xhtml/CFR-2025-title45-vol2-sec164-504.html)

**Proposed change.** Incorporate HIPAA definitions as amended and make the BAA effective before any handling of PHI, through the last return or destruction of PHI held for Riverbend.

### 6. The BAA does not clearly limit uses and disclosures or address delegated duties · High

**Documents and sections**  
BAA Section 2. · BAA § 1.2 “Process” · Data Agreement § 4.2 “De-identified data”

The recurring data ownership clause limits use to services and other express permissions, but does not establish permitted and required PHI disclosures, minimum-necessary handling, or compliance with the Privacy Rule when Vendor performs Riverbend’s obligations. The data commercialization clause makes that gap especially important for pediatric and family data. [45 C.F.R. § 164.504(e)](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol2/xhtml/CFR-2025-title45-vol2-sec164-504.html)

**Proposed change.** Authorize only the contracted services under hospital instructions and disclosures required by law. Require minimum-necessary handling where applicable, compliance with restrictions Riverbend communicates, and compliance with the applicable Privacy Rule if duties are delegated.

### 7. The BAA needs an express safeguard and Security Rule obligation · High

**Documents and sections**  
BAA Section 3. · BAA § 1.1 “Standards” · Exhibit C § C.12 “Encryption” · Exhibit C Annex C-1. / CTL.1 Standards

Generic reasonable care and compliance-with-law clauses do not specify the safeguards required in a BAA. Exhibit C has materially weak controls. A compromise could expose identifiable records, messages and family contact details or make them unavailable to staff. [45 C.F.R. § 164.504(e)](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol2/xhtml/CFR-2025-title45-vol2-sec164-504.html) [45 C.F.R. § 164.314(a)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.314)

**Proposed change.** Require appropriate safeguards and express compliance with the applicable HIPAA Security Rule, backed by measurable Exhibit C controls for Vendor and its subcontractors.

### 8. Patient access, amendment and accounting obligations are missing · High

**Documents and sections**  
BAA Section 4. · Data Agreement Schedule 1 / INV.1 General · SOW No. 1 Appendix 2 / REQ.1 Process / R-003

The BAA gives Riverbend no express way to obtain its designated record set, correct records or assemble an accounting of disclosures. Vendor may hold portal messages, consents and intake records that Riverbend needs to respond to a child or an authorized representative. The 2026 Privacy Final Rule generally shortens the access deadline to 15 calendar days as of the July 19, 2027 compliance date, within the proposed initial term, and addresses access through a personal health app where readily producible. [45 C.F.R. § 164.504(e)](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol2/xhtml/CFR-2025-title45-vol2-sec164-504.html) [2026 HIPAA Privacy Final Rule, 91 Fed. Reg. 74848](https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23429.htm)

**Proposed change.** Require Vendor to route direct requests within one business day and produce complete, secure results within five calendar days or sooner to meet legal deadlines. Cover amendments, accounting records, requested formats and transfers where applicable, with Riverbend directing releases and deciding who is authorized.

### 9. HHS access cannot depend on the ordinary customer audit process · High

**Documents and sections**  
BAA Section 6. · Exhibit C § C.15 “Audits”

The BAA contains no express right for the HHS Secretary to obtain PHI-related records. Exhibit C limits customer audits and withholds independent assessment results. Riverbend needs to demonstrate compliance promptly if a complaint or incident involves children’s records. [45 C.F.R. § 164.504(e)](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol2/xhtml/CFR-2025-title45-vol2-sec164-504.html)

**Proposed change.** Grant HHS the required access to relevant practices, books and records. Require Vendor to cooperate with Riverbend’s investigation and documentation obligations, independently of contractual customer audit limits.

### 10. Subcontractors may handle PHI without contractual flow-down · High

**Documents and sections**  
BAA § 7.1 “Subcontractors” · Exhibit C § C.9 “Data location” · Exhibit C Annex C-1. / CTL.1 Standards / CTL-005

BAA 7.1 gives Vendor discretion to subcontract any obligation. It contains no requirement for downstream BAAs or equivalent security controls and no list, approval right, or express accountability. A storage, messaging or support provider can handle children’s PHI even when its staff never view the content. [45 C.F.R. § 164.504(e)](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol2/xhtml/CFR-2025-title45-vol2-sec164-504.html) [45 C.F.R. § 164.314(a)](https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-C/section-164.314) [HHS cloud computing guidance](https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html)

**Proposed change.** Require prior disclosure and approval, written flow-down before access, downstream compliance and Vendor responsibility. Give Riverbend a way to reject a new processor and exit affected services if Vendor cannot maintain the approved arrangement.

### 11. The offshore support permission conflicts with the U.S.-only PHI clause · High

**Documents and sections**  
BAA § 7.2 “Location of PHI” · Exhibit C § C.9 “Data location” · MSA § 1.3 “Order of precedence” · Data Agreement unnumbered “Definitions for this Data Agreement”

The BAA restricts PHI storage, processing and access to the United States. Exhibit C authorizes Vendor, affiliates and subprocessors to handle Customer Data in any country where Vendor or its affiliates operate, including for remote support. The BAA should control for PHI under MSA 1.3, but the text invites inconsistent implementation, especially for backups, access logs, telemetry and support data whose PHI status may be disputed. U.S.-only handling is Riverbend’s proposed risk allocation, including for remote access. [HHS cloud computing guidance](https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html)

**Proposed change.** Align both clauses to U.S.-only storage, processing and access, including support, backups, disaster recovery and subcontractors. Require location disclosure and contractual approval before any exception.

### 12. Usage and derived data fall outside the protection perimeter · High

**Documents and sections**  
Data Agreement unnumbered “Definitions for this Data Agreement” · MSA § 1.2 “Definitions in other documents” · Exhibit C § C.1 “Definitions” · Data Agreement § 4.2 “De-identified data”

The Data Agreement limits Customer Data to submitted data and excludes Usage Data and Derived Data. It does not define Usage Data. Identifiable portal activity, outputs, consent histories, support copies and data collected directly from families can fall outside ownership, safeguards, deletion and incident duties if Vendor classifies them as excluded. The MSA and Exhibit C do not supply a complete fallback definition.

**Proposed change.** Cover all data processed for Riverbend or its users, including patient-linked telemetry, all outputs and derivatives, archives and support copies. Treat PHI according to its content and context and apply contractual protections to Riverbend data even after any approved de-identification.

### 13. Vendor can unilaterally de-identify and commercialize patient-derived data · High

**Documents and sections**  
Data Agreement § 4.2 “De-identified data” · BAA § 1.2 “Process” · Data Agreement unnumbered “Definitions for this Data Agreement” · Amendment No. 2 § 3 “Data retention”

The Data Agreement lets Vendor choose its method and use, disclose, license or sell the result for any purpose, even after the contract. The BAA’s generic service-use clause contains no express authorization to de-identify PHI. Small pediatric cohorts, rare diagnoses and longitudinal device data increase linkage and re-identification concerns. Removing identifiers by Vendor’s own standard gives Riverbend no assurance that the information meets HIPAA or that families’ data stay out of unrelated products. [HHS guidance on HIPAA de-identification](https://www.hhs.gov/hipaa/for-professionals/special-topics/de-identification/index.html)

**Proposed change.** Restrict processing to the services. Require a separate signed opt-in defining the narrow purpose and an approved, documented HIPAA method before any de-identification. Prohibit sale, licensing, advertising, independent benchmarking or product development, model training, re-identification and outside linkage.

### 14. The retention schedule does not establish a safe in-term lifecycle · High

**Documents and sections**  
Data Agreement Schedule 1 / INV.1 General · Amendment No. 2 § 3 “Data retention” · BAA § 8.3 “Return or destruction”

Schedule 1 mixes 90 days, seven years and life-of-account retention for overlapping data types. Consent record (20) and consent record (140) specify 90 days, while consent record (128) specifies seven years. IP address (4) is labeled “Possibly” PHI. A premature purge could erase proof of consent or an access restriction, while blanket retention retains sensitive clinical and family data unnecessarily. The inventory expressly covers retention during the term and cannot authorize Amendment No. 2’s post-term analytics.

**Proposed change.** Validate sources, PHI status, permitted purpose, storage and authorized retention triggers for each field in a signed schedule before processing. Preserve designated records and required consent, authorization and audit evidence under Riverbend’s instructions and lawful holds. Apply protective handling while classification is unresolved.

### 15. Amendment No. 2 defeats the return and destruction regime · High

**Documents and sections**  
Amendment No. 2 § 3 “Data retention” · BAA § 8.3 “Return or destruction” · MSA § 1.3 “Order of precedence” · MSA Section 15. Effect of termination · Data Agreement § 4.2 “De-identified data” · Data Agreement Schedule 1 / INV.1 General

Amendment No. 2 allows up to seven years of post-termination or post-expiration retention for analytics, product improvement and benchmarking. BAA 8.3 calls for return or destruction of PHI within 30 days after termination, with no copies retained and written certification. The BAA should prevail for PHI under MSA § 1.3, but the amendment could still permit storing and reusing data outside PHI. The BAA does not expressly cover expiration, downstream copies or infeasible destruction. The Data Agreement’s exclusions may leave some copies outside either control. Vendor could choose destruction before an adequate handoff or retain data in less protected systems. [45 C.F.R. § 164.504(e)](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol2/xhtml/CFR-2025-title45-vol2-sec164-504.html) [HHS cloud computing guidance](https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html)

**Proposed change.** Strike the seven-year analytics permission. Put Riverbend in charge of return and deletion for all Customer Data, including downstream copies, after verified handoff. Require a certificate, a fixed backup deletion cycle and narrowly documented exceptions for legal compulsion or genuine infeasibility, with ongoing protections and no secondary use.

### 16. Ordinary confidentiality language is too general for patient data · Medium

**Documents and sections**  
MSA Section 9. Confidentiality · MSA § 9.1 “General” · MSA § 1.12 “Coordination” · BAA § 1.5 “Changes”

The MSA provides reasonable-care confidentiality and repeats public-domain, prior-knowledge and independent-development exceptions. It does not expressly preserve data-specific safeguards for copies that Vendor treats as outside those terms. Staff, subcontractors and legally compelled recipients may handle family or sensitive clinical information.

**Proposed change.** Apply the BAA, Data Agreement and Exhibit C to Customer Data throughout retention. Limit ordinary access and disclosure to authorized, trained personnel on a need-to-know basis and preserve notice and cooperation for compelled disclosures.

## Security, implementation and patient-facing operations

### 17. Encryption is discretionary and permits obsolete transport security · High

**Documents and sections**  
Exhibit C § C.12 “Encryption” · MSA § 1.2 “Definitions in other documents”

Exhibit C sets a commercially-reasonable standard, permits TLS 1.0 and makes at-rest encryption discretionary. Pediatric records, backups, logs and device readings could be exposed through legacy connections or the loss of a backup or device. The proposed encryption baseline is a contractual security requirement. [IETF RFC 8996 on legacy TLS](https://www.rfc-editor.org/rfc/rfc8996.html)

**Proposed change.** Require encryption of all covered data at rest and in transit, including backups and internal service traffic. Set a TLS 1.2 minimum with TLS 1.3 support, disable older protocols, and require managed and rotated keys.

### 18. Audit restrictions block timely verification of controls · High

**Documents and sections**  
Exhibit C § C.15 “Audits” · Exhibit C Annex C-1. / CTL.1 Standards · BAA Section 6.

An audit only every three years at Riverbend’s expense on 90 days’ notice, together with a refusal to provide testing or independent assessment results, is inadequate to evaluate current control effectiveness. An annual policy review across the control matrix cannot show whether controls hold in the production service handling children’s records.

**Proposed change.** Require current independent evidence before signing and annually, reasonable annual review, prompt audits for cause, and written remediation and re-test evidence. Protect other tenants’ information without limiting regulators’ access.

### 19. The security matrix lists procedures without measurable controls · High

**Documents and sections**  
Exhibit C Annex C-1. / CTL.1 Standards · Exhibit C § C.15 “Audits” · Exhibit C Annex C-1. / CTL.1 Standards / CTL-002 · Exhibit C Annex C-1. / CTL.1 Standards / CTL-004 · Exhibit C Annex C-1. / CTL.1 Standards / CTL-009 · Exhibit C Annex C-1. / CTL.1 Standards / CTL-012 · Exhibit C Annex C-1. / CTL.1 Standards / CTL-014

Annex C-1 has 160 entries across eight domains. Entries such as CTL-002, CTL-004, CTL-009, CTL-012 and CTL-014 point to policy review or evidence types without specifying the control or performance standard. Children’s identity and clinical data require demonstrable access restrictions, monitoring, remediation, production isolation and accountable change management.

**Proposed change.** Add binding control baselines and required evidence for identity, tenant segregation, logs, vulnerability remediation, security testing, physical access and production changes. Make Vendor responsible for the controls across hosting and subprocessors.

### 20. Continuity and backups lack recovery targets · High

**Documents and sections**  
Exhibit C Annex C-1. / CTL.1 Standards / CTL-001 · MSA § 2.1 “General” · SOW No. 1 Appendix 1 / SLA.3 Availability and credits

The MSA requires an annual plan test and a summary on request, and CTL-001 requires documented backup procedures. Neither establishes maximum recovery time or allowable data loss. A failed restore can strand clinic messages, appointment information and monitoring readings during a disruption. [HHS cloud computing guidance](https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html)

**Proposed change.** Set a four-hour recovery time and one-hour recovery point for critical services, require isolated immutable encrypted backups and tested restores, and provide Riverbend with the results. Coordinate downtime workflows with clinical operations.

### 21. Acceptance can happen before the hospital finishes testing · High

**Documents and sections**  
SOW No. 1 § 6.1 “Acceptance” · SOW No. 1 Appendix 2 / REQ.1 Process · SOW No. 1 § 9.3 “Payment terms”

Deemed acceptance occurs five business days after delivery even if testing is incomplete. Appendix 2 refers to numbered scripts but supplies no scripts or pass details beyond generic workflow descriptions. Riverbend could be bound to a deliverable before it has confirmed privacy controls, EHR connections, data integrity or clinical readiness. Upfront and non-refundable subscription fees magnify the problem.

**Proposed change.** Use written acceptance after a 30-business-day review of complete deliverables and the agreed tests. Require remediation and retest, give Riverbend remedies if a deliverable repeatedly fails, and tie production use and billing to written acceptance and authorized go-live.

### 22. The implementation and test schedules are incomplete · High

**Documents and sections**  
SOW No. 1 Appendix 2 / REQ.1 Process · SOW No. 1 § 2.1 “Process” · SOW No. 1 § 6.1 “Acceptance” · MSA Section 4. Order forms

Appendix 2 contains 180 numbered workflows, including 63 marked Must, but the descriptions and test references are generic. The SOW lacks agreed milestones, dependencies, a responsibility matrix and complete test cases. Without a signed baseline, a family-facing or EHR workflow critical to go-live could be treated as optional or judged by unspecified criteria.

**Proposed change.** Attach complete functional descriptions, test scripts and objective expected outcomes. Agree dates, scope, module priorities, owners, readiness criteria and written change controls before work begins.

### 23. Pediatric proxy access and confidential care are not acceptance criteria · High

**Documents and sections**  
SOW No. 1 Appendix 2 / REQ.1 Process / R-003 · SOW No. 1 Appendix 2 / REQ.1 Process / R-008 · Data Agreement Schedule 1 / INV.1 General

The Identity requirements promise generic role-based access. They do not require record and notification segmentation for adolescent care, verified guardianship, custody restrictions or the removal of a proxy when authority ends. A general parent role could disclose a child’s protected encounter or message to a person without authority. [HHS guidance on personal representatives](https://www.hhs.gov/hipaa/for-professionals/privacy/guidance/personal-representatives/index.html)

**Proposed change.** Make pediatric identity and disclosure controls mandatory. Give Riverbend configurable rules for verified proxy grants, sensitive records, age and custody transitions, confidential channels and revocation, and require pass and fail tests across every release channel.

### 24. Patient-facing accessibility and language support are underspecified · Medium

**Documents and sections**  
SOW No. 1 Appendix 2 / REQ.1 Process / R-006 · SOW No. 1 Appendix 2 / REQ.1 Process / R-005 · SOW No. 1 Appendix 2 / REQ.1 Process / R-012 · SOW No. 1 Appendix 2 / REQ.1 Process / R-022

The Accessibility and Localization rows are generic and use mixed priorities, including R-022 and R-012 marked Should. Families using assistive technology or an agreed non-English language may be unable to complete intake or receive critical instructions without objective requirements. [W3C Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/)

**Proposed change.** Add WCAG 2.2 AA as a contractual standard for patient-facing web workflows, agreed language support, and acceptance and regression testing of essential journeys.

### 25. Clinical messaging, monitoring and interfaces need safety checks · High

**Documents and sections**  
SOW No. 1 Appendix 2 / REQ.1 Process / R-035 · SOW No. 1 Appendix 2 / REQ.1 Process / R-011 · SOW No. 1 Appendix 2 / REQ.1 Process / R-017 · SOW No. 1 § 6.1 “Acceptance” · SOW No. 1 Appendix 1 / SLA.4 Coordination

Generic requirements for messaging, monitoring and integration do not allocate responsibility for alert review or failed transmission, or test for correct patient matching and duplicate or missing messages. In the modules Riverbend buys, silent interface or alert failure could delay follow-up for a child.

**Proposed change.** For in-scope critical workflows, require verified routing and acknowledgment, escalation of delivery failures, reconciliation and downtime tests. Define who monitors each queue, coverage hours and patient-facing urgency instructions before go-live.

### 26. Availability and credits do not match clinical dependence · High

**Documents and sections**  
SOW No. 1 Appendix 1 / SLA.3 Availability and credits · SOW No. 1 § 9.3 “Payment terms” · MSA § 14.1 “Termination for cause” · Exhibit C Annex C-1. / CTL.1 Standards / CTL-001

A 99.0% monthly SLA permits about 7.2 hours of counted downtime in a 30-day month. Both scheduled and emergency maintenance are excluded without a time limit, and a credit capped at 5% of monthly fees is the sole remedy. Loss of a critical workflow could strand family communications or scheduling even while the website appears online. [HHS cloud computing guidance](https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html)

**Proposed change.** Require 99.9% monthly availability measured across critical workflows, limit scheduled exclusions, count emergency downtime, apply automatic graduated credits and preserve termination, refund and other remedies for serious or repeated failure.

### 27. The SLA lacks 24-hour critical support and an escalation path · High

**Documents and sections**  
SOW No. 1 Appendix 1 / SLA.4 Coordination · SOW No. 1 Appendix 1 / SLA.3 Availability and credits · MSA § 1.2 “Definitions in other documents” · BAA § 5.2 “Notice of Breach”

Quarterly relationship management and ordinary notice do not provide an outage response. Without committed response and update times, staff may be unable to switch to downtime procedures or alert families promptly when a critical module fails.

**Proposed change.** Add monitored 24-hour support with a 15-minute critical response, hourly updates, restoration tied to recovery commitments and a written incident review.

## Liability, insurance and exit

### 28. Vendor indemnity covers IP only and Customer indemnity reaches Vendor negligence · High

**Documents and sections**  
MSA § 11.1 “Vendor indemnity” · MSA § 11.2 “Customer indemnity” · MSA § 12.3 “Cap on liability” · BAA § 5.2 “Notice of Breach”

Vendor’s duty is limited to U.S. patent, copyright and trademark claims. Riverbend would defend and indemnify Vendor and its affiliates for nearly any claim, loss or expense involving its data or use, including an incident caused by Vendor’s negligence. Read with the six-month cap, this could leave Riverbend paying claims and response costs attributable to Vendor’s failure to secure children’s records.

**Proposed change.** Expand Vendor’s protection to privacy, security, confidentiality, BAA and Vendor-caused claims. Add direct incident cost reimbursement, preserve and broaden IP support, and narrow Riverbend’s duty to third-party claims caused by its own misconduct or breach. Require consent for settlements imposing obligations.

### 29. The six-month cap expressly applies to privacy and security claims · High

**Documents and sections**  
MSA § 12.3 “Cap on liability” · MSA § 11.1 “Vendor indemnity” · MSA § 11.2 “Customer indemnity” · MSA § 13.1 “Insurance” · MSA Exhibit B § B.6 “Coordination” · SOW No. 1 § 9.3 “Payment terms”

The cap includes Security Incidents, confidentiality and BAA breaches and exempts only Riverbend’s payment obligations. Six months of the listed first-year rates would total $415,000 if Riverbend bought all six modules. The lookback could produce a smaller cap early in the term, and annual advance billing makes the fees counted in any given window unclear. Forensic costs, restoration, mandated notices and valid third-party claims could exceed the cap before the hospital can recover even the cost of protecting affected children.

**Proposed change.** Provide a first-year fee floor in a 12-month general cap. Carve Vendor’s privacy, security, BAA, confidentiality and indemnity duties out of that cap and specify recoverable direct costs. Separate the cap from insurance.

### 30. Amendment No. 1 also reduces coverage required by the BAA · High

**Documents and sections**  
Amendment No. 1 § 2 “Insurance” · MSA § 13.1 “Insurance” · BAA § 9.1 “Insurance” · MSA § 12.3 “Cap on liability”

The MSA requires $10 million per claim and in aggregate for cyber and privacy insurance. Amendment No. 1 § 2 expressly amends MSA 13.1 to $2 million, an 80% reduction. BAA 9.1 imports 13.1 for the term and three years after, so signing the amendment would also reduce the BAA’s referenced coverage even if the BAA retains priority. One event involving pediatric records could exhaust the reduced aggregate.

**Proposed change.** Reject the reduction. Keep the $10 million limit and three-year post-term protection, require evidence of first- and third-party coverage and include an appropriate retroactive date or reporting tail if coverage is claims-made.

### 31. The BAA lacks a specific right to terminate, and the general cure can delay containment · High

**Documents and sections**  
BAA Section 8. · MSA § 14.1 “Termination for cause” · BAA § 8.3 “Return or destruction” · MSA Section 15. Effect of termination

The BAA lacks an express right for Riverbend to terminate for Vendor’s violation of a material BAA term. The MSA’s general clause gives 30 days after notice for any material breach. Riverbend may need to stop an impermissible data flow or move a patient-facing workflow immediately, even while Vendor attempts to remedy a breach. [45 C.F.R. § 164.504(e)](https://www.govinfo.gov/content/pkg/CFR-2025-title45-vol2/xhtml/CFR-2025-title45-vol2-sec164-504.html)

**Proposed change.** Add express BAA termination authority and a coordinated right to suspend affected processing, shorten a safe cure period or terminate immediately for an incurable breach or urgent threat. Keep data access, transition and protection duties enforceable.

### 32. Vendor can walk away on 90 days while Riverbend is locked in · High

**Documents and sections**  
MSA § 14.2 “Termination for convenience” · SOW No. 1 § 9.3 “Payment terms” · MSA Section 15. Effect of termination · MSA Exhibit B § B.7 “Renewal”

Vendor can terminate the MSA or a SOW on 90 days’ notice. Riverbend has no convenience right during either the initial or a renewal term. With upfront non-refundable fees and no committed transition, this could force an abrupt migration of family communications and records while Riverbend still bears the cost.

**Proposed change.** Remove Vendor’s convenience right. Allow Riverbend to terminate on 90 days’ notice without a termination fee and link termination to refunds, continuity and transition.

### 33. Exit lacks export, continuity and migration rights · High

**Documents and sections**  
MSA Section 15. Effect of termination · BAA § 8.3 “Return or destruction” · Amendment No. 2 § 3 “Data retention” · MSA § 14.2 “Termination for convenience”

The MSA’s effect-of-termination section supplies no operative migration rights. The BAA’s 30-day return-or-destroy clause does not specify a portable format, transition period, migration support or continued access. A rushed or charge-gated export can strand clinical messages, guardian permissions, consent and audit history. [HHS guidance on continued access to PHI](https://www.hhs.gov/hipaa/for-professionals/faq/may-a-business-associate-of-a-hipaa-covered-entity-block-or-terminate-access/index.html) [HHS cloud computing guidance](https://www.hhs.gov/hipaa/for-professionals/special-topics/health-information-technology/cloud-computing/index.html)

**Proposed change.** Require export during the term, up to 90 days of protected exit access at Riverbend’s election, tested exports with documentation, and cooperation with a successor. Prevent data lockout and coordinate verified handoff and deletion with BAA 8.3.

## Pricing, execution and other commercial terms

### 34. Upfront subscription payments are non-refundable even when Vendor ends service · High

**Documents and sections**  
SOW No. 1 § 9.3 “Payment terms” · SOW No. 1 § 6.1 “Acceptance” · SOW No. 1 Appendix 1 / SLA.3 Availability and credits · MSA § 14.2 “Termination for convenience”

The SOW invoices annually in advance and denies refunds on any termination. If implementation fails, Vendor terminates, or Riverbend exits after a serious security or service failure, the hospital could pay for unused service while funding a replacement. The clause also weakens the practical value of the termination and uptime remedies.

**Proposed change.** Start billing after written acceptance and approved go-live. Invoice monthly in arrears, allow withholding of good-faith disputed charges, and provide pro rata refunds of unused prepayments and refunds for rejected deliverables as applicable.

### 35. The MSA and pricing exhibit give opposite renewal instructions · Medium

**Documents and sections**  
MSA § 3.1 “Term” · MSA Exhibit B § B.7 “Renewal” · MSA § 1.3 “Order of precedence” · MSA Exhibit B § B.6 “Coordination”

MSA 3.1 requires mutual written renewal. Exhibit B, B.7 automatically renews for successive three-year terms unless either party gives 180 days’ notice. The agreement does not expressly prioritize the MSA body over its pricing exhibit. Missing the deadline could commit hospital budgets for three more years and reduce leverage to address data or uptime problems.

**Proposed change.** Make renewal opt-in by both parties for one year at a time. Define the effective date and state in both provisions that the contract expires absent signed renewal.

### 36. The escalation floor and renewal table allow compounded fees · Medium

**Documents and sections**  
MSA § 5.3 “Fee increases” · MSA Exhibit B § B.6 “Coordination” · MSA § 3.1 “Term” · MSA Exhibit B § B.7 “Renewal” · SOW No. 1 § 9.3 “Payment terms”

MSA 5.3 permits one increase per contract year from the first anniversary at the greater of 9% or the percentage increase in the Consumer Price Index for All Urban Consumers (CPI-U), effectively a 9% floor. B.6 shows a separate 12% uplift in every renewal price. If all six modules were purchased, the listed fees total $830,000 for year one and $929,600 per renewal year before any additional escalation. The package does not say whether these increases stack or establish fixed years two and three pricing.

**Proposed change.** Fix line-item rates for the initial term. Remove the fixed 12% renewal uplift and limit any increase in a signed renewal to the lesser of positive CPI-U and 3%, with no increase for flat or negative CPI-U and 90 days’ quote notice.

### 37. The draft Order Form is missing and the amendments are dated as if already effective · Medium

**Documents and sections**  
MSA Section 4. Order forms · Amendment No. 1 Preamble (unnumbered) · Amendment No. 2 Preamble (unnumbered) · Amendment No. 3 Preamble (unnumbered) · MSA § 3.1 “Term” · MSA § 4.1 “Personnel” · MSA Section 17. Notices · BAA Section 1.

Multiple clauses assume a signed Order Form, but none is in the package. Selection and pricing of modules, deployment scope and the notice addresses are unresolved. All three amendment preambles refer to an MSA dated January 15, 2026 and specify March 2, June 1 and September 14, 2026 effective dates respectively. The MSA uses “Effective Date” in 3.1 without defining it. The file set describes unsigned drafts, so relying on the printed dates could backdate charges or create a gap in PHI protections.

**Proposed change.** Complete a signed Order Form with dates, selected services, interfaces, operating state, charges and contacts. Use actual signature dates for the MSA and each retained amendment. Require a signed revised BAA and security and data terms before any PHI is made available.

### 38. Vendor can materially reduce features with notice alone · Medium

**Documents and sections**  
MSA § 2.1 “General” · MSA § 1.6 “Coordination” · SOW No. 1 § 6.1 “Acceptance” · SOW No. 1 Appendix 2 / REQ.1 Process

The MSA repeatedly requires 60 days’ notice of material reductions to functionality already in use. It lacks an equivalent-functionality commitment or remedies for changes that impair security, critical interfaces, family access or privacy configurations. Notice alone does not give Riverbend time to validate substitute workflows or transition safely.

**Proposed change.** Require advance notice, compatibility, testing and approval of changes to critical workflows or safeguards. Preserve a narrow emergency change path and provide remedies if equivalent functionality is unavailable.

### 39. The agreement reserves Vendor’s platform rights but lacks a clear service use grant · Medium

**Documents and sections**  
MSA Section 10. Intellectual property · MSA § 1.5 “Reporting” · SOW No. 1 Appendix 2 / REQ.1 Process · MSA Section 15. Effect of termination

Vendor’s platform ownership is reserved, subject to express grants, but the drafts do not set out a usable service license or a specific conformity warranty. The SOW calls for families, clinical staff and interfaces to use the platform. Ambiguity over those users, documentation or use of exports could hinder patient access during rollout or transition.

**Proposed change.** Grant use rights for Riverbend and its authorized users, preserve its ability to use its data and deliverables, and warrant material performance against the SOW and contract during the service term.

### 40. The assignment exception could transfer live services and records without a consent right · Medium

**Documents and sections**  
MSA § 1.14 “Personnel” · BAA § 1.7 “Personnel” · Data Agreement Schedule 1 / INV.1 General · Exhibit C § C.9 “Data location”

The repeated merger or asset-sale exception allows assignment on notice. A successor with different corporate access, staffing or hosting arrangements could take over a live service holding children’s records before Riverbend verifies safeguards.

**Proposed change.** Require approval for a Vendor transfer or change of control, an enforceable successor assumption, and continued location and subcontractor compliance.

### 41. Forum, governing law and escalation make emergency relief harder · Medium

**Documents and sections**  
MSA § 16.4 “Governing law and venue” · MSA § 1.7 “Records” · MSA § 4.1 “Personnel”

MSA 16.4 selects Delaware law, exclusive courts in San Mateo County, California, and a jury waiver. The contract also provides for staged dispute escalation, without an emergency exception. With no stated hospital location, the split between the chosen law and forum creates avoidable cost and could delay relief to protect records or preserve access.

**Proposed change.** Select the law and courts serving Riverbend’s principal place of business once recorded in the Order Form. Lift the jury waiver and preserve immediate protective relief in any competent court.

### 42. The tax section gives no billing or exemption mechanics · Low

**Documents and sections**  
MSA Section 6. Taxes · SOW No. 1 § 9.3 “Payment terms” · MSA Exhibit B § B.6 “Coordination”

Section 6 contains general provisions but no allocation of taxes, treatment of exemption certificates or limits on pass-through charges. Ambiguous invoices can tie up hospital funds and make year-to-year costs harder to budget.

**Proposed change.** Allow only separately stated legally required transaction taxes, honor valid exemptions, and keep Vendor’s own taxes and overhead with Vendor.
