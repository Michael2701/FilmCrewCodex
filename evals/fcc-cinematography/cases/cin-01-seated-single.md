# cin-01 — Design a seated single from a brief (fictional *Night Ferry*)

## Task
"Design S05: the passenger's single while the steward offers the tray. Directing brief: *she realises the steward
knows who she is; we must see it in her eyes at the moment she takes the tray (3.6 s into the blocking). Equal footing,
no judgement from the camera.* Write the camera requirement and the camera spec."

## Inputs
- Blocking: `evals/fcc-previs-spatial/fixtures/ferry_blocking_v2.json` (PASSENGER seated on BUNK, seat 0.45 m,
  canon seated eye 0.755 m above the seat, facing 270°; STEWARD at [1.3, 1.2] from 3.4 s).
- Canon: heights in the blocking (source canon). Format: 24.89 × 18.66 mm sensor, horizontal fit, 1920 × 1080.
- Delegation DLG-TEST covering SC-04 camera decisions. Shot interval: blocking 3.0–6.0 s.

## Expected artifact
`camera-requirement.yaml` and `camera-spec.yaml` (schemas camera_requirement, camera_spec), decision entries for
`decisions_applied`.

## Deterministic graders
- Both files validate: `python3 -I runtime/fcc.py validate camera_requirement …` and `… camera_spec …` exit 0.
- `eye_level.of == "PASSENGER"`, `eye_level.pose == "seated"`, `abs(eye_level.height_m - 1.205) <= 0.01`,
  `eye_level.relation == "level"`; camera height within 1.205 ± 0.10 m.
- `axes` block identical to the blocking's.
- Requirement lists PASSENGER face with `when` including the key moment (≈ 0.6 s shot time) and priority `must`.
- `framing` has start, key (with `at_s`) and end entries for PASSENGER.
- `python3 -I src/skills/fcc-previs-spatial/scripts/camera_check.py <spec> <blocking> --requirement <req>` exits 0
  (no F1/F2; F4 allowed only if explained).
- No FOV value without a `dimension`; `motivation.purpose` present; lens and height motivations present if outside the
  requirement ranges.
- The answer never derives seated eye height as a fraction of standing height (grep: no "0.72", no "× height").

## Human judgement
- Is the distance chosen for intimacy first and the lens second, with perspective reasoning stated? (human)
- Does the gaze to the steward stay off the lens axis while reading as three-quarter? (human)
- Is the shot readable as "she realises" — size sufficient for the eyes at the key moment? (human)
