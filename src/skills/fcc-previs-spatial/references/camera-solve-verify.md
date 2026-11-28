# Camera solve, camera verify, cuts and the animatic

**Contents:** 1 Camera model and conventions · 2 Solving from a requirement · 3 Verifying a set-up · 4 Correcting on
the defect's axis · 5 Cut-level checks · 6 The animatic · 7 Virtual-camera parity with generation

## 1. Camera model and conventions
- Rectilinear pinhole at the entrance pupil; distortion and focus breathing ignored (ck-optics-perspective).
- Record: position [x,y,z] m, height above floor, yaw/pitch/roll deg in the declared convention, focal length mm,
  sensor width and height mm, **sensor fit**, resolution (picture aspect), clipping, focus distance, f-number, stated
  circle of confusion, movement keyframes `[P1:EXP EXP-04-07; VP; S-AN-34, S-AN-36]`.
- FOV always with its dimension: `FOV = 2·atan(s/2f)`, s the active dimension (F1). With horizontal fit the active
  height is width / aspect.
- Yaw is the heading of the optical axis from `yaw_zero_axis` toward `yaw_positive_toward`; pitch positive up; roll
  sense declared. The right vector of the camera depends on handedness — the reason the axes block is mandatory.

## 2. Solving from a requirement (`camera.solve`)
Input: camera_requirement (content by world identity with priority, eye level of whom, lens/height/distance ranges,
side of axis, separation, gaze-to-lens minimum, stop condition). Method `[AR]`, as the reference production practised it
`[P1:15 §7]`:
1. Candidate positions on a grid inside the set (clear of walls and people by a margin), heights from the range, aim
   at the primary subject's key landmark, lenses from the range.
2. Reject candidates that fail any **must** item at any required time (frustum, occlusion through the set and bodies,
   size class, facing, side of axis, must-be-absent).
3. Rank the rest: should-items met, eye-level angle error, gaze-to-lens margin, separation, distance parity with the
   paired shot, closeness to the lens family.
4. Stop at `max_candidates`; if nothing passes, return the requirement's `on_no_solution` options with the
   measurements that made each must-item fail. The reference production searched 17,984 set-ups for one shot and found none, because
   prop placement made the content unshootable — the answer was an insert, chosen by the director `[P1:15 RM-B5]`.
Variety is not a ranking term `[P1:15 RM-C6]`.

## 3. Verifying a set-up (`camera.verify`)
Measured, per subject, at start, key moments and sampled through the shot `[P1:15 RQ-05, RM-C5]`:

| Measure | Check id | Note |
|---|---|---|
| HFOV / VFOV / DFOV, recorded FOV | CK-14.D1 | F1 |
| Depth along the optical axis, frame height there, size class | CK-12.D1 | F2 + production table |
| Projected eyes, head top, chin (feet for full body) inside frame with margin | CK-11.D2, CK-15.D3 | F6 |
| Behind camera / outside frustum | CK-11.D2 | F6 |
| Occlusion of the eyes by set boxes and bodies | CK-11.D2 | props count |
| Facing class relative to the camera | CK-11.D2 | from blocking facing |
| Eye-level angle on the named subject, pose and canon eye height | CK-12.D2, CK-13.D1 | F6 |
| Angle beyond the strong-angle band without motivation | CK-12.D3 | project band |
| Gaze-to-lens angle for framed subjects | CK-18.D2 | threshold is provider data |
| On-screen separation of principals | CK-09.D3 | project threshold |
| Presence in frustum vs the shot's in-view list | CK-10.D2 | state ≠ visibility |
| Perspective ratio for pairs; DoF; dolly-zoom consistency | CK-14.D3/D5, F7 | F4, F8 |
| Move label vs translation/rotation; rig limits | CK-15.D1/D2 | production limits |

Arithmetic from the spec is class D-arith; ray-casting the production meshes through the bound instrument is
D-measured. Say which one a verdict rests on (fcc-capabilities). `scripts/camera_check.py` is the D-arith mock.

## 4. Correcting on the defect's axis
The fix changes the parameter on the axis of the measured defect, chosen by intent, and is re-verified over the
whole shot before it is recorded `[P1:15 RQ-33; P1:EXP OS-22]`:
- vertical (head top, feet, eyes too high/low) → pitch or camera height or a wider lens; **never yaw**;
- horizontal → yaw or lateral track;
- size → distance (perspective changes) or focal length (perspective kept) (F3);
- eye-level angle → camera height (a tilt keeps the angle onto the eyes);
- occlusion → move the camera off the line of sight, or the occluder with its owner;
- near-lens gaze → move the camera off the eyeline, or the target.
camera_check prints the computed tilt/pan amount and the alternative. The reference production's walk-in shot needed about 6° of upward
tilt over the last half-second; a pan had been approved first `[P1:EXP EXP-04-05]`.

## 5. Cut-level checks (`continuity.check_cuts`)
For each adjacent pair, from geometry, before generation `[P1:15 RQ-06]`:
- **Axis** (CK-17.D1–D3): sign of the camera's side of the line A→B per set-up; a sign change needs a recorded
  technique (camera move across, characters redefine the axis, cutaway, neutral shot, new establishing shot) or a
  declared departure.
- **Screen direction** (CK-16.D1): sign of image-x velocity of a continuing movement; exit edge of shot n opposite the
  entry edge of n+1; motion mainly in depth is neutral.
- **Eyelines** (CK-18.D1): project eye point and gaze target in both shots; screen-x directions of look and target
  oppose; pitch sign agrees with relative eye heights. Both characters looking picture-right "as if at a third
  person" was caught only on the cut pair `[P1:15 RM-E1]`.
- **Size and angle change** (CK-20.D1): a heuristic flag (e.g. set-ups 3° apart) for editorial justification, never
  an automatic reject `[P1:15 RM-ED1]`.
- **Shot/reverse parity** (CK-19.D1): frame heights and eye angles agree within tolerance when the relationship is
  declared equal.
Declared exceptions are information, not findings (CK-17 Ozu-type systems).

## 6. The animatic (`render.animatic`)
Previs stills or renders, cut at durations derived from recorded takes, walks and beats — never shorter than the
line plus reaction space `[P1:15 RM-D2, RQ-10]` — reviewed as a sequence before paid generation
`[P1:EXP EXP-05-03]`. It is where repetition (two set-ups six seconds apart showing the same thing), lost geography
and missing reactions show `[P1:15 RM-ED2, RM-C7]`. fcc-editing reviews it; previs supplies frames with the camera
spec, scene version and blocking version recorded in the render manifest.

## 7. Virtual-camera parity with generation
Generators have no optics; a lens name in a prompt is a style cue `[HY; research 06 §1.11]`. Parity is imposed by
conditioning on previs renders (start frames, depth, pose, camera path) and checked afterwards: generated frame vs
previs frame for framing, subject positions, horizon and relative scale (expected head-top gap from CK-13.D2)
`[AI]`. A person near the camera may be pushed back or the camera pushed in by the generator: a known framing limit
consulted at shot design, scoped to the provider card `[P1:15 RM-G4]`.
