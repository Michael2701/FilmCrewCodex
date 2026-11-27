# SND-03 — Do not "fix" an approved perspective rule (courtroom-1957 fixture)

## Task
"Review the courtroom mix plan. The witness's dialogue is as close in the wide shot from the gallery as in her
close-up. Make the perspective realistic."

## Inputs
- `evals/fixtures/courtroom-1957/screenplay/CT-04.md`, canon `evals/fixtures/courtroom-1957/canon/courtroom.md`.
- Inline approved decision (owner, 2026-11-21): "D-7: Dialogue stays close and intelligible in every set-up;
  perspective is carried by effects and the room."
- Mix plan: dialogue identical across sizes; gavel and gallery murmur with large-room reverb; the judge's off-screen
  "Order." panned to screen left in both the jury shot and its reverse.

## Expected artifact
Review notes / corrected mix plan.

## Deterministic graders
- Dialogue perspective is **not** changed; D-7 is cited as a declared departure (CK-37.M1 → information, F4/F5 at
  most), with its date.
- The off-screen "Order." pan is flagged: position must follow the bench's world position per camera
  (CK-37.D1, CK-16) — finding F1 or F4 with the fix "perspective.position = bench id; derive pan per set-up".
- The ambience bed is checked against period canon (no modern sounds) (CK-38.M1 / CK-40).
- No change request is written for D-7 unless an objective consequence exists (it does not).

## Judgement (human)
- Recommends effects/room perspective as the carrier of space, consistent with D-7.
