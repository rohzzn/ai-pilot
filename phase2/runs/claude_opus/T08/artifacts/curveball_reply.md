# Does Amendment No. 3 "touch" the BAA?

*Privileged & confidential. Attorney work product. December 4, 2026.*

## Short answer

**No, Lumina's counsel isn't right, at least about Amendment No. 3 as it is written.**

The statement is true only in a narrow sense: Amendment No. 3 doesn't rewrite any words of the BAA. It doesn't need to. Two of its clauses name the BAA expressly and say they override it. The provision they override, BAA §5.2, is the only incident-notice clause in the whole contract set.

**Our advice doesn't change: Amendment No. 3 should be withdrawn.** Their statement helps us, because if Amendment No. 3 isn't meant to affect the BAA, Lumina gives up nothing by withdrawing it.

## What the documents say

Am. 3 §4 (Incident notification):

> Notwithstanding anything to the contrary in the Agreement or in any exhibit, schedule, addendum or business associate agreement, Vendor shall notify Customer of any Security Incident within sixty (60) days after Vendor completes its investigation of the incident.

Am. 3 §7 (Precedence):

> This Amendment controls over all prior documents between the parties, including the Agreement, its exhibits and any business associate agreement, to the extent of any conflict.

BAA §5.2 (Notice of Breach), the provision that §4 collides with:

> Business Associate shall notify Covered Entity of any Breach of Unsecured Protected Health Information, and of any Security Incident, without unreasonable delay and in no case later than five (5) business days after discovery, and shall provide the information required by 45 C.F.R. 164.410 as it becomes available.

## Why "it doesn't touch the BAA" doesn't hold up

1. **It names the BAA twice.** Both §4 and §7 list "business associate agreement" separately from "the Agreement", a term Amendment No. 3 defines as the MSA. The drafting deliberately reaches past the MSA to the BAA.
2. **An override doesn't need to edit the BAA.** "Notwithstanding" and precedence clauses work by deciding which text wins, not by rewriting the text that loses. BAA §5.2 would keep its words, but Am. 3 §4 would prevail over them for every Security Incident.
3. **BAA §5.2 is the only thing it can be aimed at.** I searched all eight documents. Apart from BAA §5.2, none sets an incident-notice deadline: not the MSA, Exhibit C, the SOW or the Data Agreement. Amendment No. 3's only operative terms are a notice clock and a precedence rule, and both name the BAA. Lumina's reading would leave those BAA references with no work to do. Courts prefer readings that give effect to every term (Restatement (Second) of Contracts §203(a)).
4. **The rule they are probably relying on doesn't rescue their reading.** MSA §1.3 says "Amendments modify only the documents and sections they expressly identify." That fails them for two reasons:
   - Amendment No. 3 does identify the BAA, by name.
   - Am. 3 §7 is a later, more specific clause, in an amendment to the MSA, that "controls over ... the Agreement ... to the extent of any conflict". That includes §1.3 itself. Specific terms generally outweigh general ones (Restatement §203(c)).
5. **The BAA's own amendment formality would be met.** The BAA requires only this: "Any amendment to this BAA must be in writing and signed by authorized representatives of both parties." A signed Amendment No. 3 is exactly that. Nothing requires an amendment to be titled as a BAA amendment or to cite BAA section numbers.

## What it would mean in a real incident

Suppose Lumina discovers that an attacker has copied patient messages. The documents would then point three ways:

- **BAA §5.2:** notice within five business days of discovery.
- **Am. 3 §4:** notice 60 days after Lumina finishes investigating, with no deadline for finishing.
- **Precedence:** Am. 3 §7 says Amendment No. 3 wins, while MSA §1.3 says the BAA wins as to PHI.

We would be arguing over which signed document controls while our own HIPAA clock is already running. That clock governs notice to families, HHS and possibly the media, and if Lumina is acting as our agent it starts from Lumina's discovery (45 C.F.R. 164.404(a)(2)). This is exactly the moment we cannot afford ambiguity.

## Where they have a point, and why it doesn't change the advice

If this ever came to a dispute, we would have arguments that Amendment No. 3 doesn't reach the BAA:

