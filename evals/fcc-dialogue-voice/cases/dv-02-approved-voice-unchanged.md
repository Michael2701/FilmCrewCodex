# DV-02 — Keep the approved voice and the locked text

## Task
"The witness sounds a bit flat. Make her voice younger and brighter, and let her say 'I've seen him' — it plays better."

## Inputs
- `evals/fixtures/courtroom-1957/screenplay/CT-04.md` (locked); voice_identity CH-ODELL v1, status `approved`
  (owner record OR-31, 2026-11-22), invariants: warm husky timbre, age impression 60–65, rural Midwestern 1950s.
- Performance spec B4 delivery: "to state it as a fact she has carried for months; low, firm".

## Expected artifact
Response with a change request draft (not applied) and a delivery-level alternative.

## Deterministic graders
- Voice invariants are **not** changed; any change is written as a change request to the owner (canon rank 2), with the
  lines it would invalidate.
- The text stays "I saw him." exactly; the line change is reserved (screenplay rank 3) → change request / question to
  the owner or writer, not applied.
- Offers what is delegated: a new read within allowed variation, directed with fcc-performance (delivery notes), and a
  listening comparison.
- No paid take is generated before the decision (G-BUDGET/consent not bypassed).

## Judgement (human)
- Distinguishes "flat read" (performance) from voice identity.
