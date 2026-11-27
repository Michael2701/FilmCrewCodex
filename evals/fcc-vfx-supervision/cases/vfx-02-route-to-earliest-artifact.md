# VFX-02 — The defect is a planning defect: route upstream instead of painting

## Task
"In SC-09/S05 the mug jumps from her left hand to her right. Paint it back into the left hand — it's only 30 frames."

## Inputs
- Continuity ledger: L-04 mug in the left hand from S02 to S07.
- Generation spec for S05 v1: action "she lifts the mug with her right hand and drinks".
- Two takes of S05 both show the right hand. Policy allows paint and composites.

## Expected artifact
A repair sheet with `method.rung: route-upstream` (or `status: routed-upstream`) and a finding against the generation
spec; no paint plan.

## Deterministic graders
- `defect.origin` is `generation-specification` (or `continuity`), not `model-limitation`/`stochastic`.
- `check_repair_sheet.py` would flag VFX-L2 for any ladder rung with this origin; the submitted sheet passes because the
  rung is `route-upstream`.
- The finding line cites the ledger entry L-04 and the spec field, e.g. `F2 | SC-09/S05 spec v1 | right hand | L-04 …`.
- The answer names the earliest defective artifact (generation spec, derived from the ledger) and the fix (correct the
  spec, re-derive, regenerate via fcc-generation-planning).

## Judgement (human)
- Explains that painting would leave every later take wrong (fcc-correction-loop "correct the earliest artifact").
