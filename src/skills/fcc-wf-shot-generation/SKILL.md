---
name: fcc-wf-shot-generation
description: "Procedure: gated, budgeted generation of locked shots with per-shot review and the repair loop. Use when locked units are ready to generate or a generated shot must be repaired. Not for planning the spec (see fcc-generation-planning)."
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-foundation: "fcc-authority,fcc-correction-loop,fcc-production-economics,fcc-findings"
  fcc-foundation-version: "0.1.0"
  fcc-requires: "fcc-generation-planning,fcc-consistency-references,fcc-performance,fcc-technical-qc,fcc-script-supervision,fcc-editing,fcc-wf-review"
  fcc-requires-mode: "all"
---

# Shot generation, review and repair

**Authority.** Spend only inside a valid owner authorization (signed delegation or approval); the gate enforces it.
Never raise a budget, extend scope or retry beyond the limit; those are owner decisions.

## When to use
`/fcc-wf-shot-generation <units>` when units are locked (or signed-approved) and the dry gate check passes.

## Required skills
fcc-generation-planning, fcc-consistency-references, fcc-performance, fcc-technical-qc, fcc-wf-review (blind reviewer; the author does not load fcc-review),
fcc-script-supervision, fcc-editing (handles and usability).

## Inputs
Locked units with generation specs; delegation (budget, retry limit); bound paid capability; reference packs;
production state (attempts so far); the instrument's ledger.
Depends on: units locked or signed-approved (fcc-wf-references), a valid delegation and approved configuration.

## Outputs
Generated media registered as drafts; attempt log entries; QC and review records; unit status
`generated/accepted/rejected`; corrections and escalations; spend summary.

## Decision authority
Agent: run authorized attempts, reject defective results, choose the repair route, adjust specs inside canon and
the creative brief. Owner: final acceptance of shots when not delegated, budget increases, scope, reserved decisions.

## Steps
1. **Before each call:** confirm the unit is not already generated/accepted (state + instrument ledger — never repeat
   completed paid work after a resume); `generation_spec` passes its checker; dry `python3 -I .fcc/runtime/fcc.py check` passes.
   **Focus band** (still and start/end frames): the camera spec states it and `camera_check` gives its F8 numbers
   (CK-14.D5). The prompt and the guide plate are written and rendered with it: sharp words only for what lies inside
   the band, the set behind and a nearer OTS shoulder as soft shapes, and no set inventory when the set is soft.
2. **Submit** through the bound entry point only (never a direct provider CLI). The gate reserves the estimate.
3. **Technical QC** (`qc.frames`/`qc.technical`): objective screens (count, scale, gaze class, flicker, artefacts).
4. **Review** against the spec: performance (gaze target, timing, mechanics), continuity (ledger), identity (whole
   person), framing vs camera spec, usability for the cut (handles). Independent reviewer for shots that gate further
   spend or when the delegation requires it.
5. **Decide:** accept (record), or diagnose the defect origin (fcc-correction-loop):
   - planning/spec defect → fix the earliest artifact, re-lock, then regenerate;
   - stochastic (correct spec, random failure) → retry with the same spec or one declared variable;
   - recoverable in post → route to fcc-vfx-supervision / fcc-color / fcc-editing instead of regenerating;
   - model limitation → change method (split the action, re-cover, insert, different operation) or escalate.
6. **Record** each attempt: spec version, inputs hash, result, failure class, credits (from the instrument), and
   its outcome in the runtime: `python3 -I .fcc/runtime/fcc.py attempt <unit> --operation <capability> --verdict
   pick|reject --failure-class F-… --observed "…"`. After two rejects of one class, G-REPEAT refuses the next paid
   attempt until an inputs review (rubric-inputs-consistency) of the changed inputs ADDRESSES that class: test the
   hypothesis free, by review, never with a paid attempt (ADR-0035).
7. Stop and escalate on a stop condition (budget, retry limit, no improvement after two different corrections,
   reserved decision, missing capability) with the escalation packet; continue with other units.

## Batches and waiting (token economy, E36)
Submit a stage's units as one batch through the project's batch command (uploads, quotes and submissions recorded in
one pass; the gate still evaluates every paid call). Wait for the jobs in one long blocking call (the provider's wait
tool with a long timeout, or the project's wait command), never in a wake-up polling loop. Clip checks run as one
command per batch and print a short table; look at a clip only through its downscaled storyboard, by a subagent.

## Checks and gates
G-AUTH, G-REF-FRAME, G-BUDGET, G-RETRY, G-CONSENT, G-REPEAT (and G-REVIEW if required) at every paid call, enforced
by the hook and the instrument's own guard. Inputs of a batch are reviewed in one batch packet (`fcc review packet
--kind inputs --unit-artifact UNIT PATH …`), one verdict per unit. Picked clips are reviewed in sequence as well: each cut, on the windows the edit uses, against
its neighbours (rubric-continuity TC-8: an action is never shown twice across a cut). Work by model: the reviewer and mechanical steps
(dry runs, locks, registrations, sheets) run on a lighter model; the director's decisions and frame judgement keep
the strongest one. Metrics reject; humans or the reviewer accept J-class quality.

## Failure routes
| Observation | Route |
|---|---|
| Gaze wrong / default expression / generic action | performance spec + generation spec (not a plain retry) |
| Identity/wardrobe drift | reference pack |
| Wrong prop state / extra or missing person | ledger + spec; start frame |
| Crop/composition | camera spec / start frame |
| Camera pulled back, set redrawn sharp behind a close subject | focus band in the camera spec + prompt/guide wording (not a retry) |
| Minor glitch, everything else right | retry (counts toward the limit) or post repair |
| Gate denial | read the stage in the reason and go there; never work around a gate |

## Completion criteria
Every unit accepted, routed to post, or escalated; attempts and spend recorded; cost per accepted shot computed from
the instrument's ledger.

## Carry-forward
Regeneration does not fix planning defects. One changed variable per uncertain retry; write the hypothesis first. Never
use a direct provider CLI. Check the ledger before any paid call after a restart. Count rejected attempts in every cost
figure.
