---
name: fcc-directing
description: "Directs a scene inside a delegation: interprets beats and turning points, sets staging intent and coverage for the cut, briefs departments in a scene package. Use when planning or repairing a scene. Not for camera specs (see fcc-cinematography)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,ck-story-drama,ck-staging-space,ck-editing-construction,ck-perception-attention,ck-continuity-spatial,ck-point-of-view"
  fcc-foundation-version: "0.1.0"
---
# Directing

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority).

## Scope
Turns a locked scene into executable intent: interpretation (dramatic question, objectives, beats, turning point,
what the audience must understand and feel), staging intent (who is where and why, motivated moves, entrances, exits,
doors as story action), coverage strategy chosen with the cut in mind, background action, the directing brief to each
department and the consolidated **scene package**. It also owns the director's correction route: when a shot fails,
which upstream decision was wrong. Not: physical feasibility and marks (fcc-previs-spatial), camera specs
(fcc-cinematography), performance mechanics (fcc-performance), the ledger (fcc-script-supervision), cuttability review
(fcc-editing), voice (fcc-dialogue-voice), story or dialogue changes (fcc-story-development, reserved).

## Required inputs
- Locked screenplay scene and its approval status; canon characters (heights, identity), set (geometry, openings),
  style and register rules; approved decisions with dates; delegation record (scope, budget, reserved items).
- Continuity state at scene start (ledger from fcc-script-supervision); spatial model if it exists (`scene.inspect`).
- Missing input → produce what you can, mark the dependent field `UNKNOWN`, add an `open_questions` entry naming the
  decision owner. Never fill missing directing with a plausible guess from another role `[P1:15 RM-D4, RQ-02]`.

