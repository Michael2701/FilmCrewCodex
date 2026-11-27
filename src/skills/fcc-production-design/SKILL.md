---
name: fcc-production-design
description: Designs the world as measured, referenced data (look bible, sets with dimensions and openings, dressing, props with states, period, wear, photoreal 3D sets). Use when specifying or repairing a set. Not for camera solving (see fcc-previs-spatial).
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,ck-world-authenticity,ck-staging-space,ck-continuity-state,ck-light-colour"
  fcc-foundation-version: "0.1.0"
---
# Production design

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority).

## Scope
The story world as one consistent, measurable design: world/look bible, set list, spaces with real dimensions and
elevations, openings (doors with hinge, swing and angle range; windows; views through them), set dressing, props with
continuity-relevant states, graphics, period and cultural research, wear, visual-development briefs, and the
methodology for photorealistic 3D environments (references, geometry, scale, materials, wear, lighting motivation,
multi-angle approval). Not: geometric verification of bodies, cameras and sightlines (fcc-previs-spatial), lighting
plans (fcc-cinematography), costume and HMU (fcc-character-look), per-shot state ledger (fcc-script-supervision),
reference packs over time (fcc-consistency-references), grade (fcc-color).

## Required inputs
- Locked screenplay and its approval status; canon (world, sets, style rules, period/locale, declared departures);
  approved decisions with dates, including owner-approved images; the delegation record.
- Directing brief (what each space must do dramatically) and the shot list's planned camera sites, if they exist.
- Existing set model or instrument report (`scene.inspect`); a text description never outranks measured geometry.
- Missing input → specify what you can, mark the field `UNKNOWN` or list it under `assumptions` with who confirms it;
  never invent a canon value silently `[P1:15 RM-PD5, RQ-02]`.

## Output contract
- `assets/templates/environment_spec.yaml` (schema `environment_spec`): one per set and version. Explicit `units`
  (metres, degrees) and `axes` (x, y, z, handedness, origin); spaces with bounds and ceiling; openings in world terms;
  furniture with footprint, height, working surfaces and dimension source; materials with wear; practicals with allowed
  states; reference images by role; `assumptions`; `deltas` (model vs approved image); `approvals` split into
  **geometry** and **realism**. Validate: `python3 ${CLAUDE_SKILL_DIR}/scripts/check_environment_spec.py <spec>` and `python3 -I .fcc/runtime/fcc.py validate environment_spec`.
- `assets/templates/world-bible.md` (world rules, palette, period, wear logic, departures).
- `assets/templates/props-list.yaml` (hero/background props, scale anchor, states, which scenes; feeds the ledger).
- `assets/templates/environment-approval.md` (multi-view board, geometry and realism verdicts kept apart).
- `assets/templates/visual-development-brief.md`, `assets/templates/period-research-pack.md`.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Space and dimensions | Blocking, cameras and reach inherit every dimension; default: each staging-relevant size and elevation comes from a cited real/period reference or is a listed assumption `[P1:15 RM-PD1, RM-PD5]` | CK-08.D2, CK-40.D2, ES-08 | Unreferenced size → source it; changed size → dependents `needs-recheck` |
| Openings | A door is hinge point, closed leaf, side it opens into and angle range in world coordinates; "left-hand door" is ambiguous across standards `[VP; S-P3-PD-03]` | ES-03, ES-04, ES-07 | Fix the spec, never the render |
| Authority between sources | Declare the order (e.g. approved image > canon model > this spec > dressing assumptions) and log each delta `[P1:15 RM-PD2, RQ-17]` | `deltas` complete | Undeclared order → ask once, record |
| Dressing and props | Every object says something about character and world; recurring props get one approved reference with a scale anchor and per-scene states; hazard/attention props only where scripted `[VP; S-P3-PD-04; P1:15 RM-CS3, RM-H4, RM-O3]` | CK-22.D1 via ledger | Drift → reference/state fix upstream |
| Wear and age | Wear is a design parameter tied to period, use and character, placed where use happens `[P1:15 RM-PD6; VP; S-P3-PD-04]` | CK-08.D2 wear present; J | "Too new" → wear pass on materials only |
| Period and culture | Research pack per period/locale; anachronism lists; experts judge authenticity — a model cannot certify it `[CK-40]` | CK-40.D1/.M1; CK-40.J1 human | Route questions to a human expert via fcc-review |
| Realism vs geometry | Two separate verdicts. Convincing-but-wrong and correct-but-fake have different origins and fixes (`references/photoreal-3d-environments.md`) | ES-09; render views | Wrong → spec/model; fake → materials, wear, light, render |
| Multi-angle approval | A set is approved across every planned camera site plus reverses and through-opening views, not from one hero image `[P1:15 RQ-23; P1:EXP OS-03, OS-18]` | `scene.render_views` board | Missing views → render them before anything is derived |
| Lighting motivation | Design declares practicals, windows, orientation and time of day; the DP lights from them `[CK-34]` | CK-34.D1 hand-off | Unmotivated source → cinematography |

