---
name: fcc-generation-planning
description: "Generation planning for AI shots: specs, operation and method, timed beats, risk, cost and retry policy, regenerate-or-route decisions. Use when preparing, costing or redoing a generated shot. Not for post repair (see fcc-vfx-supervision)."
metadata:
  version: "0.1.0"
  fcc-layer: "L3"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,fcc-production-economics,ck-human-behaviour,ck-camera-movement,ck-continuity-state,ck-continuity-spatial,ck-editing-construction"
  fcc-foundation-version: "0.1.0"
---
# Generation planning

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority). This skill prepares, decides within delegation and recommends; it **never spends**: every
paid call goes through the bound capability and the gate.

## Scope
Translating directorial intent into a generation spec per unit; operation and method choice (still → video,
reference-guided, first/last frame, split actions); action decomposition and timing; character and camera behaviour;
physical constraints; reference selection (with fcc-consistency-references); risk class and failure anticipation;
provider limits as dated, scoped T4 notes; lock-before-spend; estimates, budget and retry limits; evaluating attempts
against the spec; repair and regeneration decisions. Not: directing the scene (fcc-directing), camera design
(fcc-cinematography), verdicts on packets (fcc-review), qualifying models (fcc-model-qualification), budgets and
schedules (fcc-producing), cutting (fcc-editing).

## Required inputs
Locked: directing brief (beats, purpose), blocking and camera spec with `camera.verify` result, performance spec,
continuity ledger shot (state_in/out, presence, visibility), approved reference pack and start frames with hashes, the
signed delegation (units, operations, budget, retry_limit, reserved items), project capability cards (T4, dated).
Missing → write the spec as far as it goes, mark the gap, set status `draft`; never fill a beat, mark or gaze target
by guessing; ask the owning skill.

## Output contract
- `assets/templates/generation_spec.yaml` — schema `generation_spec` (shared): unit, operation, method, duration_s,
  handles, start/end frame and references with sha256 and roles, start/end state, beats `{t_start, t_end, who, action,
  gaze_target, mechanics}`, character and camera behaviour, physical constraints, must_not, risk_class, anticipated
  failures, provider_notes, retry_policy, estimate, acceptance, identities, provenance.
- `assets/templates/generation_plan.yaml` — scene spend plan: vertical slice, lock sequence, units, totals, stop rules.
- `assets/templates/attempt_log.yaml` — per attempt: spec hash, gate result, observation, finding, failure class,
  origin, hypothesis, one changed variable, decision, waste class.
- `scripts/check_generation_spec.py` — GS-D1…D10 (completeness, timing, gaze, presence, hashes, retry, estimate).

