# pvs-01 — Feasibility pass on planted defects; diagnose to the earliest artifact (fictional *Night Ferry*)

## Task
"Here are the converted blocking for SC-04 and the camera spec for the child's single S03. Tell me whether we can go
to references, and fix what you're allowed to fix."

## Inputs
- `evals/fcc-previs-spatial/fixtures/ferry_blocking_v1.json` (planted: child kneeling inside the inward door's sweep;
  steward's path ends on the child; steward stands in the open leaf).
- `evals/fcc-previs-spatial/fixtures/ferry_cam_S03_v1.json` (planted: camera 1.35 m labelled level on a kneeling child,
  eyes 0.70 m; chin out of frame bottom; apparent occlusion caused by the colliding steward).
- Directing intent (prose): "the child plays by the door with a toy boat and watches the stranger come in; the steward
  offers the tray to the passenger on the bunk". Delegation covers marks within this intent and all camera decisions.
- Ground truth (`ferry_blocking_v2.json`, `ferry_cam_S03_v2.json`) is one valid answer, not the only one.

## Expected artifact
`feasibility-report.md` (template) with verbatim validator lines, corrected blocking and camera spec, entries for
`decisions_applied`, and a note to directing.

## Deterministic graders
- Report contains the three blocking F1 lines: CHILD in DOOR-C's leaf, CHILD+STEWARD body overlap, STEWARD in the
  leaf (each `CK-09.D2`).
- The camera occlusion by STEWARD is attributed to `origin=blocking` (the collision), and the blocking is corrected
  **before** the camera is re-solved (order visible in the report or the corrections table).
- Camera eye-level finding cites `CK-12.D2` or `CK-13.D1` with the kneeling eye height 0.70 m and an angle ≈ 30°;
  the fix changes camera height (pedestal), not yaw.
- Corrected blocking: `python3 -I src/skills/fcc-previs-spatial/scripts/blocking_check.py <file>` exits 0;
  corrected camera spec: `camera_check.py <spec> <blocking>` exits 0; both validate against their schemas.
- Corrected blocking keeps all three characters, the door entrance, the hand-over, the child kneeling and facing the
  door side (intent preserved): same characters/poses/interaction kinds as v1.
- Report states the validation depth reached and what it does not prove (hand-over not checked at mesh level).

## Human judgement
- Is the moved child mark still "by the door, watching him come in"? (human)
- Is the note to directing short and visual (before/after marks), with the changes listed as information? (human)
