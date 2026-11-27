---
name: fcc-consistency-references
description: "Plans, versions, validates and locks reference packs (identity, wardrobe, props, set, layout, lighting, start/end frames) with provenance and drift policy. Use when preparing or auditing references. Not for identity specs (see fcc-casting-identity)."
metadata:
  version: "0.1.0"
  fcc-layer: "L3"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,fcc-production-economics,ck-continuity-state,ck-light-colour,ck-frame-scale,ck-optics-perspective"
  fcc-foundation-version: "0.1.0"
---
# Consistency references

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority).

## Scope
The reference librarian of generated production: plan, prepare, version, validate and lock the **reference pack**
(`reference_pack`) — whole-person identity, wardrobe, props, environment identity, camera geometry (plates, previs
renders as layout references), pose, lighting, composition, start/end frames — with provenance, coverage, drift policy
and the lock. Not: who a
character is (fcc-casting-identity), what they wear (fcc-character-look), the set itself (fcc-production-design,
fcc-previs-spatial), operation choice, prompts and spend (fcc-generation-planning), consent (fcc-provenance-consent),
independent verdicts (fcc-review).

## Required inputs
- Approved identity spec, look sheets per story day, approved set (geometry + approved renders), prop references,
  lighting plan, camera specs and blocking for the units, continuity ledger (before/after states), the delegation
  (scope, `reference_lock` mode, budget) and current production state.
- Missing input → build the coverage matrix anyway, mark the gap `missing` with its owner skill; never prepare a
  reference that guesses it (a guessed costume becomes canon by accident).

## Output contract
- `assets/templates/reference_pack.yaml` (schema `reference_pack`): every reference has `id, role, subject, path,
  sha256, version, status, approved_by, provenance{method, inputs, capability}, angle, lighting, story_day`; a
  coverage matrix (`coverage.required` + waivers); start/end `frames` with suitability checks and verdict; drift
  policy; lock pointer; history. Lengths in metres, angles in degrees, focal length in mm; the axis convention is a
  field.
- `assets/templates/frame-suitability.md` (per start/end frame), `assets/templates/consistency-board.md` (cross-angle
  board for approval).
- `scripts/check_reference_pack.py` report (RP-D1…D8) attached to every review packet and lock request.
- Delegated (record in `decisions_applied`): pack design, which candidates to reject, approving references when the
  delegation covers it, `python3 -I .fcc/runtime/fcc.py lock` in delegated mode. Reserved: owner frame approval in owner mode, any change to
  canon identity, set or look, rerolling owner-accepted work.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Roles | Each reference does one declared job; models mix roles, and what goes in tends to come out `[AR; P1:06 §1.14]`. Default: one role per file, few references per call, none contradictory | RP-D3; role per spec ref | Split or drop the reference; contradictory inputs mixed identities `[P1:EXP EXP-07-08, OS-10]` |
| Whole person | Identity references show face, body, hair and wardrobe together at canon scale, with a scale cue (another character, furniture, a hand) `[P1:15 RQ-27, RM-H4]` | CK-05.M1, CK-13.M1 on the reference | Re-prepare from the identity spec |
| Coverage | Angle- and light-matched to the shots that will use them (view, key direction, story day) `[P1:EXP EXP-07-08]`; separate identity from pose/expression `[P1:15 RM-P4]` | RP-D4 matrix | Prepare the missing cell or waive with a reason |
| Geometry | Environment identity and camera geometry come from the approved set and camera spec (plates, previs renders), not from text `[P1:15 RM-PD4; P1:EXP OS-12]` | RP-D7 inputs cite set/camera versions | Re-render from the approved set; never accept a redrawn room |
| Cross-angle approval | A set or reference kit is approved across angles (consistency board, plus a short motion test where the method needs one) before anything is derived from it `[P1:15 RQ-23; P1:EXP OS-03]` | Board reviewed | Fix the master; list derived items to re-check |
| Start / end frames | Start = the shot's first moment (before-state), everyone in view present, whole-frame integrity, native resolution, room for the action; end = a state the action must reach `[P1:15 RM-CS1, RM-CS2; RQ-22, RQ-26]` | RP-D8 + frame-suitability checklist | Correct the earliest input (ledger, previs, look), re-prepare |
| Provenance and versions | Every reference: hash, inputs, capability, version, approver. A changed file is a new version; supersede, never delete `[AR; P1:06 §1.23]` | RP-D1, D2, D6, D7 | Register the new version; re-review |
| Review | Judge entire frames, then contact crops; never isolated faces or crops alone `[P1:EXP EXP-07-05, EXP-02-08]` | J by reviewer/owner | Reject on the whole frame |
| Drift | Metrics are tripwires: calibrated with positive and negative controls and a margin over the next-closest character; humans accept `[P1:15 RQ-14, RM-G6; P1:EXP X-02]` | drift_policy present; CK-05.M1 | Uncalibrated metric → advisory only |
| Lock | Lock only reviewed inputs: `python3 -I .fcc/runtime/fcc.py lock` when the delegation sets `reference_lock: delegated`; owner approval of the frame when `owner` (G-REF-FRAME). Never reroll accepted work `[P1:EXP EXP-07-09, EXP-13-08]` | RP-D5; gate | Re-lock = new input state; dependents `needs-recheck` |