## Core decisions
| Decision | Default and why | Evaluate | If it fails |
|---|---|---|---|
| Coverage within the generator's limits | Design for the generator FIRST; craft defaults need no evidence: at most **two people per generated shot** (a table of four → singles, two-shots, over-shoulders, reactions); **hand work with small objects is an insert**, the person shown before or after without hands, the action read from posture and sound; complex action split or off screen. Beyond the defaults only with a card qualifying that exact configuration `[owner 2026-12-01]` | GS-D10; plan review | Redesign the coverage; never defend the composition with fix after fix |
| Intent → spec | State what the audience must understand, then observable mechanics; adjectives do not reach the image `[P1:15 RM-P1, RQ-09]` | CK-31.D1; GS-D2 | Ask directing/performance for the missing beat |
| Operation | `video.from-key` from an approved, locked start frame; `video.between-keys` when the end state matters (handoff, arrival, occluded set); `still.*` first for anything new `[P1:15 RQ-12; 06 §1.12]` | GS-D1 prerequisites | Change operation, or prepare the missing frame |
| Method | One unit = one main action; split interactions into cuttable singles; re-cover rather than retry what the generator cannot hold `[P1:15 RM-ED3, RM-E4]` | GS-D2 primary; GS-D10 | Fallback route recorded before spend |
| Timing | Beats inside the clip; clip ≥ cut + handles; reaction after its trigger `[P1:15 RM-P3, RQ-10]` | GS-D2; CK-25.D2 | Re-time or split |
| State and gaze | Start state = ledger `state_in` (before the event); gaze targets are present world ids `[P1:15 RM-CS2, RM-E3]` | GS-D3/D4 | Fix ledger or spec, not the prompt |
| Risk | Classify per unit; 3+ people, off-screen gaze with two faces, physical events, handoffs = high `[P1:15 RM-G1, RM-E4; 06 §1.16]` | GS-D10 | Add anticipated failures and fallback |
| Provider limits | Dated, scoped T4 notes are evidence that can widen or narrow the craft defaults; simplifying never needs one (`references/provider-notes.md` §5–6) `[P1:15 RQ-11, §8; owner 2026-12-01]` | GS-D8; review DD-12 | Re-qualify before planning beyond the defaults |
| Spend | Lock only reviewed inputs; estimate; dry-run the gate; spend only inside the delegation `[P1:15 RM-M1]` | GS-D5/D7; `python3 -I .fcc/runtime/fcc.py check` | Stop; escalate budget questions |
| Attempt review | Whole frame, used interval, against acceptance criteria; metrics reject, people accept `[P1:15 RQ-14, RQ-21]` | attempt log | Classify and route |
| Repair | Failure class → route; one changed variable with a hypothesis; planning defects upstream; recoverable → post; `model-limitation` or a repeated `behaviour-miss` → **redesign the coverage**, not another attempt. **Two failures → stop** (fcc-correction-loop stop 6) `[P1:15 RQ-13, RM-M3, RM-M4; owner 2026-12-01]` | GS-D6; G-RETRY | Redesign or escalation packet |

Delegated (record in `decisions_applied`): operation, method, beat timing, references chosen from the approved pack,
risk class, retry use within the limit, rejecting attempts, switching to a planned fallback. Reserved: budget increases,
anything changing story, dialogue, identity or the creative brief; a workaround that lowers the approved creative bar
is a compromise the owner approves `[06 §6 rule 3]`.

## Gotchas
- Defending scripted complexity (four at a table, objects hand to hand, a mirror) cost a segment for 9 frames.
  Failing twice means the method is wrong `[owner 2026-12-01]`.
- Regenerating from an unchanged spec repeats a planning defect; most the reference production rejections were behaviour failures that
  recurred until the plan changed `[P1:15 §2, §4.1]`.
- Spend before inputs were locked was the largest waste (≈ 26 % superseded upstream, ≈ 45 % with pre-lock rejects)
  `[P1:15 §2, RM-M1]`.
- A limit seen on one model ("tail frame needs high resolution") was applied to all models; scope and date every note
  `[P1:EXP X-20, OS-04]`. The reverse also happens: a provider refused an end (tail) image at its lowest resolution,
  and the refusal surfaced only at the paid submit. Plan the resolution together with the method (start + end frames
  need the tier that accepts an end image) and make the free dry run show the provider's preflight `[RETRO-2 D§2 C3]`.
- Colour and exposure differences go to the grade, never to regeneration `[P1:15 RM-M4]`. More: `references/repair-and-regeneration.md` § Other gotchas.
- An agent's pick is not "accepted"; only owner/director acceptance locks `[P1:15 RQ-21]`.
- Long batches hide systematic defects; run the first item alone `[P1:15 RM-M5]`.
- Shooting video before the scene's animatic with its lines fixes the plan lengths and the line onsets at the most
  expensive stage. Build the animatic on the approved start frames first, every time, without being asked; the
  project's tool refuses a paid clip that the current animatic does not hold (ADR-0037) `[owner 2026-11-28]`.
