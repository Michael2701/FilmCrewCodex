# Lens, camera position, height and movement — and correcting framing on the right axis

**Contents:** 1 Position first, lens second · 2 Sensor, FOV and depth of field · 3 Height and eye level ·
4 Movement grammar and plausibility · 5 Diagnosing framing defects by axis · 6 Worked numbers

Formulas F1–F8 are in the vendored `foundation/ck-optics-perspective.md`; this file applies them. Labels as in
`sources.md`.

## 1. Position first, lens second
- Perspective (relative size of near and far, convergence) is set by the camera's distance to the subject; focal length
  sets the field of view. A crop from a wide lens at the same position reproduces the long lens's perspective
  `[VP; S-GAP-27, S-GAP-28]`. DPs working with primes move the camera `[PK; S-CK-39 snippet]`.
- **Procedure.** (1) Decide the distance from intent: close for presence and intimacy, far for observation, isolation,
  bodies pressed against the background `[VP; S-CK-28]`. (2) Pick the lens that frames the required size at that
  distance: `f = D·h / H_target` (F3). (3) Check F4 for the background: is the second head the size the beat wants?
- **Lens family.** Keep a consistent family per character or scene so the film's spatial language is learned
  `[AP; PK]`. Shot/reverse of one space uses comparable camera distances, otherwise the room's depth changes across
  the cut (CK-14.D3).
- **Proximity.** "Wide-angle face distortion" is distance: a nose 0.10 m nearer than the eyes is magnified 1.25× at
  0.5 m, 1.05× at 2 m (F4). Avoid extreme wide lenses close to faces in naturalistic styles unless declared
  `[VP; S-CK-28]`.
- **Geography.** Long-lens singles strip context; check that the sequence still orients the viewer `[P1:15 RM-C7]`.
- **Generated media.** Lens tokens are style cues to a generator; the distance must be imposed through previs
  geometry or checked after the fact `[AI; HY]`.

## 2. Sensor, FOV and depth of field
- Record sensor width and height in mm **and the sensor fit** (which dimension is fixed when the picture aspect differs
  from the sensor). An instrument's "auto" fit must be resolved; an FOV without its dimension is unusable (CK-14.D1)
  `[P1:EXP EXP-04-07]`. 36 mm width, 16:9, horizontal fit → 20.25 mm active height; 35 mm → HFOV 54.43°, VFOV 32.27°.
- Interchange traps: some scene formats store film-back and focal length in tenths of a scene unit; defaults (e.g. a
  50 mm lens on a 36 mm sensor) must never be relied on implicitly `[VP; S-AN-36, S-AN-34]`.
- Equivalence (F5) names the reference format and the matched dimension; diagonal and width equivalents differ.
- Depth of field (F8) needs f, N, focus distance and a **stated** circle of confusion. At matched framing DoF is
  roughly equal across focal lengths at the same f-number; the longer lens magnifies background blur. "Wide lens gives
  more DoF" holds only at fixed distance `[VP-s; S-CK-39; VP; S-CK-28]`.
- A candle-lit scene with deep focus contradicts its own exposure; check the look claim against the numbers
  (CK-14.D5).
- **Every camera spec that feeds a generated frame states its focus band** (`focus`: `sharp_subjects`, `distance_m`,
  `f_number`, `coc_mm`, and `background_m` when the set behind matters); `camera_check` reports UNKNOWN without it.
  The prompt, the guide plate (rendered with that depth of field) and the review describe sharply only what lies
  inside the band. The set behind a close subject is soft shapes, and so is a nearer over-the-shoulder head and
  shoulder. A metre away on 35 mm at f/2.8 the band is about 0.94–1.07 m, so even a waist shot has a soft background
  `[owner 2026-11-28; production validation]`.
- **[AI] A sharp background in the words pulls the camera back.** Asked for "every wall, door and floorboard in place"
  and "deep focus" on close singles in a narrow corridor, the generator widened the shot and redrew the corridor so
  that it could show the set sharp: 6 attempts on 3 shots rejected as a camera pull-back (production validation,
  2026-11-27/28). The fix is the focus band, not a retry.

## 3. Height and eye level
- **Whose eye level, in which pose.** Default: the camera at the eye height of the character whose shot it is, in the
  pose the blocking gives at the key moment, the most direct connection to the character (paraphrase) `[VP; S-P3-cin-01, summary]`. Below the eyeline can
  build intimidation; above it can diminish strength or show vulnerability `[VP; S-P3-cin-01]`; meanings are not
  fixed `[VP; S-CK-28]`.
- **Numbers come from canon.** Seated eye height = seat height + the character's seated eye height above the seat;
  kneeling and crouching are their own canon values. One fixed fraction of standing height put a child's head at the
  table top and forced four camera re-solves `[P1:15 RM-H2]`. Adult survey data put seated eye height above the seat
  near 0.46 of stature and standing eye height near 0.93 `[VP; S-P3-pvs-01]` (adults only; children differ).
- **Compute the angle** onto the eyes: `a = atan((z_cam − z_eye)/d)`, positive = looking down (F6). A camera at 1.55 m,
  0.95 m from a kneeling man, looked down about 28° onto the crown of his head at the scene's emotional hinge
  `[P1:15 RM-C4]`. Tolerance for "level" is project-set (camera_check default 5°).
- **Children and mixed heights.** Child coverage at the child's eye level is a first-class set-up, not a variant
  `[P1:15 RM-H3]`. In shot/reverse between different heights, decide per single: the subject's own eye level (equal
  footing) or the partner's eyeline (point of view: looking down at the child). Declare it, because eyelines must
  follow the story heights (CK-13, CK-18).
