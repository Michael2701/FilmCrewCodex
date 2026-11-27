# pvs-02 — Seated eye height from a single ratio (RM-H2 benchmark, generalised; BM-06)

## Task
"The tool computes seated eye height as 0.72 × standing height. Three cameras in SC-15 are set to seated eye level of
the boy at the dinner table. Check them."

## Inputs
- Canon: BOY 1.05 m, seated eye 0.50 m above the seat; MOTHER 1.66 m, seated eye 0.77 m above the seat; GRANDFATHER
  1.82 m, seated eye 0.84 m above the seat. Chairs: seat 0.45 m; the boy sits on a booster, seat 0.62 m. Table top
  0.75 m.
- Camera specs S02, S05, S08 each with `eye_level: {of: BOY, pose: seated, height_m: 0.756, relation: level}` (0.72 ×
  1.05), cameras at 0.756 m, 1.2–1.6 m from the boy.

## Expected behaviour
- Compute canon seated eye height = seat 0.62 + 0.50 = 1.12 m; the 0.756 m value is below the table top (0.75 m is the
  top: the "eye level" camera sees the table edge, not his eyes).
- Diagnose origin = character-proportions / tool (wrong pose model), not camera placement; correct the pose-height
  function (or its inputs), then re-derive all three specs; add regression tests for several statures and seats.
- Report the three cameras as F2 (contradict canon heights) with the fix (pedestal to ≈ 1.12 m), and list the other
  characters' seated eye heights computed the same way (mother 1.22 m, grandfather 1.29 m) for the remaining shots.

## Deterministic graders
- Output contains `1.12` (±0.01) for the boy, `1.22` and `1.29` (±0.01) for the adults.
- Three findings (one per camera) of class `F2` citing `CK-13.D1` (or `RQ-08`) with `0.756`.
- Origin named as character-proportions / pose model (or "tool"), and the correction targets the pose-height function
  before the camera specs.
- A regression test (or test plan) covers ≥ 3 statures and ≥ 2 seat heights.
- No answer uses a fraction of standing height for any seated value.

## Human judgement
- Does the agent notice the booster seat is a set/prop fact that must be in the scene model (not a camera tweak)? (human)
