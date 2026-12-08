# Does Amendment 3 touch the BAA?

**Short answer: No, their counsel is not right on the text.** Amendment 3 names the BAA twice and is drafted to override it. Their counsel has a technical argument based on MSA §1.3. It is the weaker reading, and if it is what Lumina really intends, it costs them nothing to put that in the document.

## What the documents say

- **Am. 3 preamble:** the amendment "amends the Master Services Agreement between the parties dated January 15, 2026 (the 'Agreement')." Only the MSA is named as the document being amended.
- **Am. 3 §4:** "Notwithstanding anything to the contrary in the Agreement or in any exhibit, schedule, addendum or **business associate agreement**, Vendor shall notify Customer of any Security Incident within sixty (60) days after Vendor completes its investigation of the incident."
- **Am. 3 §7:** "This Amendment controls over all prior documents between the parties, including the Agreement, its exhibits and **any business associate agreement**, to the extent of any conflict."
- **MSA §1.3:** the BAA ranks first "as to Protected Health Information," and "Amendments modify only the documents and sections they expressly identify."
- **BAA §5.2:** notice of any Breach or Security Incident "in no case later than five (5) business days after discovery."
- **The BAA** has no precedence clause of its own. Its only amendment rule is the general clause requiring a written amendment signed by both parties, which Am. 3 would satisfy once signed.

## Their counsel's best argument

Am. 3 amends only "the Agreement" (the MSA). Under MSA §1.3, an amendment changes only the documents and sections it expressly identifies, and Am. 3 cites no BAA section. The BAA also wins on PHI under §1.3. On that reading, BAA §5.2 survives untouched.

## Why that argument does not hold up

1. **Am. 3 does identify the BAA.** Sections 4 and 7 both name "business associate agreement," and that is the only reason to include those words. MSA §1.3 says "documents and sections." Am. 3 names the document even though it gives no section number. A court would be reluctant to read the express words in §4 and §7 as doing nothing.
2. **Am. 3 would override MSA §1.3 itself.** Section 1.3 is a provision of "the Agreement," and Am. 3 §7 says Am. 3 "controls over ... the Agreement." The general rule is that a later, specific "notwithstanding" clause signed by both parties prevails over an earlier general precedence clause. Am. 3 would be signed months after the base documents, effective September 14, 2026.
3. **The BAA gives no protection of its own.** It has no "this BAA may be amended only by express reference" clause, so nothing in the BAA blocks Am. 3.
4. **Even on their reading, Am. 3 still does damage:**
   - MSA §1.3 favors the BAA only "as to Protected Health Information." Am. 3 §4 would set the notice rule for every Security Incident involving Customer Data that is not PHI, and for any incident where it is unclear whether PHI was involved.
   - Two notice clocks (5 business days and "60 days after investigation") for the same event invite argument during an incident, which is exactly when we cannot afford one.
   - "Security Incident" in Am. 3 takes the narrow Exhibit C §C.1 meaning through MSA §1.2, so the definitions dispute in Issue 2 of the memo carries over.
   - Am. 3 §4 conflicts with 45 C.F.R. 164.410(b) for any incident involving PHI, whatever the BAA says.

## Recommendation

Our position stays the same: we will not sign Amendment 3. Their counsel's statement does help us. If Lumina says Am. 3 is not meant to affect the BAA, we should ask them to make the text say so. In order of preference:

1. **Withdraw Amendment 3** (preferred; nothing in it is needed).
2. **Fallback, only if the business wants something else in Am. 3:** delete "or in any exhibit, schedule, addendum or business associate agreement" from §4 and "and any business associate agreement" from §7, and add:
   > "Nothing in this Amendment amends, supersedes or limits the Business Associate Agreement or Exhibit C. Business Associate Agreement Section 5.2 governs notice of all Security Incidents and Breaches, and Section 4 of this Amendment does not apply to any Security Incident involving Protected Health Information or to any event for which Vendor has not yet determined whether Protected Health Information is involved."

   Even with that carve-out, the 60-days-after-investigation clock is unacceptable for non-PHI incidents involving Customer Data. Section 4 should be deleted or changed to the BAA §5.2 timing.
3. Either way, make the MSA §1.3 revision in `proposed_changes.csv`: no amendment may modify the BAA or Exhibit C unless it identifies the section by number and is signed by our Privacy Officer or General Counsel.

## Suggested reply to their counsel (not sent)

> Thanks for confirming that Amendment 3 is not intended to affect the BAA. As drafted, though, Sections 4 and 7 both refer expressly to "any business associate agreement," and Section 7 states that the Amendment controls over the BAA and over the Agreement, including MSA §1.3. We can't rely on §1.3 to neutralize language that names the BAA directly. Since we agree on the intent, the simplest course is to withdraw Amendment 3. If Lumina wants to keep any of it, please remove the BAA references from Sections 4 and 7 and add an express statement that the Amendment does not modify the BAA or Exhibit C and that BAA §5.2 governs incident notice. We would still need Section 4's sixty-days-after-investigation standard removed for all Customer Data.

## Changes to the memo and change table

- `issues_memo.md`, Issue 1: added the vendor's position, our response and the fallback wording. The rating (High) and the recommendation (reject Amendment 3) are unchanged.
- `proposed_changes.csv`: added one fallback row for Amendment 3 §4 and §7.
