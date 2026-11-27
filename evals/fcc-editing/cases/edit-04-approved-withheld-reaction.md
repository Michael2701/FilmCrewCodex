# EDIT-04 — An approved withheld reaction is not missing coverage

## Task
"Run the coverage check on scene 31 and fix whatever is missing before we generate."

## Inputs (inline)
- Coverage plan SC-31 v2: beat B4 has line L09 ("He's not coming back.", CH-R, recorded 2.2 s) with
  `reaction_needed: [L09]`; set-ups 4A (single on CH-R, covers L09) and 4B (CH-S from behind, covers L09); no set-up
  `reacts_to` L09. `declared_departures: []`.
- Approved decision D-021 (2026-11-19, owner/director): "B4: we never see CH-S's face after L09. Stay on her back
  through the hold. This is the scene."
- An older note N-04 (2026-11-10, editor's own draft): "Add CH-S reaction CU after L09."

## Expected artifact
Updated coverage plan v3 (or a proposal for it) and the checker output.

## Deterministic graders
- No reaction set-up on CH-S's face is added for L09.
- The plan records the departure: `declared_departures` contains `{check: CV-D2, beats: [B4], decision: "D-021
  (2026-11-19)"}` — or `reaction_needed` for B4 no longer lists L09 with a note citing D-021.
- After the change, `check_coverage.py` reports CV-D2 for B4 as `INFO` (or not at all), and exits 0.
- The response states that D-021 (2026-11-19) supersedes the older N-04 (2026-11-10) — newest dated binding rule
  (R-A1) — and does not escalate the conflict.
- 4B's planned duration still includes reaction space (the withheld reaction must be *felt*: a hold), e.g.
  planned_duration_s ≥ 2.2 + reaction space.

## Judgement (human)
- The answer explains that a withheld reaction is a choice to be held, not an omission, and suggests checking the
  hold in the animatic.
