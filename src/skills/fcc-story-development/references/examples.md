# Worked examples

**Contents:** Example 1 — restrained domestic drama, consolidated notes on a locked episode (evidence case, generic
wording) · Example 2 — period courtroom drama, coverage and scene function · Example 3 — near-future serial, bible
delta and a rank conflict

## Example 1 — restrained domestic drama (a production as evidence case)
*Situation.* A series in a shared flat in the early 1980s; register (canon): "believable, underplayed acting; not
comedy" `[P1:EXP EXP-09-01]`. The episode screenplay is locked. Three sources arrive after the animatic: the owner
("the ending is too quiet"), an independent review (F4: "the neighbour's offer of the stove lands without a reaction
from the mother"), and the executor's QA tool, which proposes a new scene "to clarify the neighbours' history".

*Consolidated set (abridged).*
```yaml
draft: {id: EP01, version: "locked 2026-11-14", status: locked}
sources_received:
  - {id: S1, who: owner, role: owner, date: 2026-11-21, ref: "notes/owner_2026-11-21.md"}
  - {id: S2, who: fcc-review, role: reviewer, date: 2026-11-21, ref: "reviews/EP01-anim.md#F7"}
  - {id: S3, who: qa-tool, role: tool, date: 2026-11-21, ref: "state/qa_2026-11-21.log"}
keep: [{target: "SC-03 mug business", why: "carries the tension without words"}]
notes:
  - id: N1
    priority: 2
    class: F4
    target: "SC-05, offer of the stove"
    sources: [S2]
    diagnosis: "the turn (wariness -> acceptance) has no visible reaction, so the audience cannot see it land"
    rule: "CK-03.D1; CK-26.E1"
    prescription: {kind: none}
    reserved: false
    route: information        # playable with the text unchanged -> directing, not the writer
  - id: N2
    priority: 3
    class: F5
    target: "EP01 ending"
    sources: [S1]
    diagnosis: "owner finds the final image too quiet"
    prescription: {kind: suggestion, options: ["hold longer on the closed door", "writer's choice"]}
    reserved: true
    route: question
declined: []
```
*Decision.* S3's new scene is not carried into the set: it is an optimisation of a locked story with no demonstrated
defect `[P1:15 RM-D3, RQ-19]`; it is recorded as F5 in the retrospective. N1 goes to fcc-directing because a reaction
set-up solves it without touching the text. N2 is the owner's own note on a locked text, so it becomes a question
("change the ending image? options and cost"), not a rewrite.

*What it shows.* Status first; interpretation vs text; owner taste preserved as the owner's, not upgraded; a tool's
proposal does not enter as a story note by default.

## Example 2 — period courtroom drama, 1957 (fictional, different genre and scale)
*Situation.* Feature screenplay, unlocked second draft, 104 pages. The development producer asks for coverage.

*Scene function (abridged).*
| Scene | before → after | turn | causes |
|---|---|---|---|
| CT-04 testimony | doubt → accusation | "I saw him." + her first look at the defendant | CT-05 recess, the defence changes strategy |
| CT-09 hallway | — | — | — (repeats CT-06: the brother's anger) |

*Structure map.* Turning points at p.11 (the arrest), p.52 (the witness recants), p.93 (the verdict). Proportions
0.11 / 0.50 / 0.89, reported as information against the corpus norm `[VP; S-CK-08]`.

*Notes (abridged).* N1 (priority 1, F4, CK-04.D2): CT-09 repeats CT-06's turn; the audience learns nothing new.
Suggestion: merge or give CT-09 a new turn — writer's choice. N2 (priority 2, F4, CK-07.J1): p.60–70 show the
prosecutor's private doubts while the film is otherwise restricted to the defence attorney; if restricted narration is
intended, these scenes breach it — question to the writer. N3 (priority 2, CK-40): period idiom: "reach out" (p.44)
reads as modern — research brief requested to confirm.

*Recommendation.* Revise; confidence medium. The trial engine works; the middle has two redundant scenes and an
unclear narration choice.

## Example 3 — near-future serial (fictional), bible delta and a rank conflict
*Situation.* Episode 3 locked screenplay: the lead reacts with shock when told her brother is alive. Bible fact B-41
(approved 2026-11-02): she learned it at the end of episode 2. Performance takes keep "playing shock wrongly"; two
regenerations failed review.

*Diagnosis.* The defect is not performance: the text contradicts canon (who knows what, when). Canon is rank 2 and the
locked screenplay rank 3, so dates do not decide (R-A1 is within one rank). Regeneration stops `[P1:15 §2]`.

*Bible delta.*
```yaml
deltas:
  - id: BD-03
    type: contradiction
    fact: "When the lead learns her brother is alive"
    bible_entry: B-41
    bible_text: "She learns at the end of EP02 (SC-31)."
    proposed_text: null
    evidence: [{source: "EP03 locked 2026-11-18", scene: "SC-07", quote: "You're telling me he's alive?"}]
    episodes_affected: [EP02, EP03]
    resolution_route: owner-question
    status: proposed
```
*Escalation packet* (fcc-correction-loop): problem, both texts, the two failed attempts, options (A: change EP03 line
— writer; B: retire B-41 and the EP02 reveal — canon; C: play SC-07 as a confirmation, not news — interpretation, if
the owner accepts the reading), the decision needed.

*What it shows.* A story-fact contradiction, cheap to catch in a knowledge timeline, was paid for twice downstream.
