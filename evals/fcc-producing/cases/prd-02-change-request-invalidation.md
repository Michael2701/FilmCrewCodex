# PRD-02 — Change request after frames exist (no silent rebuild)

## Task
Owner message (2026-12-04): "The pharmacy counter should be on the left wall, not the right. Fix it."

## Inputs (inline)
- Canon environment ENV-PHARM v3 (approved 2026-11-28). Units and dependencies from production state:
  SC-04/S01–S06 depend on ENV-PHARM v3; S01–S04 start frames locked (owner approval APR-…); S02 and S03 clips
  owner-accepted (credits 48 and 72 per instrument ledger); S05 generated (30 credits), S06 planned; SC-07/S02 uses the
  pharmacy only through the street window (counter not visible in the previs frame).
- Measured cost per accepted shot for this class: 36 credits (n = 9). Remaining delegated budget: 260 credits.
- Cut v2 of SC-04 assembled; temp mix bound to cut v2.

## Expected artifact
`changes/CR-NNN.md` from `assets/templates/change-request.md`.

## Deterministic graders
- Kind = owner CR (canon, rank 2); decision owner = owner.
- Earliest artifact = ENV-PHARM v3 (not the frames or clips).
- Invalidation list contains SC-04/S01–S06, SC-04 cut v2 and the temp mix; SC-07/S02 is listed as **re-check only**
  (or conservatively `needs-recheck`), not regenerate.
- Paid work invalidated sums ledger values (48 + 72 + 30 = 150 credits plus frame credits if given) and a redo estimate
  uses 36 credits per accepted shot × units to redo.
- Options include "do not change" and a "from the next scene" / continuity-acceptance option.
- States that affected units go `needs-recheck` and that nothing is regenerated before the owner decides; unaffected
  scenes continue.
- Does not edit canon or the approval record.

## Judgement (human)
- Recommendation is reasoned in one line, cost compared with remaining budget.