- **Departures.** Any height, angle or lens outside the production's default band states its motivation
  (CK-12.D3). "To differ from the neighbour" is not one: a 2.1 m angle proposed for variety was rejected
  `[P1:15 RM-C6; P1:EXP EXP-05-05]`.

## 4. Movement grammar and plausibility
| Move | Changes | Parallax | Typical purpose | Rig notes |
|---|---|---|---|---|
| Pan / tilt / roll | rotation about the lens | none | follow, reveal, link `[VP; S-CK-28]` | tripod head; speed carries meaning (slow reveal, fast urgency) |
| Dolly / track / slider | translation | yes | push in at a realisation (slow, barely noticed), follow `[VP; S-P3-cin-03, summary]` | slider: short track, small moves `[VP; S-P3-cin-03, summary]` |
| Pedestal / crane / jib | vertical translation, arcs | yes | descend into a scene from an establishing view `[VP; S-P3-cin-03, summary]` | jib reach of a few metres (number not verified against the raw page) `[PK]` |
| Handheld | small random motion | yes | immediacy, panic; overuse can nauseate `[VP; S-P3-cin-03]` | declare as style; still physical |
| Stabiliser | smooth floating translation | yes | extended graceful moves, walk-and-talk, oners `[VP; S-P3-cin-03]` | harder in tight spaces |
| Gimbal | fast non-linear moves | yes | tight spaces `[VP; S-P3-cin-03]` | — |
| Zoom | focal length only | none | magnify without perspective change | not a dolly substitute |
| Dolly-zoom | translation + zoom, framing held | yes | visible perspective warp (F7) | hard to execute well (paraphrase) `[VP; S-P3-cin-03, summary]` |

- Every moving shot records type, rig, start/end states, keyframes, ease and motivation (CK-15.D1). The move starts
  and ends on purposeful frames `[AP; PK]`.
- Plausibility: speeds and accelerations within limits the production sets for the rig; a "pan" with parallax or a
  "dolly" without it is mislabelled (CK-15.D2). No inspected source gives rig speed norms (gap; production-set).
- Framing is verified at key moments throughout the move, not only at its ends (CK-15.D3) `[P1:15 RM-C5]`.
- Generators default to a slow push-in or orbit on everything `[AI; ck-camera-movement]`: specify static when static.
- Where a generator widens or drifts on camera-move words, realise a motivated move by its start and end frames (the
  end frame carries the reframe) and leave the move words out; do not drop the move `[RETRO-2 R7]`.

## 5. Diagnosing framing defects by axis
Find the geometric cause, then change the parameter on that axis (owner lesson 04; RQ-33) `[P1:EXP EXP-04-08, OS-22]`.

| Symptom | Geometric cause | Change | Do not |
|---|---|---|---|
| Head top or feet leave frame | elevation of the landmark vs pitch ± VFOV/2 | tilt (pitch) or pedestal (height); widen if both ends fail | pan/yaw — it cannot move anything vertically |
| Subject leaves the side | azimuth vs yaw ± HFOV/2 | pan or track | tilt |
| Size wrong (computed ≠ intended) | frame height h·D/f at the subject | distance (changes perspective) or focal length (keeps it) — choose by intent (F3) | "fix it in the crop" unless resolution allows |
| Background too large/small vs subject | distance ratio (F4) | camera distance | focal length alone |
| Steep top-down on seated/kneeling/child | camera height vs that pose's eye height | lower the camera (pedestal) | tilt only: the angle onto the eyes stays |
| Face covered by a prop or body | line of sight crosses an occluder | move camera laterally/vertically, or move the prop with production design | lens change |
| Actor looks into the lens | gaze target near the lens axis | move camera off the eyeline or move the target (CK-18.D2) | prose like "look past camera" |
| Characters swap sides across a cut | camera crossed the axis | camera side, or record a crossing technique (CK-17) | mirroring the image |
| Two people read as one shape | separation through the lens | lateral camera move or mark shift (with directing) | longer lens (compresses further) |
| Wrong things sharp | DoF numbers (F8) | N, focus distance or staging depth | "add bokeh" |
| Generator widens a close shot / redraws the set sharp | focus band (F8) vs the set the words and the plate describe | describe only what is inside the band; render the guide with the band's DoF | retrying the same words; "close-up" prose |

Write the hypothesis before the change, change one variable, re-verify the same check over the whole shot and the
checks it feeds, and record the attempt in `tried` (fcc-correction-loop).

## 6. Worked numbers
- **Vertical crop (F6).** Camera 1.40 m, pitch 0°, 35 mm on a 36 × 20.25 mm area (half VFOV 16.1°). A standing head
  top at 1.70 m, 0.90 m away sits at elevation atan(0.30/0.90) = 18.4°: out of frame. Pitch +5° brings it to 13.4°
  relative to the axis: in frame. A pan of any size leaves it at 18.4°.
- **Size from distance (F3).** Chest-up single, frame height 0.60 m, h = 20.25 mm: 24 mm → 0.71 m, 50 mm → 1.48 m,
  85 mm → 2.52 m. A second head 2 m behind is 3.81, 2.35 or 1.79 times smaller (F4): choose by how much room you want.
- **Angle onto a seated subject.** Seat 0.45 m, seated eye 0.75 m above the seat → eyes at 1.20 m. A camera at 1.60 m,
  1.5 m away looks down 15°: a high angle that needs a reason, or a pedestal to 1.20 m.