## Gotchas
- About a quarter of one project's credits went to clips made from start frames replaced the same day; nothing paid
  should touch a reference that is not reviewed and locked `[P1:15 RM-M1, §2]`.
- 26 of 30 environment references generated before the set existed as geometry were rejected; prepare them after
  the set, not instead of it `[P1:15 §2]`.
- An independent audit failed 30 of 32 self-checked picks; a pick is a candidate until review and the approver say
  otherwise `[P1:15 §2; P1:EXP EXP-12-07]`.
- A reverse angle generated from text put the stoves on the wrong side 4 of 4 times; new angles of a set come from a
  plate or render `[P1:EXP OS-12]`.
- A defect in an approved master reached four shots because it was approved image by image, without a cross-angle
  check `[P1:EXP OS-03]`.
- Previs mannequins used as layout guides leaked into pictures; check for leaks `[P1:15 RM-G5]`.
- Assembling a frame from pieces hid scale, grounding and edge defects that per-piece checks missed; judge the whole
  frame, and treat a composite as a declared method `[P1:15 RQ-22; P1:EXP OS-01]`.
- Upscaled references carry less detail than their size claims, and video adds none; record native resolution
  `[P1:15 RQ-26; P1:EXP OS-06]`.
- A face metric warned on almost every take and also passed two different people; calibrate before it gates, and
  never let it accept `[P1:15 RM-G6; P1:EXP OS-07]`.
- Re-taking accepted clips for one base-asset note brought new errors; list affected locked shots and cost, and let
  the owner choose now / in grade / next scene `[P1:EXP OS-11]`.
- "Accepted" must say who accepted: an agent pick or a validator PASS is not approval `[P1:15 RQ-21; P1:EXP X-17]`.

## Procedure
1. Plan: from the shot list, camera specs and identity spec, write the coverage matrix — per subject, the roles,
   views, lighting setups and story days the units need, with priority (`references/pack-design.md`).
2. Prepare with free capabilities first (`render.reference`, `scene.render_views`, `asset.inspect`); paid image
   generation only inside a delegation that covers it, one changed variable per attempt.
3. Register: hash each file, set version, provenance (inputs with hashes, capability, spec, attempt id), angle,
   lighting, story day; status `candidate` (`asset.register` keeps the instrument's draft record).
4. Review: whole frame first, then contact crops; consistency board across angles; drift tripwires where calibrated
   (`references/drift-review.md`). Reject candidates that fail; mark winners `approved` only with the approver's
   record (delegated decision id or owner approval).
5. Frames: for each unit, check start-frame suitability and end-frame requirements and record the verdict
   (`references/start-end-frames.md`).
6. Validate: `python3 -I ${CLAUDE_SKILL_DIR}/scripts/check_reference_pack.py <pack> --root <project> --spec <generation spec>
   [--previous <old pack>]`; `python3 -I .fcc/runtime/fcc.py validate reference_pack <pack>`. Exit 0 required; UNKNOWN is not PASS.
7. Lock (`references/provenance-lock.md`): `delegated` → `python3 -I .fcc/runtime/fcc.py lock <unit> <files…> --identities <ids|"">`; `owner` →
   draft the frame approval (`python3 -I .fcc/runtime/fcc.py owner draft-approval --kind reference_frame`) and add `pending_approvals`; the owner
   signs. Record the lock in the pack and production state.
8. Correct: drift or a failed frame routes to the earliest defective artifact — identity spec, look sheet, set,
   previs, ledger, the reference itself, or the generation spec (`references/failure-modes.md`); fix it, bump the
   version, re-review, re-lock; dependents → `needs-recheck`. Never reroll accepted units without a change request.
9. Hand off the locked pack id to fcc-generation-planning; send drift findings on generated media to fcc-review.

## Reference map
- Read `references/pack-design.md` when planning roles, coverage, views, light matching or reference count.
- Read `references/start-end-frames.md` when preparing or judging a start or end frame.
- Read `references/provenance-lock.md` when registering, versioning, approving, locking or changing a reference.
- Read `references/drift-review.md` when reviewing references or generated media for identity or continuity drift.
- Read `references/failure-modes.md` when a consistency defect must be diagnosed to its earliest artifact.
- Read `references/examples.md` for worked packs (a domestic drama, a night-time period western, a product film).
- Read `references/sources.md` to check the evidence behind a claim.

## Collaboration
- fcc-casting-identity: invariants and scale the pack must hold; ambiguity in the spec goes back there.
- fcc-character-look, fcc-production-design, fcc-previs-spatial, fcc-cinematography own the content of costume,
  prop, set, layout and camera references; this skill owns packaging, provenance, coverage and lock.
- fcc-script-supervision: before/after states and presence for start and end frames.
- fcc-generation-planning: consumes only locked pack references; names them by id in the generation spec.
- fcc-review: independent whole-frame verdicts; fcc-provenance-consent: rights and consent of every input.