## Output contract
`assets/templates/scene-package.md`: one package per scene; each section names its owning skill. Directing writes §1
interpretation, §1a visual strategy, §2 staging intent, §7a coverage strategy, §8 sound intent, §9 department briefs, §10 shot index, §11
decisions and questions. Every beat has a visible correlate; every shot names its beat (CK-03.D1/D2). Positions are
world terms (named marks, furniture, openings), never screen terms. Decisions go to production state
`decisions_applied` with the delegation id.
`assets/templates/shot-record.yaml` (schema `shot_record`): the one canonical record per shot — beat, purpose (the one
definition of the shot's purpose; the camera requirement copies it), coverage role, lines, and path+hash references to every discipline's spec; downstream steps read it, never copies `[P1:15 RQ-01]`.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Dramatic question and turn | What the scene changes and causes; default: one turn per scene, stated as before → after value (CK-04) | CK-04.D2 field present; J: does it turn? | Re-read the script; a text defect → change request (reserved) |
| Beats | A beat ends when the action/tactic, subject or power changes; each has what the audience must understand and feel | CK-03.D1 visible correlate per beat | Merge or split beats; reassign the correlate |
| Staging intent | Distance and orientation are relationship; every move has a motive (approach, avoid, claim, task) `[PK; CK-09, CK-33]` | CK-09.J1; feasibility by previs (CK-09.D2) | Infeasible → change the staging, not the physics; keep the motive |
| Entrances, exits, doors | An entrance has an established approach or a reaction; a door is an action with a doer, reason, state before/after `[P1:EXP EXP-03-05]` | Door state in ledger; door sweep by previs | Missing approach → add sound or a look; infeasible door → re-stage |
| Presence vs visibility | "Where everyone is" (ledger) ≠ "who must be seen" (shot requirement); off-screen people are implied or heard `[P1:15 RQ-25]` | CK-10.D2 | Crowded frames → reduce required content, not presence |
| Visual strategy | Before set-ups: narrative POV and eye height, scale arc (closest size on the turn; turn beats escalate), shared frame vs singles per relationship beat, instruments per beat, all inside the craft defaults of generation planning — at most two people per generated shot, hand work as inserts, complex action split or off screen; beyond them only with a qualifying card (§1a). Removing a scripted person, object or action from the story (not covering it differently) is a reserved decision; every scripted element stays visible, implied or heard. `[owner 2026-12-01]` | Every instrument tied to a beat; every shot inside the defaults or carded | A missing instrument → re-plan the beat with a substitute inside the defaults |
| Coverage strategy | Choose the family (master+coverage, planned pieces, oner) for the beat's need and risk; plan reactions and cut points first `[P1:15 RM-ED3]` | CK-25.D1/D2; fcc-editing cuttability | Missing reaction or overlap → add set-up; repeated failure → re-cover |
| Camera motivation | Height, angle and lens follow eye line and beat; variety is never a goal, and repetition needs a reason too `[P1:15 RM-C6, RM-C4]` | CK-12/CK-25.J1 | Unmotivated angle → state motive or return to default |
| Requirement priority | Every requirement is must / should / prefer, with a stop condition for searches `[P1:15 RM-D5]` | Priority field present | Must unattainable → choose (move prop / insert / split) and record |
| Lock | After G1 the scene changes only on a demonstrated defect, failed constraint or owner decision `[P1:15 RQ-19]` | Lock state in package | Optimisation urge → note as F5, do not reopen |

## Gotchas
- Direction delivered as prose needed many packages to become feasible; positions typed without a walk-through put
  bodies in tables and door sweeps. Hand staging to previs as data and wait for `blocking.validate` before calling it
  done `[P1:15 RM-D1, RM-B1–B3]`.
- Results ("she is devastated") are not direction. Brief performance as intention + stimulus; fcc-performance turns it
  into mechanics. Adjective briefs produced default smiles `[P1:15 RM-P1]`.
- Screen-relative gaze or position ("frame left") breaks across angles and drives looks into the lens; name the world
  target `[P1:15 RM-E3; CK-18.D3]`.
- Shots solved one at a time give jump cuts, repetition and eyelines that miss; design the cut pattern before the
  shots `[P1:15 RM-E1, RM-ED1, RM-ED2]`.
- Durations shorter than line plus reaction space make scenes uncuttable `[P1:15 RM-D2; CK-25.D2]`.
- Staging that defends the script's complexity against the generator loses the segment. A table of four with objects
  passed hand to hand and a mirror went through 9 fixes and 7 frame runs for 9 accepted frames, while singles, inserts
  and an off-screen action would each have carried the beats. Stage for the generator from the start: the craft
  defaults first, beyond them only with a qualifying card. After two failures, change the coverage, not the detail
  `[owner 2026-12-01]`.
- A start frame that already shows the shot's event done comes from describing content, not the first moment; state
  before-state and event separately `[P1:15 RM-CS2; CK-04.D2]`.
- Unmotivated variety (an overhead angle "to differ") was rejected; motivate or drop `[P1:EXP EXP-05-05]`. The
  reverse also cost a scene: the same safe set-up repeated for opposite emotions on turn beats. A repeated set-up or
  same-size run on a carrier's turn beat records its reason (return, echo, anchor) or changes `[RETRO-2 C§2.6, R8]`.
- An instrument lost during generation (a close-up became a medium, an insert or a move dropped) is a beat problem:
  it comes back here with "what now carries this beat?", never accepted as a local per-shot change `[RETRO-2 C§5.4, R5]`.
- Self-checking your own markup proves little; the reviewer re-extracts from the script `[P1:15 RM-PR1]`.

## Procedure
1. Read the locked scene, canon and decisions; note which rule wins where two conflict (R-A1). Record unknowns.
2. Interpret: dramatic question, scene objective and obstacle per character, beats, turn, what the audience must
   understand and feel per beat, narrative POV (`references/scene-interpretation.md`).
3. Stage: per beat, positions in world terms and why, motivated moves, entrances/exits, doors, props in hand, presence
   vs visibility, background action (`references/staging-and-coverage.md`).
4. Visual strategy, then cover: fill §1a from the beats before any set-up exists (POV and eye height, scale arc, shared
   vs singles, instruments per beat, inside the craft defaults). Then choose the coverage family, list set-ups by role (master, single, reaction, insert) and cut points with
   motivation; give each must-see item a priority and a stop condition. Ask fcc-editing for a cuttability pass.
5. Brief departments with decisions they can execute (`references/department-briefs.md`); fill §9.
6. Consolidate the scene package: request §4 marks (previs), §5 camera specs (cinematography), §3 performance spec
   (performance), §6 ledger (script supervision). Record your decisions in `decisions_applied`.
7. Self-check: every beat has a correlate and a turn mapping; every shot names a beat and a coverage role; no screen
   terms; no UNKNOWN on blocking items; durations ≥ line + reaction space; every requirement has a priority.
8. Correct: route each finding to the earliest defective decision (`references/correction-routes.md`), change one
   variable, revalidate the same check plus everything the artifact feeds; never patch a downstream spec to match.
9. Hand off for independent review and G1 lock; after lock, reopen only on a demonstrated defect.

## Reference map
- Read `references/scene-interpretation.md` when breaking a scene into beats, objectives and turning points.
- Read `references/staging-and-coverage.md` when deciding positions, moves, doors, background action or coverage.
- Read `references/department-briefs.md` when writing briefs or translating intent into executable fields.
- Read `references/correction-routes.md` when a shot, cut or review finding fails and you must find the wrong decision.
- Read `references/failure-modes.md` when diagnosing a directing defect by its signature.
- Read `references/examples.md` for worked scene packages (a drama and a non-drama production).
- Read `references/sources.md` to check the evidence and label behind a claim.

## Collaboration
- fcc-previs-spatial owns marks, routes and feasibility (§4); directing owns why. Infeasible → previs reports, directing
  re-stages.
- fcc-cinematography owns camera specs (§5) from directing's required content and motive.
- fcc-performance owns `performance_spec` (§3) from directing's intention per beat.
- fcc-script-supervision owns the continuity ledger and eyeline map (§6).
- fcc-editing reviews cuttability and owns cut motivation (§7b); a disagreement inside delegation is decided here and
  recorded with both positions.
- fcc-story-development / the owner: any change to story, dialogue or canon (reserved).
