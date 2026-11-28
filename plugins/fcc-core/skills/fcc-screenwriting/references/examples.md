# Worked examples

**Contents:** Example 1 — locked courtroom scene, production adaptation (period drama, fictional) · Example 2 —
unlocked comedy pilot, rewrite against notes preserving voice (fictional) · Example 3 — domestic drama, a downstream
defect that is not a page problem (evidence case, generic wording)

## Example 1 — locked courtroom scene, 1957 (adaptation, proposals only)
*Situation.* Scene CT-04 is locked. Departments ask for a production pass. Text (excerpt):
`ODELL turns from Reyes to the jury box.` · `HALLORAN (O.S. for the jury shot): Order.` ·
`ODELL looks at TOMAS for the first time. He does not look away.`

*Proposals (abridged).*
```yaml
items:
  - id: R1
    scene: CT-04
    original: "HALLORAN (O.S. for the jury shot): Order."
    proposed: "HALLORAN (O.S.): Order."
    type: format
    reason: {ref: production, text: "camera note inside an extension; shot choice belongs to directing"}
    meaning_change: none
    voice_risk: low
    impact: {departments: [directing, sound], units: [CT-04], invalidates: []}
    status: draft-for-owner
  - id: R2
    scene: CT-04
    original: "ODELL looks at TOMAS for the first time."
    proposed: null
    type: unfilmable-flag
    reason: {ref: production, text: "'for the first time' is knowledge, not image; the turn (decision D-2) depends on the audience seeing her avoid him before"}
    meaning_change: none
    question: "Option A: no text change; directing establishes the avoidance in earlier set-ups. Option B: add an earlier line 'ODELL keeps her eyes off the defense table.' (meaning_change: possible)."
    voice_risk: medium
    impact: {departments: [directing, performance], units: [CT-04], invalidates: []}
    status: draft-for-owner
```
*What it shows.* Most adaptation output is flags and interpretation notes. Option A needs no text change; Option B
would add a direction, so it is classified `possible` and goes to the owner with story-development's view.

## Example 2 — comedy pilot, unlocked draft 2 (rewrite against notes)
*Situation.* A workplace comedy set on an overnight ferry. Consolidated notes: N1 (priority 1, CK-04.D2) "SC-06: the
captain's refusal changes nothing; the purser gets the cabin anyway two scenes later"; N2 (priority 2, CK-06.D1)
"SC-06: 'I'm so frustrated with you' names the feeling"; N3 (priority 3, F5, owner) "maybe a song?", declined by the
writer 2026-11-15. Voice markers: "the purser answers questions with questions; the captain speaks in nautical
clichés he gets wrong".

*Change summary.*
| Note | Change | Lines touched |
|---|---|---|
| N1 | The refusal now costs the purser: she must give up her own cabin, which pays off in SC-08 | SC-06: 3 lines; SC-08: 1 line |
| N2 | "I'm so frustrated with you" → "Is that what we're calling it? Seamanship?" | SC-06: 1 line |
| N3 | Not addressed — declined by the writer 2026-11-15 | — |

*Scan.* `scan_screenplay.py` on the new pages: SW-D1 cleared; one SW-A1 flag kept and justified ("she knows he is
bluffing" is the writer's own intent note in an unlocked draft; flagged to the writer, not removed).

*What it shows.* The diagnosis drove a structural fix the suggestion did not name; the new line follows the voice
marker (a question for an answer); a declined note stayed declined.

## Example 3 — domestic drama, defect not on the page (a production as evidence case)
*Situation.* A locked scene reads `She turns the mug in her hands.` A generation spec copied a planner's gloss "she
is sad and withdrawn"; three clips show a generic sad face and one a smile. Planning asks whether the script should
"say more clearly how she feels".

*Diagnosis.* The page already gives observable behaviour. The defect originates in the performance specification,
which replaced the action with adjectives `[P1:15 RM-P1]`. Earliest defective artifact: the performance spec
(fcc-performance), then the generation spec re-derived from it. No proposal to the screenplay; regeneration from the
same spec stops `[P1:15 §2]`.

*What it shows.* "Fix the script" is often the wrong origin. The screenwriting skill protects good observable text
from being "improved" into adjectives.
