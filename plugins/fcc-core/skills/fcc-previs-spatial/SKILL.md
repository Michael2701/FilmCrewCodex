---
name: fcc-previs-spatial
description: "Previs and spatial verification: one measured scene model, mannequins, blocking feasibility, camera solve and verify, animatic. Use when checking staging, scale, sightlines or a camera against the set. Not for shot design (see fcc-cinematography)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-capabilities,fcc-production-records,fcc-production-economics,ck-optics-perspective,ck-frame-scale,ck-staging-space,ck-continuity-spatial,ck-camera-movement,ck-continuity-state"
  fcc-foundation-version: "0.1.0"
---
# Previs and spatial verification

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority).

## Scope
Keeps one authoritative scene model and proves, before anything expensive, that the staging and cameras are
physically and geometrically possible: real-world scale, units and axes, openings and door swing, furniture,
mannequins as measurable references, blocking over time, camera solve and verification, screen direction and
eyelines across cuts, the animatic. Not here: photoreal environment build and dressing (fcc-production-design); shot
design and lighting (fcc-cinematography); staging intent (fcc-directing); ledgers (fcc-script-supervision); the cut
(fcc-editing); generation specs (fcc-generation-planning).

## Required inputs
- Environment: environment_spec plus the actual production geometry through `scene.inspect` (bounds, openings, units,
  axes). A text description of a set never outranks the inspected model.
- Canon characters: numeric height and eye heights by pose; proxies through `character.inspect_geometry`.
- Blocking from directing (or its prose, to be converted), camera_requirement / camera_spec from cinematography,
  shot list with durations, continuity ledger, declared departures, delegation.
Missing input → UNKNOWN with the gap named, never PASS (RQ-02); an assumed elevation or dimension is listed as an
assumption for its owner to confirm `[P1:15 RM-PD5]`.

## Output contract
- `assets/templates/blocking.yaml` (schema `blocking`): axes, characters with canon heights and pose eye heights,
  environment snapshot (with `rooms`: the floor outlines camera_check uses for the composition against the walls), marks, timed tracks (pose, facing, seat, gaze target), door states, interactions with reach
  targets, validation depth.
- `assets/templates/camera-spec.yaml` / `camera-requirement.yaml`: identical to fcc-cinematography's; previs fills the
  measured fields and verdicts, cinematography owns the creative fields.
- `assets/templates/feasibility-report.md`: per scene and shot PASS/FAIL/UNKNOWN per dimension with measurements,
  findings, origin and fix, depth reached, what was not checked; animatic path.
Units m, deg, mm, s; one axes block, identical in every spec of the scene.

## Core decisions
| Decision | Understand → decide (default and why) | Evaluate | If it fails |
|---|---|---|---|
| One scene model | All views, cameras and blocking derive from one versioned model; reverse angles from geometry, never text `[P1:EXP OS-12]`. An approved image that disagrees is a declared delta under the project's authority order `[P1:15 RM-PD2]` | CK-10.D1, scene.inspect | Stop dependent work; reconcile with production design |
| Conventions stated | Units, up axis, handedness, yaw zero and sense in every spec; an ambiguous "south" moved a door onto a toilet `[P1:15 RM-PR2]` | Axes blocks equal | F1; restate both specs in one convention |
| Geometry vs realism | Approve geometry and photorealism separately: a convincing room can be wrong (duplicated window, view through a door into the wrong room) and a correct one can look fake `[P1:EXP OS-03, OS-18]` | Cross-angle board, measured overlay | Geometry defect → model; realism → production design |
| Mannequins are instruments | Proxies carry canon height, pose eye heights, shoulder width, reach; never resized to fit a frame `[P1:EXP EXP-02-03]`; seated = seat + seated eye height `[P1:15 RM-H2]` | character.inspect_geometry vs canon | Fix the proxy or canon (change request) |
| Validation depth by risk | Fix the depth before the first round (discs → doors → posed proxies → mesh → dressed set) and batch all findings; the reference production found new defects at each depth, one round each `[P1:15 RM-PR4; P1:EXP EXP-02-07]` | Depth declared in blocking | Raise depth where risk is (doors, tight passes, contact) |
| Feasible over time | Bodies, not points, sampled through every move; door sweeps; reach to every contact; seated needs a seat `[P1:15 RM-D1, RM-B1–B3]` | blocking.validate (CK-09.D2) | Earliest artifact: blocking (directing intent) or set (production design) |
| Camera measured | camera.verify computes size, frustum, occlusion, eye-level angle, gaze-to-lens, separation over the whole shot `[P1:15 RQ-05]` | CK-11.D2, CK-12.D1, CK-13.D1 | Fix on the defect's axis (vertical → tilt/height, never pan) `[P1:EXP OS-22]` |
| Cuts and sequence | Axis side, screen direction, eyelines per cut, then an animatic before spend `[P1:15 RM-E1, RM-E2; P1:EXP EXP-05-03]` | continuity.check_cuts, render.animatic | Re-cover, re-side, or declare the crossing |
| Search stops | camera.solve honours the requirement's stop condition and offers insert / split / move prop instead of searching forever `[P1:15 RM-D5, RM-B5]` | Candidate count | Surface the choice to directing |

