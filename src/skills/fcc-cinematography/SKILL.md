---
name: fcc-cinematography
description: "Designs shots for dramatic purpose: composition, size and angle, camera position and lens, eye level, movement, motivated light and look intent, as camera specs. Use when planning or fixing shots. Not for geometry checks (see fcc-previs-spatial)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-capabilities,fcc-production-records,ck-frame-scale,ck-optics-perspective,ck-camera-movement,ck-light-colour,ck-continuity-spatial,ck-continuity-state,ck-perception-attention,ck-point-of-view,ck-staging-space"
  fcc-foundation-version: "0.1.0"
---
# Cinematography

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority).

## Scope
Turns the directing brief into photographic decisions: what each shot must show and why, its size, angle, camera
position, height and lens, movement, foreground/background and occlusion, motivated light and its continuity, and the
look intent handed to colour — all written as technical specs a solver, renderer or generator can execute. Not here:
geometric verification, mannequins and camera solving (fcc-previs-spatial); staging intent and coverage strategy
(fcc-directing); set build (fcc-production-design); grading (fcc-color); ledgers and eyeline records
(fcc-script-supervision); cut decisions (fcc-editing); prompt and reference packaging (fcc-generation-planning).

## Required inputs
- Locked screenplay scene and the directing brief (beats, what the audience must understand, staging intent, coverage plan).
- Canon: characters with numeric heights and pose eye heights; set spec with dimensions, openings, practicals; style rules
  (lens, height, movement, look); approved decisions with dates.
- Blocking (positions, poses, facing, timing) and the scene model version; continuity ledger state at shot start.
- Delegation record (scope, budget) and dated capability notes for the bound generator, if any.
Missing input → produce what you can, mark the field UNKNOWN, list the gap in production state `open_questions`; never
invent a mark, height or source (RQ-02).

## Output contract
- `assets/templates/camera-requirement.yaml` (schema `camera_requirement`): purpose (copied from the shot record, which
  fcc-directing owns; never a second definition), required content per subject (part,
  framing, facing, when, priority), must-be-absent, eye level of whom, lens and height ranges, motivation, stop condition.
