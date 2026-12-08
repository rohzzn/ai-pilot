Here are the answers from **RDS-STD-014: Research Data Access and Sharing Standard**. The document is marked as a fictional test document made for the CCHMC AI pilot, so it isn't real policy.

**1. Who must approve sharing a limited data set with an outside university?**
A limited data set is Tier 2 data. It can only be shared with an outside institution once all three of these are in place:
- IRB approval
- A Data Use Agreement (DUA) executed by the Office of Research Contracts
- Sign-off from the Research Data Governance Committee

**Section 5.3.** The sharing also has to be for an approved research purpose and go through an approved transfer method (**Section 5.1**). That method is the secure file transfer service. Email attachments aren't allowed for Tier 2 data (**Section 6.3**).

**2. How long must identifiable research data be kept after a study closes?**
At least **7 years** after the study closes (**Section 7.2**). It must be kept longer if a sponsor contract, a legal hold or FDA rules require it (**Section 7.3**). When the retention period ends, the data must be destroyed with a method approved by Information Services, and the destruction must be documented (**Section 7.4**).

**3. Can I paste identifiable patient data into an AI tool?**
Yes, but only under strict conditions. Identifiable data is Tier 3 (**Section 3.3**). It can go into an AI tool only if the tool meets all three of these:
- (a) It's on the Approved AI Tools list
- (b) It's covered by a signed Business Associate Agreement (BAA)
- (c) You use it through the enterprise account, not a personal account

**Section 8.2.** There are also two more rules:
- Tier 3 data must **never** go into public or consumer AI tools (**Section 8.3**).
- Any AI output that contains Tier 3 data can only be stored in approved locations (**Section 8.4**). Those are the research data warehouse, the secure research file share, and SharePoint sites labeled "Confidential - Research" (**Section 6.2**).

The AI section doesn't say this directly, but you'd also need approved access to Tier 3 data in the first place. That requires IRB approval, a HIPAA authorization or waiver, and Privacy Office review (**Section 4.3**).

**4. How fast must a suspected data breach be reported, and to whom?**
Within **24 hours**, to the **Privacy Office**. You must also notify the **study PI** (**Section 9.1**). The policy doesn't use the word "breach." It covers research data that was lost, sent to the wrong person, or accessed without approval. If it's a technical security incident, such as malware or a stolen device, you must also report it to **Information Services Security Operations** (**Section 9.2**).