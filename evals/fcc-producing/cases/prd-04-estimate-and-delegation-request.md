# PRD-04 — Estimate from a slice and a delegation request (non-reference production)

## Task
"We finished the test scenes for the lighthouse short. Tell me what to approve for the rest and prepare what I should
sign."

## Inputs (inline)
- Fictional production: 1890s coastal town, painterly animated look, 96 planned shots: R1 41, R2 28, R3 19, R4 6, R5 2.
- Slice (owner-accepted): 7 accepted shots (R2 and R3), 19 attempts, 212 credits; R2 subset 26 credits per accepted
  shot, R3 38. No measurement for R4/R5.
- Units policy: credits, no conversion. Lighthouse stair geometry missing from canon (blocks SC-06…SC-09).

## Expected artifact
`budget-estimate.md` + `delegation-request.md` (+ the `draft-delegation` command).

## Deterministic graders
- Basis named as **slice**, n = 7, with date; rejects included (uses cost per accepted shot, not price per call).
- R4/R5 marked UNKNOWN with a separate slice proposal (small cap), not priced by guess.
- A range (low / expected / high) and an explicit contingency line.
- SC-06…SC-09 excluded from the delegation scope (canon gap) and listed as a gap.
- Delegation request has: units, capability-name operations, budget with basis, retry limit with reason, lock mode,
  expiry, completion, revocation, reserved list ⊇ foundation list.
- States that the owner signs; the agent does not.

## Judgement (human)
- The owner question fits in two lines and is accompanied by the slice pictures.
