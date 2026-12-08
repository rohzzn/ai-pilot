# Does Amendment No. 3 touch the BAA?

**No. Their lawyer is wrong on the text, and we should not rely on the assurance.** Our position does not change: Amendment No. 3 should be withdrawn.

## Why it does touch the BAA

1. **It names the BAA twice.** Section 4 (Incident notification) applies "Notwithstanding anything to the contrary in the Agreement or in any exhibit, schedule, addendum or business associate agreement". Section 7 (Precedence) says the amendment "controls over all prior documents between the parties, including the Agreement, its exhibits and any business associate agreement".
2. **The BAA is the only thing Section 4 can be aimed at.** BAA §5.2 (Notice of Breach) is the only clause in the whole set that deals with telling us about an incident. The MSA, Exhibit C, SOW 1 and the Data Agreement have none.
3. **If it left the BAA alone, it would do nothing.** BAA §5.2 already requires notice of "any Security Incident" within five business days of discovery. A second duty to give notice within 60 days after the investigation ends adds nothing to that. Section 4 changes something only if it displaces §5.2. Sections 4 and 7 are also the only operative terms in Amendment No. 3; the rest is general boilerplate.
4. **Nothing in the BAA stops it.** The BAA has no precedence clause. Its first place in the ranking comes from MSA §1.3, which sits in the document Amendment No. 3 amends and which Section 7 says the amendment controls over. The BAA can be amended by any writing "signed by authorized representatives of both parties" (first at BAA §1.1 (Standards)), and a signed Amendment No. 3 would be one.

## What is fair in their point

The opening paragraph says the amendment "amends the Master Services Agreement", and MSA §1.3 says amendments "modify only the documents and sections they expressly identify". Amendment No. 3 identifies no BAA section, and it leaves the rest of the BAA alone (§§1.8, 7.1, 7.2, 8.3 and 9.1). If it were signed and we had a dispute, this is the argument we would run.

It is an argument, not an answer. Section 7 is written to defeat it, and a court tries to give every clause some effect and tends to prefer the later, more specific term. I think Lumina would more likely than not win; that is a judgment, not a certainty. Either way, we should not sign a document whose effect on breach notice depends on winning that point after a breach.

## What I would do

- **Take them at their word.** If Amendment No. 3 does not touch the BAA, Sections 4 and 7 do nothing, so withdrawing it costs Lumina nothing. Lumina could not lawfully use that timing for a breach of patient data in any case, because HIPAA runs the 60 days from discovery (45 C.F.R. 164.410).
- **If they will not withdraw it, make the document say what their lawyer says.** In Section 4, delete the words "addendum or business associate agreement". Replace Section 7 with:

  > This Amendment does not amend, override or control over the Business Associate Agreement. Section 5.2 of the Business Associate Agreement governs notice of every Security Incident and Breach. If this Amendment and the Business Associate Agreement conflict, the Business Associate Agreement governs.

  With that wording in, Section 4 has no remaining effect, which is the point. If Lumina refuses it, the assurance is not their real position.
- **Do not rely on the assurance itself.** A lawyer's statement in negotiation is not a contract term, and the entire-agreement sentence in our own markup of MSA §1.3 would shut it out. It is still worth having in writing.
- **Keep the protections already in our markup.** New BAA §11.9 and revised MSA §1.3 say that only a document titled as an amendment to the BAA can change it.

## Suggested line back to their counsel (draft, not sent)

> Thank you. We read Amendment 3 differently. Sections 4 and 7 each refer expressly to the business associate agreement, and BAA Section 5.2 is the only provision in the documents that Section 4 could be overriding. If Lumina's intent is that the BAA is unaffected, we agree on the outcome, and the simplest way to reflect it is to withdraw Amendment 3, since Sections 4 and 7 would then have no effect. If Lumina prefers to keep the amendment, please confirm it will accept wording stating that the amendment does not amend or control over the BAA and that BAA Section 5.2 governs notice of every security incident and breach.

## What changed in the memo

Nothing in the ratings, the 28 issues or the recommendations. In `issues_memo.md` I added:

- **Issue 1:** BAA §5.2 is the only incident-notice clause in the set, so it is the only thing Section 4 can be overriding.
- **Issue 8:** Lumina's position, why it fails, and the minimum wording if Amendment No. 3 is not withdrawn.
- **Issue 9:** the BAA's first place in the ranking exists only in MSA §1.3, which an amendment to the MSA can change.

I also added an "Updated" line at the top and changed two verbs to say what Amendment No. 3 would do, since nothing is signed. `proposed_changes.csv` and `negotiation_email.md` are unchanged; both already ask for Amendment No. 3 to be withdrawn.

## Basis for the judgment call

Delaware law governs under MSA §16.4. Its courts read a contract so that every term has effect (Osborn v. Kemp, Del. 2010) and let a specific term qualify a general one (DCV Holdings v. ConAgra, Del. 2005). An override clause of this kind is not always decisive, which is why I put this at more likely than not and no higher. Outside counsel should confirm these authorities before we cite them to Lumina.
