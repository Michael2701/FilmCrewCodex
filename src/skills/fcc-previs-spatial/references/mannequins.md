# Character mannequins as measurable references

**Contents:** 1 What a proxy is for · 2 Required measurements · 3 Pose heights · 4 Anthropometric defaults and their
limits · 5 Children, mixed heights, relational wording · 6 Contact, collision, plausibility · 7 Regression tests

## 1. What a proxy is for
A mannequin is an instrument, not a placeholder: it lets a validator measure eye lines, head-top positions in frame,
reach, clearance and collision before any actor or generator is involved `[AR]`. It is never resized to fit a
composition — a child's size set by a pixel rectangle sat him "on the table"; the opposite error (generator making
mother and son nearly the same height) happened later `[P1:EXP EXP-02-03, OS-01; P1:15 RM-H1]`. It is also not an
actor reference: guide mannequins leaked into generated frames `[P1:EXP EXP-02-08]`.

## 2. Required measurements (blocking `characters[]`)
| Field | Why | Source order |
|---|---|---|
| `height_m` | scale canon; shot-size class | canon |
| `eye_height_m.standing / kneeling / crouching` | camera eye level, eyelines | canon, else inspected proxy |
| `seated_eye_above_seat_m` | seated eye = seat height + this (never a fraction of stature) | canon, else inspected |
| `head_top_above_eye_m` | headroom and head-top crop checks | inspected / anthropometric |
| `shoulder_height_m`, `seated_shoulder_above_seat_m` | reach origin | inspected / anthropometric |
| `arm_reach_m` | object and door contacts | inspected / anthropometric |
| `body.shoulder_width_m`, `body.depth_m` | collision disc, passing clearance | inspected / anthropometric |
| `source` | canon / inspected / estimated; estimated values are assumptions for the canon owner | — |

Read the proxy with `character.inspect_geometry` and diff it against canon: a proxy whose height differs from canon is
a character-proportions defect (fcc-correction-loop), fixed in the proxy, not in the shot.

## 3. Pose heights
- **Standing / walking**: canon eye height.
- **Seated**: seat height (from the seat object in the scene model) + seated eye height above the seat. The reference production first used
  seated = 0.72 × standing height, which put a child's head at the table top and forced four cameras to be re-solved;
  the director asked for regression tests for seated characters of different heights `[P1:15 RM-H2]`.
- **Kneeling, crouching, stooping, lying**: their own canon values or measured on a posed proxy. The reference production's corrected
  model expressed head tops as fractions of stature per pose (seated = seat + about half of stature; kneeling about
  two-thirds) — project data, recorded here only as an example of *pose-specific* modelling `[P1:EXP §3.5]`.
- The pose at the key moment comes from the blocking, not from the shot label.

## 4. Anthropometric defaults and their limits
When canon gives only stature, previs may propose estimates from adult survey ratios, marked `source: estimated` and
listed as assumptions `[VP; S-P3-pvs-01]` (US Army personnel, ANSUR II, 50th-percentile values divided by
50th-percentile stature; a ratio of medians is not the median ratio):

| Dimension / stature | Men | Women |
|---|---|---|
| Standing eye height | 0.935 | 0.933 |
| Shoulder height | 0.820 | 0.819 |
| Sitting eye height (above seat) | 0.458 | 0.460 |
| Sitting shoulder height (above seat) | 0.344 | 0.347 |
| Sitting height (above seat) | 0.523 | 0.527 |
| Popliteal height (comfortable seat height) | 0.245 | 0.238 |
| Shoulder breadth, bideltoid | 0.290 | 0.277 |
| Chest depth | 0.144 | 0.151 |

> Two independent adult surveys (S-P3-casting-01, S-P3-pvs-01) give ratios that agree within 0.004 (≤ 7 mm at 1.7 m stature); either is acceptable as an estimate. Canon values always override both, and per-character eye heights by pose are owned by fcc-casting-identity (its identity spec), which previs and cinematography consume.
| Forward grip reach | 0.431 | 0.425 |
| Buttock–knee length | 0.352 | 0.362 |
| Head top above eye (absolute, 50th) | 0.115 m | 0.109 m |

Limits: adults of one population; no kneeling values; children, elderly people, very tall or short characters and
other populations differ (children have proportionally larger heads, so eye/stature is lower). Canon supplies the
numbers for any character whose scale matters to the story; estimates are a starting point, never a substitute.

## 5. Children, mixed heights, relational wording
- Relational phrases ("her head reaches his shoulder", "eyes below the table top") are **computed** from canon numbers
  and the scene model, never hand-written: one child had "top of head at the mother's waist" in one document and
  "reaches an adult's chest" in another `[P1:15 RM-H5, RQ-08]`.
- Expected on-screen head-top gap between two characters is computed through the camera (CK-13.D2) and used later to
  measure generated frames (scale QC) `[P1:15 RM-H1]`.
- Props are sized against a hand, body or furniture, because a reference image alone carries no scale
  `[P1:15 RM-H4]`.

## 6. Contact, collision, plausibility
- Feet on the floor, seated contact with the seat (not floating above or sunk in), hands at handles and objects at the
  contact moment, knees clear of table aprons and hanging cloth, no interpenetration with set or other bodies
  `[P1:EXP EXP-02-06, EXP-02-07]`.
- Inspect full frames and 100 % contact crops from every relevant camera; a counter ("3 people") is not an anatomy
  or placement check `[P1:EXP EXP-02-05, EXP-02-07]`.
- Proxy depth ladder: discs/cylinders → posed articulated proxies (root transform, facing, joint poses recorded) →
  mesh-level overlap → dressed set. Each deeper level found defects the previous passed in the reference production
  `[P1:EXP EXP-02-07]`; choose the depth by risk (blocking-feasibility.md).

## 7. Regression tests
Any pose-height function the project uses gets tests for several statures (a child, a short adult, a tall adult) and
seat heights, checking seated eye = seat + seated eye height and that kneeling/crouching come from their own values
`[P1:15 RM-H2]`. `tests/skills/test_fcc_previs_spatial.py::test_pose_heights_regression_for_different_statures` is
the library's own example.