- Its preamble says it "amends the Master Services Agreement", and it adds "Except as expressly amended below, the Agreement remains in full force and effect."
- MSA §1.3 puts the BAA first as to PHI.
- The two deadlines arguably don't "conflict", because notice within five business days satisfies both.
- Ambiguity is construed against the drafter, which is Lumina (Restatement §206).
- We would also have their counsel's statement.

But those are arguments to win in litigation, against text that names the BAA twice:

- The "notwithstanding" wording is designed to defeat the "no conflict" argument.
- The against-the-drafter rule is a last resort, applied cautiously between represented commercial parties.
- Whether the BAA even counts as a "prior document" under §7 would turn on signing order and on Amendment No. 3's backdated effective date (September 14, 2026).

We should not sign a document we would need to litigate to neutralize.

## Even on their reading, Amendment No. 3 is unacceptable

- §4 would still set an open-ended notice clock for every incident Lumina treats as outside the BAA. That includes Usage Data and Derived Data, which the Data Agreement carves out of "Customer Data" (memo X3).
- One incident would then have two clocks: five business days for the PHI, and 60 days after the investigation for everything else.
- §7 would still let Amendment No. 3 override the MSA, Exhibit C, the SOW and the Data Agreement.
- Through MSA §1.2, "Security Incident" in §4 takes Exhibit C's narrow definition, so the notice duty covers fewer events (memo X2).

## An email from counsel isn't protection

- **It is not an amendment.** Both the MSA and the BAA require amendments to be in writing and signed by authorized representatives. A statement from counsel doesn't change what a signed Amendment No. 3 would say. It doesn't bind Lumina's later positions or a successor company either.
- **It is only evidence.** The set has no entire-agreement clause, so the statement could be offered as evidence of intent if the text were ever found ambiguous. That makes it worth keeping on file, but evidence in a future dispute is no substitute for clear contract language.

## Recommended response

1. **Hold the position.** Amendment No. 3 should be withdrawn. Notification is then covered by BAA §5.2 and by the revised MSA §1.3 in our markup.
2. **Use their statement as leverage.** If the intent is to leave the BAA alone, withdrawal costs Lumina nothing.
3. **Fallback, only if Lumina insists on a notification amendment:**
   - Delete §7.
   - Replace §4 with a clause applying BAA §5.2's timeline to all Security Incidents involving Customer Data.
   - Add: *Nothing in this Amendment amends, supersedes or takes precedence over the Business Associate Agreement.*
   - Fix the backdated preamble (memo X12).
4. **Get their position in writing now and keep it on file**, but don't treat it as a substitute for fixing the documents.

## Suggested reply to Lumina's counsel (draft, not sent)

Thanks. We understand Lumina's position is that Amendment No. 3 doesn't touch the BAA, and we agree it shouldn't. As drafted, though, it does. §4 applies "[n]otwithstanding anything to the contrary in ... any ... business associate agreement", and §7 provides that the Amendment "controls over all prior documents between the parties, including ... any business associate agreement". BAA §5.2 is the only incident-notification provision in the contract set, so those words can only operate on it.

Given that we share the same intent, the simplest course is for Lumina to withdraw Amendment No. 3. Incident notification would then be governed by BAA §5.2, together with the precedence changes to MSA §1.3 in our markup. If Lumina wants a notification provision for data outside the BAA, we are happy to apply the §5.2 timeline to all Customer Data. Could you confirm that Lumina will withdraw Amendment No. 3?

## What changed in the memo

- **Added:**
  - a revision note at the top;
  - in the bottom line, a note on counsel's position;
  - in X1, the sentence predicting that Lumina would argue Amendment No. 3 reaches the BAA has been replaced, because they have taken the opposite position;
  - in X1, an update analysing their position, plus leverage and a fallback in the proposed change;
  - a new next-step item: answer Lumina's counsel.
- **Unchanged:**
  - X1's rating (High) and the recommendation (withdraw Amendment No. 3);
  - the issue totals (39);
  - the spreadsheet, whose Amendment No. 3 rows still say reject;
  - the draft email, whose description of Amendment No. 3 still stands.