## Gotchas
- A set can look perfect and be spatially wrong: extra windows, stoves on the wrong side in a reverse, a missing
  table — all recorded when angles were made independently `[P1:EXP EXP-01-01, OS-12]`. (The record shows duplicated
  *windows*; a duplicated door is not recorded, EXP-01-02.) Judge geometry against the spec, not against beauty.
- Furniture sized from intuition breaks blocking later: a 0.50 m table was "too narrow, such don't exist"; deepening it
  moved marks and shrank the aisle `[P1:15 RM-PD1]`. Reference sizes before previs consumes them.
- Unstated z values become silent assumptions (worktop, seat, sill heights) `[P1:15 RM-PD5]`.
- An approved plate is not proof of geometry; a weak edge check passed a stove floating in a corner `[P1:15 RM-PD3]`.
- Two sources of truth (numbers vs an approved picture) need a declared winner and a delta log `[P1:15 RM-PD2]`.
- Coordinate words ("south", "left") flipped a door into a toilet; state axes and handedness in every hand-off
  `[P1:15 RM-PR2]`.
- New-looking surfaces where history is needed read false to the owner `[P1:15 RM-PD6]`; but "too old" fails too
  `[VP; S-P3-PD-04]`.
- Grey blockout left inside a detailed scene and a black haze boundary drove a rejection; run render-level QA before
  showing anything `[P1:15 RM-PD7]`.
- Dressing configured separately drifts from the script (kettle on the wrong stove) — derive it from the ledger
  `[P1:15 RM-CS4]`.
- Project looks (a window colour, a city, a year) are canon values, never library rules `[P1:15 §8]`.
- Scale validation depth to risk; full physical simulation is not mandatory everywhere `[P1:15 §8]`.

## Procedure
1. Read script, canon, decisions (R-A1: newest dated wins; name it). Run a script-to-canon diff of world facts (fixture
   counts, finishes, forbidden effects) before breakdown `[P1:15 RQ-31; CK-40.D1]`.
2. Break down: sets, scenes per set, what each space must do, props and practicals with states
   (`references/world-bible-and-breakdown.md`).
3. Research: period/locale pack, dimensional references, anachronism lists; open expert questions
   (`references/period-authenticity.md`).
4. Specify each set in `environment_spec` (`references/environment-spec-method.md`); list assumptions and deltas;
   record delegated choices (sizes, dressing, wear) in production state `decisions_applied`.
5. Run `scripts/check_environment_spec.py`; fix F1 items in the spec. Hand the spec to fcc-previs-spatial for
   `blocking.validate` and sightlines; hand practicals/windows to fcc-cinematography.
6. Realise the environment (3D or plate) with the instrument; render the approval views (`scene.render_views`);
   judge geometry and realism separately on `environment-approval.md` (`references/photoreal-3d-environments.md`).
7. Self-check: units/axes stated, every opening complete, sizes sourced, wear stated, every planned view rendered,
   no realism verdict standing in for geometry, no canon value invented.
8. Correct: classify the defect (geometry / realism / dressing state / period), fix the earliest artifact (spec →
   model → materials → render), re-render all views the change touches, revalidate; approved items change only by
   change request (`changes/CR-NNN.md`) with an invalidation list.
9. Hand off for independent review; approval of geometry and realism is the owner's (record, not your verdict).

## Reference map
- Read `references/world-bible-and-breakdown.md` when building the look bible, set list, dressing, props or graphics.
- Read `references/environment-spec-method.md` when filling `environment_spec`, choosing dimensions or declaring axes.
- Read `references/photoreal-3d-environments.md` when building, rendering or approving a photoreal environment, or
  when it looks right but is wrong (or the reverse).
- Read `references/period-authenticity.md` when the world is set in a real period/culture or an invented one modelled
  on it.
- Read `references/failure-modes.md` when diagnosing a design defect by its signature.
- Read `references/examples.md` for worked specs (a period cottage and an invented habitat; one evidence case).
- Read `references/sources.md` to check the evidence and label behind a claim.

## Collaboration
- fcc-previs-spatial verifies geometry (collisions, door sweep with bodies, reach, sightlines); this skill owns the
  dimensions it checks against. Disagreement on a size: previs reports, design decides within delegation, canon
  changes go to the owner.
- fcc-cinematography owns lighting from the practicals and windows declared here; design owns where they are.
- fcc-script-supervision owns per-shot states (doors, practicals, props); design owns which states exist.
- fcc-consistency-references packages approved environment and prop references; fcc-character-look owns costume and
  HMU and shares the palette; fcc-color owns the grade; fcc-review routes CK-40.J1 to a human expert.