- A frame described sharp beyond its depth of field is redrawn wider. Close singles worded with the whole set "in
  place" and "deep focus" made the generator pull the camera back. Write the spec from the camera spec's focus band
  (CK-14.D5): name the person and what they touch, and leave the set outside the band as soft
  `[owner 2026-11-28; production validation]`.

## Procedure
1. **Plan the scene.** Fill `generation_plan.yaml`: units in order, risk, method, estimate per unit, totals within the
   delegation. Check every unit against the craft defaults (Core decisions, first row) and redesign the coverage
   before anything is generated. Then **pilot the 2–3 hardest units** through the whole path (frames, clip, cut)
   and measure rejects and spend before planning the rest (`references/risk-economics-and-gates.md`).
2. **Write each spec** from the locked upstream artifacts (`references/spec-writing.md`): intent, operation and method
   (`references/operations-and-methods.md`), start/end state from the ledger, beats with mechanics, behaviour,
   constraints, risk, provider notes (`references/provider-notes.md`), retry policy, estimate, acceptance.
3. **Check.** `python3 -I ${CLAUDE_SKILL_DIR}/scripts/check_generation_spec.py <spec> --root <project> --delegation-limit N`; fix own
   findings; route upstream ones (step 7). Request independent review when the delegation requires it.
4. **Lock and dry-run.** `python3 -I .fcc/runtime/fcc.py lock <unit> <files> --identities …`; then `python3 -I .fcc/runtime/fcc.py check <capability> <unit> --estimate N`
   and read the gate result (G-AUTH, G-REF-FRAME, G-BUDGET, G-RETRY, G-CONSENT). Deny → fix the cause; never route around it.
5. **Execute** through the bound capability only; one item first in any batch.
6. **Review the attempt** against the spec; write the attempt log entry (observation, finding, failure class, origin).
7. **Route** (`references/repair-and-regeneration.md`): accept → hand to editing; stochastic → retry within limit;
   behaviour miss → one changed variable with hypothesis; spec/planning/reference defect → correct the earliest
   artifact, re-check, re-lock; recoverable → post; model limitation → redesign the coverage; two failures → stop
   (fcc-correction-loop stop 6).
8. **Self-check and hand off:** spec PASS, lock hash = spec inputs, attempt log complete, spend read from
   `analytics.spend`, unit status updated, waste classes tagged, lessons recorded as candidates.

## Reference map
- Read `references/spec-writing.md` when translating a beat into a spec (beats, mechanics, gaze, behaviour, constraints).
- Read `references/operations-and-methods.md` when choosing the operation, method, split or fallback.
- Read `references/risk-economics-and-gates.md` when classifying risk, estimating, planning budget or running the gate.
- Read `references/repair-and-regeneration.md` when reviewing an attempt or deciding retry, repair or re-plan.
- Read `references/provider-notes.md` when a provider limit or capability card affects a shot.
- Read `references/failure-modes.md` when a generation defect needs diagnosis.
- Read `references/examples.md` for worked specs (a maritime drama and a generated dialogue scene).
- Read `references/sources.md` for evidence behind each rule.
- Foundation: `references/foundation/fcc-production-economics.md`, `references/foundation/fcc-correction-loop.md`,
  `references/foundation/ck-human-behaviour.md`, `references/foundation/fcc-capabilities.md`.

## Collaboration
- **fcc-directing / fcc-performance** own intent, beats and mechanics; you translate, never invent.
- **fcc-cinematography** owns camera spec and camera move; you copy, and route gaze-to-lens or framing defects back.
- **fcc-script-supervision** owns the ledger; you take state_in/out, presence and visibility from it.
- **fcc-consistency-references** owns reference packs and drift policy; you choose from approved packs by role.
- **fcc-model-qualification** writes T4 capability cards; you cite them, dated.
- **fcc-producing** owns budget and schedule; budget increases are owner decisions.
- **fcc-review** gives independent verdicts; **fcc-editing** decides whether an accepted shot cuts.
