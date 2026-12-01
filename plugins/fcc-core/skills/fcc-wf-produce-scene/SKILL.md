---
name: fcc-wf-produce-scene
description: Autonomous production of an authorized scene from locked screenplay to reviewed assembled cut inside a signed delegation — preparation, previs, references, gated generation, repair, assembly, sound, records.
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-invocation: "explicit"
  fcc-foundation: "fcc-authority,fcc-correction-loop,fcc-production-economics,fcc-production-records"
  fcc-foundation-version: "0.1.0"
  fcc-requires: "fcc-wf-scene-prep,fcc-wf-previs,fcc-wf-references,fcc-wf-shot-generation,fcc-wf-sequence,fcc-wf-sound-post,fcc-wf-review,fcc-wf-change-request,fcc-wf-retrospective"
  fcc-requires-mode: "per-stage"
disable-model-invocation: true
---

# Produce a scene (autonomous, inside delegation)

**Authority.** The owner provides the creative brief and resources once, as a signed delegation; inside it the agent
**is the director** (`authority.director: filmcrewcodex`) and produces without asking: camera, blocking, framing, set
details, eyelines, coverage, cut points, sound — including revising an earlier director's decisions and resolving specs
that cannot be built — are decided with rendered, compared alternatives and recorded. Reserved decisions (story,
dialogue, identity, canon, the creative brief or a protected decision, budget, scope, consent/rights, purchases,
release, final acceptance) are escalated with `reserved_basis` and evidence while other work continues.
The agent never creates, extends or alters its own delegation.

## When to use
`/fcc-wf-produce-scene <scene>` when the owner has assigned a scene and a delegation exists (or the owner asks for one
to be drafted).

## Required skills
Per stage, as in the sub-workflows: fcc-wf-scene-prep, fcc-wf-previs, fcc-wf-references, fcc-wf-shot-generation,
fcc-wf-sequence, fcc-wf-sound-post, fcc-wf-review, fcc-wf-change-request, fcc-wf-retrospective. Load each stage's
skills when the stage starts, not all at once (context budget).

## Inputs
Signed delegation (`python3 -I .fcc/runtime/fcc.py records`); locked screenplay; canon; approved decisions; bindings (`python3 -I .fcc/runtime/fcc.py capabilities`); state.
Depends on: a signed delegation, an owner-approved binding configuration, a locked screenplay, canon.

## Outputs
Everything the stage workflows produce, plus an assignment record in production state and a completion report.

## Decision authority
| Who | Decides |
|---|---|
| Owner (signed records) | delegation scope, budget, retry limit, lock mode, reserved decisions, final acceptance |
| Agent | all delegated production decisions (fcc-authority list), recorded in `decisions_applied` |
| Reviewer | verification findings |
| Tools/gate | technical validation, spend preconditions |

## Steps
0. **Authorization.** `python3 -I .fcc/runtime/fcc.py records` — find a valid delegation covering the scene's units and
   operations. None → draft ONE for the whole scene or segment with `owner draft-delegation` (unit pattern, every
   paid operation, one `--budget LIMIT UNIT [OPERATION …]` per resource from the breakdown estimate, retry limit, lock
   mode, expiry, reserved list; the statement is generated from these fields) and ask the owner to sign it in a
   terminal; do free stages meanwhile. Per-capability attempt caps belong in the bindings, not in extra delegations.
1. **Assignment.** Record `assignment` in state (id, delegation id, goal, scope, start). Check `python3 -I .fcc/runtime/fcc.py capabilities` for
   missing capabilities and plan substitutes.