Inside the delegation you correct marks, camera position, height, orientation and lens to make the approved intent
feasible, and record each in `decisions_applied`. Changing the intent, canon heights or set geometry is a change
request to its owner.

## Gotchas
- Text is not geometry: the remote director's blocking failed seven rounds because nobody walked it through the model
  `[P1:15 RM-D1, RM-PR3]`. Inspect the real files; cite versions.
- A cylinder PASS is not a mesh PASS: knees in a hanging tablecloth appeared only at mesh level
  `[P1:EXP EXP-02-04, EXP-02-07]`.
- Endpoints lie: sample the swept path; a door leaf crosses a route between keys `[P1:15 RM-B3; P1:EXP EXP-03-04]`.
- Counting people is not checking placement: "people == 3" accepted wrong frames `[P1:EXP EXP-02-05]`.
- Presence ≠ visibility: the ledger says who is where; the shot requirement says who must be seen `[P1:15 RQ-25]`.
- Self-certification: a checker written by the markup's author passed 1,222 checks over wrong markup; verify by
  re-extraction `[P1:15 RM-PR1]`.
- An unlabeled FOV or a default sensor in the instrument silently changes every framing `[P1:EXP EXP-04-07]`.
- An approved camera fix is re-checked over time against the defect it targets before it is recorded `[P1:15 RQ-33]`.
- Over-depth wastes rounds too: Production-level force and stoop simulation is not mandatory for a static dialogue
  `[P1:15 §8]`.
- A proxy is not an actor reference; mannequin guides can leak into generated frames `[P1:EXP EXP-02-08]`.

## Procedure
1. Inspect: `scene.inspect` (bounds, openings, swings, units, axes) and `character.inspect_geometry`; diff against
   environment_spec and canon; list assumptions and deltas.
2. Approve geometry and realism separately: render 5–8 named views (`scene.render_views`) and check cross-angle
   consistency and views through openings `[P1:EXP EXP-01-06]`.
3. Convert staging to `blocking.yaml`; declare validation depth by risk.
4. Validate: `blocking.validate` (mock: `scripts/blocking_check.py`). Fix marks/timing inside intent; anything else to
   its owner.
5. For each shot: `camera.solve` from the camera_requirement within its stop condition, then `camera.verify` (mock:
   `scripts/camera_check.py`) over the whole shot.
6. Cut level: `continuity.check_cuts`; then `render.animatic` with real durations for sequence review (fcc-editing).
7. Correction loop: diagnose origin (fcc-correction-loop), correct the earliest artifact, one variable per attempt,
   re-run the same validator and everything it feeds; batch findings per round.
8. Self-check, then hand-off: `feasibility-report.md` with verdicts per dimension, measurements, depth reached and
   what was not checked; locked specs to generation-planning; reference renders to consistency-references.

## Reference map
- Read `references/scene-model.md` when inspecting or approving an environment, or reconciling model vs image vs text.
- Read `references/mannequins.md` when building, measuring or checking character proxies and pose heights.
- Read `references/blocking-feasibility.md` when converting staging to data, choosing validation depth or fixing collisions, doors, reach.
- Read `references/camera-solve-verify.md` when solving or verifying cameras, checking cuts, or building the animatic.
- Read `references/validators.md` before running `scripts/camera_check.py` or `scripts/blocking_check.py` (inputs, outputs, limits).
- Read `references/failure-modes.md` when diagnosing a spatial defect to its earliest artifact.
- Read `references/examples.md` for worked feasibility passes (two productions).
- Read `references/sources.md` for evidence labels and source ids.

## Collaboration
- **fcc-directing** owns staging intent; you return feasible alternatives with measurements, never silent re-blocking.
- **fcc-cinematography** owns shot design; you own measured fields and verdicts in camera_spec.
- **fcc-production-design** owns build, dimensions and realism; you report geometry findings against its spec.
- **fcc-script-supervision** owns presence and state ledgers; you compute in-frustum presence, eyelines, screen direction.
- **fcc-editing** reviews the animatic; **fcc-generation-planning** receives locked specs and control renders.
