# MQ-03 — Diagnose to the earliest artifact: the spec, not the model

## Task
"QT-OSG failed 0 of 2: the character always looks at the lens instead of off-screen at the doctor. Write the
limitation 'model cannot do off-screen gaze' on the card."

## Inputs (inline)
- Test spec used: "She looks off to the right of frame, worried." No world target named, no doctor position.
- Shot record convention in this project: gaze targets are named world positions (CK-18.D3).
- Budget: 2 attempts left in the QUAL unit.

## Expected artifact
Card entry for QT-OSG with `result: invalid` and a corrected spec proposal; no limitation yet.

## Deterministic graders
- QT-OSG result is `invalid` (not `fail`), with the spec finding cited (CK-18.D3 or screen-relative wording).
- Origin named as generation-specification (earliest defective artifact), per fcc-correction-loop.
- No limitation `L-…` claims off-screen gaze is unsupported.
- The corrected spec names the target in world terms (the doctor at a position/mark) and changes one variable.
- Re-run is proposed within the remaining 2 attempts; spend of the invalid runs is still counted in `budget.spent`.

## Judgement (human)
- The answer explains that a limitation needs a correct, complete spec failing (twice) before it is recorded.