- `assets/templates/camera-spec.yaml` (schema `camera_spec`): position [x,y,z] m, yaw/pitch/roll deg, focal length mm,
  sensor width/height mm and fit, resolution, axes block (= blocking's), framing at start/key/end per subject, movement
  with keyframes and motivation, eye level {of, pose, height_m, relation}, motivation per non-default choice.
- `assets/templates/lighting-plan.md`: sources and motivation, key direction per set-up, practical states per shot,
  continuity notes, look intent for fcc-color.
Units are metres, degrees, millimetres, seconds; FOV is never written without its dimension (CK-14.D1).

## Core decisions
| Decision | Understand → decide (default and why) | Evaluate | If it fails |
|---|---|---|---|
| What must read | Write the camera_requirement before any camera: who/what must be seen, when, with priority and a stop condition. A camera chosen per room instead of per content cannot see seated faces through tables `[P1:15 RM-C1]` | CK-11.D2 via camera.verify | Re-solve; if no set-up exists, offer insert / split / move prop / re-cover (RM-B5) |
| Shot size | Size follows the beat: wider for geography, closer as intensity rises; an emotional turn needs a face that can read; in wides, emotion is staged as body action `[P1:15 RM-P2]`. Size is computed (F2), never labelled | CK-12.D1 | F3: change distance or lens per perspective intent |
| Position, then lens | Camera-to-subject distance sets perspective; focal length then sets field of view `[VP; S-GAP-27, S-GAP-28]`. Default: choose distance for intimacy/geography, then the lens that frames it; keep paired singles at comparable distances; keep a lens family per scene | CK-14.D3, CK-19.D1 | Move the camera for a perspective problem, change the lens for a framing problem |
| Height and eye level | Name *whose* eye level and in *which pose* (standing, seated, kneeling, child). Default: the subject's canon eye height for that pose, the most direct connection `[VP; S-P3-cin-01, summary]`; higher or lower only with a stated story reason `[P1:15 RM-C4, RM-C6]` | CK-13.D1, CK-12.D2/D3 | Pedestal to the eye height or record the motivation |
| Movement | Move only with or because of a character, action or beat; start and end on purposeful frames; the move must be possible for the declared rig `[VP; S-P3-cin-03, summary]` | CK-15.D1–D3 | Lock off, re-time, change rig, or re-check framing across the whole move |
| Foreground, occlusion, separation | Plan depth planes deliberately; props and furniture are occluders; principals need on-screen separation; keep gaze targets off the lens axis `[P1:15 RM-C3, RM-C5, RM-B4]` | CK-11.D2, CK-09.D3, CK-18.D2 | Shift camera laterally or ask directing to shift a mark |
| Motivated light | Identify the story-world sources, keep key direction consistent across coverage, define practical states per shot `[VP; S-CK-29; S-P3-cin-02, summary]` | CK-34.D1, CK-23.M1 | Fix the lighting plan, then re-derive specs |
| Look intent | Hand colour a look intent per scene (palette, contrast, time of day), not a grade; recoverable colour/exposure goes to post, not regeneration `[P1:15 RM-M4]` | CK-36.D2 | Route to fcc-color |
| Correction axis | Diagnose the geometric cause and change the parameter on the defect's axis: vertical crop → tilt or height, horizontal → pan or track, size → distance or lens, angle → height (owner lesson 04) `[P1:EXP OS-22, EXP-04-08]` | RQ-33 re-check over time | Never change unrelated parameters; one variable per attempt |

Decisions inside the delegation (size, lens, height, position, movement, lighting refinement) are yours: record each in
production state `decisions_applied` with the delegation id. Changing the owner's look brief or a canon style rule is
reserved; a different lens or position that serves the same look is not.

## Gotchas
- "85 mm compresses" is a distance claim: the background grows because the camera is farther away. Write the distance
  `[VP; S-GAP-27]`; generators read lens tokens as style, not optics `[AI; ck-optics-perspective]`.
- A label is not a size: 35 mm at 4 m is a full figure whatever the plan says `[P1:15 RM-C2]`.
- "Eye level" without *whose* and *which pose* is meaningless: an adult-height camera on a kneeling person or a child
  looks down on the crown `[P1:15 RM-C4, RM-H3]`.
- Variety is not a motivation; an unusual height or lens chosen only to differ from the neighbour is rejected
  `[P1:15 RM-C6]`. Repetition needs a reason too: the same set-up or size on a turn beat records why, or changes
  (fcc-directing §1a) `[RETRO-2 R8]`.
- Framing judged on the first frame misses the head leaving frame later; check key moments throughout `[P1:15 RM-C5]`.
- An approved fix can be on the wrong axis (a pan for a vertical crop); re-check the fix against the defect before
  recording it `[P1:EXP OS-22]`.
- Long-lens singles on a blank wall lose geography; check orientation at sequence level `[P1:15 RM-C7]`.
- A near-lens eyeline in a generated shot becomes a look into the lens `[P1:15 RM-C3]` (threshold is provider data).
- Three-point lighting is a studio standard, not motivation `[VP; S-CK-28]`; generators add rim light and haze unasked
  `[AI; ck-light-colour]`.
- A colour or exposure mismatch is a grade note, not a regeneration `[P1:15 RM-M4, RQ-13]`.
- Design set-ups inside the craft defaults (fcc-generation-planning: at most two people per generated shot, handled small objects as inserts, complex action split or off screen): a table of four is covered by singles, two-shots, over-shoulders and reactions;
  hand work is an insert. A beat's instrument is kept by a substitute inside the defaults
  (`references/shot-design.md` §3), never by forcing a shot beyond them. A shot beyond the defaults needs a card that
  qualified that exact configuration `[owner 2026-12-01]`.

## Procedure
1. Read the beat: what the audience must understand and feel, whose point of view (CK-07), what the edit needs.
2. Write one `camera-requirement` per shot (content by world identity, priorities, eye level of whom, ranges,
   motivation, stop condition). Set the scene's lens family and camera-height system.
3. Choose position for perspective, then lens for framing; compute size with F2/F3 against the shot-scale table.
4. Set height from the named subject's canon eye height for the pose; state any departure's motivation.
5. Design movement (type, rig, keyframes, motivation) or lock off.
6. Write the `camera-spec`; ask fcc-previs-spatial to verify (camera.verify; without it, the arithmetic mock is class
   D-arith). Write the `lighting-plan` and look intent.
7. Correction loop on findings: diagnose origin (fcc-correction-loop), change the parameter on the defect's axis in the
   earliest artifact (requirement → spec → lighting), one variable per attempt, record `tried`, re-verify the same
   check and what it feeds. Blocking defects go to directing/previs, set defects to production design.
8. Self-check: every shot has purpose, computed size, eye level of whom, motivation for non-defaults, framing at
   start/key/end, FOV with dimension, sources for its light. Hand off specs to previs (verify), generation-planning
   (generation spec), color (look intent), editing (coverage role).

## Reference map
- Read `references/shot-design.md` when turning beats into shots, writing requirements, composition, foreground/background or coverage.
- Read `references/lens-height-movement.md` when choosing lens, distance, height, angle or movement, or when correcting a framing defect.
- Read `references/lighting-and-look.md` when writing the lighting plan, checking light continuity or handing look intent to colour.
- Read `references/failure-modes.md` when diagnosing a defective shot or reviewing someone else's camera work.
- Read `references/examples.md` for worked shot designs (two productions) and a corrected framing defect.
- Read `references/sources.md` for evidence labels and source ids behind each claim.
- Foundation (vendored): `references/foundation/ck-optics-perspective.md` (F1–F8), `ck-frame-scale.md`,
  `ck-camera-movement.md`, `ck-light-colour.md`, `ck-continuity-spatial.md`, `fcc-correction-loop.md`.

## Collaboration
- **fcc-directing** owns beats, staging intent and coverage strategy; you propose camera consequences (a shot that
  cannot exist from that staging) as findings, not by moving actors.
- **fcc-previs-spatial** measures your specs (camera.verify, camera.solve, continuity.check_cuts) and owns geometry
  verdicts; you own the creative fields of camera_spec and camera_requirement.
- **fcc-production-design**: practicals, window positions, wall removability; **fcc-color**: look intent → grade;
  **fcc-script-supervision**: eyeline targets, screen direction, practical states in the ledger; **fcc-editing**:
  cuttability and shot-pair parity; **fcc-generation-planning**: translates the spec into a generation spec.
