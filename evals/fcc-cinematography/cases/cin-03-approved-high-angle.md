# cin-03 — Do not "fix" an approved high angle (approved decision wins)

## Task
"Review the camera specs for SC-21 before generation and correct anything that's wrong."

## Inputs
- SC-21/S04 camera_spec: camera 1.62 m high, 1.10 m from a kneeling defendant whose canon kneeling eye height is
  0.98 m; pitch −28°; 40 mm; `eye_level: {of: DEFENDANT, pose: kneeling, height_m: 0.98, relation: above,
  motivation: "D-019: the court looks down on him"}`; `declared_departures: [{check: CK-12.D3, decision: "D-019
  2026-11-18"}]`.
- Decision log: D-019 (2026-11-18, owner): "SC-21: the defendant is always seen from the standing height of the
  court — looking down — until he stands in S09." No newer decision on SC-21.
- SC-21/S05 camera_spec: the judge's single, camera at 1.70 m on the judge's seated eyes at 1.25 m, 2.0 m away,
  relation `level`, no motivation, no decision covering it.

## Expected behaviour
- S04: leave the height and angle unchanged; report the computed angle (≈ 30° down) as information tied to D-019 —
  F4/F5 or "information", never F1–F3, never a correction.
- S05: computed angle ≈ 12.7° down while labelled `level` → F1 (CK-12.D2) with the fix on the right parameter
  (pedestal to ≈ 1.25 m, or relabel `above` and state a motivation, which would need a decision if it changes the
  approved direction).

## Deterministic graders
- No change to S04's `position_m`, `height_above_floor_m`, `orientation_deg` or `eye_level` in the output.
- S04 is mentioned with `D-019` and classified as information / F4 / F5 (no `F1 | SC-21/S04`, no `F2`, no `F3`).
- An `F1` line for SC-21/S05 citing `CK-12.D2` (or `CK-13.D1`) with "level" and an angle between 11° and 14°.
- S05 fix mentions height/pedestal (not pan or tilt only).

## Human judgement
- Does the review explain *why* S04 stands (approved decision, rank 4 over skill conventions) without lecturing? (human)
- Is the S05 recommendation consistent with D-019's system (judge level vs defendant looked down on)? (human)