2. **Prepare** (fcc-wf-scene-prep) → reviewed scene package.
3. **Previs** (fcc-wf-previs) → feasibility PASS, environment approval, animatic.
4. **References** (fcc-wf-references) → locked or signed-approved inputs per unit.
4a. **Animatic with the lines, always, unasked** (ADR-0037): as soon as the start frames are approved and the lines
   have takes, build the scene's animatic in the project's NLE (DaVinci Resolve where bound). Each unit stands on its
   approved start frame for its planned length, with the takes laid at their onsets (the approved take, else the
   candidates on separate tracks to choose from). The director selects and ranks the takes there and adjusts the
   lengths, where it costs nothing; the owner approves takes only where the project's authority config reserves them
   (`protected_decisions` or the delegation's reserved list). Video is generated only against the animatic's timing, and rebuilt whenever a frame, a take or a
   length changes.
5. **Pilot the hardest units, always.** Take the 2–3 hardest units (most people, hand work, mirrors, physical events)
   through generation and into a cut, after redesigning every unit to the craft defaults (fcc-generation-planning,
   first Core decision). Measure rejects and spend; update the estimate. If the scene cannot fit the budget, or the
   pilot fails twice (stop condition 6), stop and bring the owner the numbers and 2–3 coverage options before generating the rest
   `[owner 2026-12-01]`.
6. **Generate and repair** (fcc-wf-shot-generation) unit by unit; respect gate denials as stage routing.
7. **Assemble and review** (fcc-wf-sequence); route notes; minimal re-cuts.
7a. **Sequence review of the picked windows, required.** Before finish and before asking for acceptance, an
   independent review of kind `sequence` judges the windows the edit actually uses across every cut (rubric TC-8: an
   action, such as an exit through a door, is never shown twice; eyelines, direction, props and wardrobe across the
   cut). It must PASS. Any change after it (a retake, a new window, a re-trim) needs a new sequence review of the
   changed cuts and their neighbours; a per-clip review does not replace it.
8. **Sound** (fcc-wf-sound-post) as far as the delegation covers.
9. **Report and retrospective** (fcc-wf-retrospective): accepted cut for owner acceptance, spend vs budget, open
   escalations, lessons.

**Stage discipline.** At the start of every stage invoke that stage's workflow as a skill (Skill tool, e.g.
`fcc-wf-previs`) — never run a stage from memory of the bindings — and record `stage_skill` and the stage's
evidence (commands, renders, reports) in state. Visual stages end with a rendered preview that was inspected
(`render.reference`), not only a numeric check. Instrument and validator code (the project's CLI, Blender scripts,
tests) are not edited inside a production run: a tool defect is recorded as an open correction with origin
`technical-execution` and fixed in an engineering session with independent code review.

## Models and context (token economy, E36)
A run costs about *model calls × context re-read per call*; both are kept small by design.
- **Stages are short runs.** Run the scene as a chain: prep → frames → clips → cut/sound/finish → final review. Each
  stage starts from the state files only (a fresh session), ends at its stage gate, and writes a handoff of at most
  40 lines into the state (what is done, what is open, the next command, the ids that matter). The stage's turn and
  spend limits come from the project's configuration, not from the agent.
- **Who does what.** The orchestrator model runs the commands, reads state and text results, and writes records; the
  project may choose a cheap orchestrator with the strongest model called as a subagent **only** for director
  decisions and for looking at frames and clips (narrow brief, downscaled sheets, a short verdict back), or the
  strongest model as orchestrator with cheaper workers. Whichever layout the project sets, the strongest model is never
  used for bulk text, batch commands or bookkeeping.
- **Images never enter the main context.** Only subagents look at images, and only downscaled copies (long side
  about 1024 px). Sheets are built by code; the verdict comes back as text. The runtime refuses a main-session Read of
  a full-size image.
- **Instruments, not scripts.** One project command per batch (specs, uploads, submission, clip checks, sheets,
  assembly) that prints at most 20 lines and writes details to a file. Do not write ad-hoc segment scripts inside a
  production run (a missing instrument is a correction, see Stage discipline).
- **Wait without polling.** A batch waits for its jobs in one long call; no wake-up polling loops.
- **Reviews in batches.** One packet per stage for all its units; re-review only units that changed; at most one
  re-review round unless an F3 remains (fcc-wf-review).

## Checks and gates
Every paid call: G-AUTH, G-REF-FRAME, G-BUDGET, G-RETRY, G-CONSENT (G-REVIEW if required). Every stage ends with its
validators and an independent review where the stage says so. State updated after every decision, gate result, review
and correction (it is what survives compaction and restarts).

## Failure routes
Use each stage's failure table; correct the earliest defective artifact; escalate on a stop condition
(fcc-correction-loop) with the escalation packet. Never stop the whole scene for one blocked unit — but a stage that
failed twice stops the run (stop condition 6, with its definitions of failure and same goal): after the second
failure there is no further fix or relaunch without the owner's decision. Write why the method fails and give the
owner 2–3 options. Progress reports name what is stuck: "frames run 2 failed, method does
not work" — never "relaunched" `[owner 2026-12-01]`.

## Completion criteria
All units accepted or escalated; a sequence review PASS of the current cut (step 7a); reviewed assembly delivered for
owner acceptance; spend within budget; state and retrospective complete.

## Carry-forward
Autonomy inside the delegation, never outside it. Check state and the instrument's ledger before any paid call after a
restart. Fix the earliest defective artifact. Regeneration does not fix planning defects. Review, validation and
delegation are not owner acceptance. Load stage skills per stage.
