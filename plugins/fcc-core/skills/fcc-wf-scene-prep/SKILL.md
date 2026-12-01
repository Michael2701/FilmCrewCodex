---
name: fcc-wf-scene-prep
description: "Procedure: prepare one scene into a reviewed scene package (beats, performance, blocking, cameras, continuity, coverage) before spend. Use when asked to prepare or plan a scene for shooting. Not for one-discipline questions (see fcc-directing)."
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-foundation: "fcc-authority,fcc-correction-loop,fcc-production-records"
  fcc-foundation-version: "0.1.0"
  fcc-requires: "fcc-directing,fcc-performance,fcc-previs-spatial,fcc-cinematography,fcc-script-supervision,fcc-editing"
  fcc-requires-mode: "all"
---

# Scene preparation

**Authority.** The locked screenplay, canon and approved decisions bind this workflow; the newest dated binding rule
wins. Inside a valid delegation the agent makes the staging, camera, performance and coverage decisions and records
them; story, dialogue, identity, canon and creative-brief changes are escalated (fcc-authority); production decisions are made, not asked.

## When to use
`/fcc-wf-scene-prep <scene>` — or when the user asks to "prepare", "plan" or "break down for shooting" a scene. Use for
every scene before reference frames or generation. A scene already prepared is updated through a change request, not
re-prepared from scratch.

## Required skills
Load: fcc-directing, fcc-performance, fcc-previs-spatial, fcc-cinematography, fcc-script-supervision, fcc-editing.
Add fcc-production-design if the set is not yet specified, fcc-casting-identity if a character lacks an identity spec
— only when needed (the six core bodies are ≈ 15k tokens; post-compaction re-attachment caps at 25k).

## Inputs
Locked screenplay scene; canon (characters with heights/eye heights by pose, set spec, props); approved decisions and
style rules; the breakdown (fcc-wf-breakdown) if it exists; production state. Depends on: screenplay locked; set and
character identity specs exist (else run their skills first or mark the dependent fields UNKNOWN).

## Outputs
`<plans>/<scene>/scene-package.md` (template in fcc-directing) with discipline-owned sections; `blocking.yaml`,
`camera-specs.yaml` (fcc-previs-spatial / fcc-cinematography templates), `performance.yaml`, `continuity-ledger.yaml`,
`coverage-plan.yaml`; one `shot-record.yaml` entry per shot (fcc-directing; schema `shot_record`) binding them by path and
hash; production-state units `planned → reviewed`; review record in `reviews/`.

## Decision authority
| Decision | Who |
|---|---|
| Beats, staging, marks, camera positions, lenses, heights, coverage, performance mechanics | Agent (delegated), recorded in `decisions_applied` |
| Disagreement between disciplines (e.g. lens vs safety coverage) | Agent decides inside delegation, records both positions |
| Any change to dialogue, story events, character identity, canon, the owner's creative brief or a protected decision | Owner (escalate with `reserved_basis`; continue other units) |
| Camera, blocking, framing, set detail, eyeline, screen direction, coverage, cut point — also revising an earlier director's choice or an infeasible spec | The directing role: FilmCrewCodex decides when `authority.director` is `filmcrewcodex` (alternatives rendered and compared, recorded in `decisions_applied`) |
| Plan PASS | Independent reviewer (verification only; not acceptance) |

## Steps
1. **Read state and inputs.** Production state, screenplay scene, canon, decisions. Note declared exceptions.
2. **Directing (fcc-directing).** Dramatic question, beats, turning point, what the audience must understand and feel,
   staging intent, centre of interest per beat; then the **visual strategy** (scene package §1a) before any set-up:
   narrative POV and eye height, scale arc, shared frame vs singles, instruments per beat, all inside the craft
   defaults of generation planning (at most two people per generated shot, hand work as inserts; beyond them only with
   a qualifying card), a reason for every repetition. Variety is motivated, never arbitrary.
3. **Performance (fcc-performance).** Per beat and character: intention, stimulus, reaction, gaze targets in world
   terms, mechanics, timing; listening behaviour.
4. **Blocking (fcc-previs-spatial + directing).** Marks, paths, poses, door states, object interactions in set
   coordinates with canon heights. Run `blocking.validate` (or the skill's `blocking_check.py`) — fix collisions/reach
   before continuing.
5. **Coverage (fcc-editing), before any camera.** Cut pattern and coverage plan per beat (master/singles/reactions/
   inserts, handles) from §1a; every line has a usable angle and a reaction where needed; run `check_coverage.py`.
   Cameras are then solved for this cut pattern, as fcc-directing prescribes (design the cut before the shots).
6. **Camera (fcc-cinematography + previs).** Camera requirement per set-up of the coverage plan, then camera specs;
   verify with `camera.verify` (or `camera_check.py`): FOV, eye level for pose, required content in frame, occlusion.
   An instrument the camera cannot deliver goes back to step 2 (§1a) with a substitute, not silently dropped.
7. **Continuity (fcc-script-supervision).** Ledger in/out per shot: presence vs visibility, props/hands, wardrobe,
   doors, eyelines, screen direction; `continuity.check_cuts` if bound; the planned instruments per beat against the
   script (instrument departures).
8. **Self-check, then independent review** — `/fcc-wf-review` with dimensions directing, cinematography, performance,
   spatial, temporal, editing.
9. **Correction loop.** For each blocking finding: diagnose origin, correct the earliest artifact, re-run its validator,
   re-review the changed items (fresh packet). Record each turn in `open_corrections`.
10. **Record.** Units → `reviewed`; `decisions_applied` updated; open questions listed; `next` set (frames or previs).

## Checks and gates
Deterministic: blocking and camera validators (or the bound capabilities), ledger checker, schema validation
(`python3 -I .fcc/runtime/fcc.py validate camera_spec …`). Professional: independent review with 0 open F1–F3. No spend gate here (no paid
operation).

## Failure routes
| Failure | Return to |
|---|---|
| Collision / unreachable prop / door through body | step 4 (blocking) |
| Eye level wrong for pose, crop, occlusion | step 6, change the parameter on the axis of the defect |
| Eyeline/axis inconsistency | step 6 (camera) or 4 (staging) — whichever explains the geometry |
| Prop or presence contradiction | step 7, then re-check camera content |
| Missing reaction / uncuttable coverage | step 5, then re-solve the cameras it changes |
| Instrument lost or excluded without a card in scope; repetition without a reason | step 2 (§1a) |
| Beat has no visible correlate / intent unclear | step 2 |
| Screenplay or canon seems wrong | escalate (reserved); continue other scenes |

## Completion criteria
All shots have complete specs; validators pass or remaining findings are F4/F5; independent review PASS for the
current package hash; state updated; open questions recorded with the blocked units.

## Carry-forward
Canon heights are standing unless stated — compute eye heights for the pose. Presence ≠ visibility. Gaze targets are
named world objects/characters. Fix the earliest defective artifact; never adjust a downstream spec to hide an
upstream error. Declared exceptions are information. Record every delegated decision with its reason. No paid call
happens in this workflow.
