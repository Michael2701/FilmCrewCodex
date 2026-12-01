---
id: fcc-correction-loop
title: Autonomous correction loop
version: 0.1.0
units: [loop, defect-origins, earliest-artifact, attempts, stop-conditions, escalation-packet]
---
# Autonomous correction loop

**Contents:** The loop · Defect-origin taxonomy · Correct the earliest defective artifact · Attempt tracking · Stop
conditions · Escalation packet · Evidence

A failed check is work, not a question for the owner. Inside an authorized scope the agent diagnoses, corrects and
revalidates by itself, and escalates only when a stop condition holds.

## The loop
```
Plan → Execute → Inspect → Detect defect → Diagnose origin → Select correction → Correct the earliest defective
artifact → Revalidate (the same check + everything the artifact feeds) → Continue | Escalate
```
Record every turn of the loop as an `open_corrections` entry in production state:
`{id, unit, defect (finding line), origin, artifact, correction, tried[{change, result}], attempt, status}`.

## Defect-origin taxonomy
Ask in this order; stop at the first origin that explains the evidence.

| Origin | Typical evidence | Correct here |
|---|---|---|
| screenplay-interpretation | Beat plays a different action/meaning than the scene text | scene interpretation (directing) — if the text itself is the problem, escalate (reserved) |
| directorial-intent | Plan coherent but does not serve the dramatic question | directing brief |
| canon-ambiguity | Two readings of canon both plausible (e.g. standing vs seated eye height) | ask owner only if it changes the result; else choose, record, flag |
| environment-geometry | Wrong dimensions, missing/duplicated openings, scale off | environment (production design / previs) |
| character-proportions | Proxy height/eye height ≠ canon; child scaled as adult | character proxy (casting-identity / previs) |
| character-placement / blocking | Collision, unreachable prop, wrong side of table, door sweep through body | blocking spec (directing + previs) |
| camera-placement / framing | Crop, occlusion, wrong eye level, unmotivated angle | camera spec — change the parameter on the axis of the defect (vertical crop → tilt or height, not pan) |
| lighting | Unmotivated source, time-of-day mismatch | lighting plan (cinematography) |
| continuity | Prop/wardrobe/position state differs from ledger | continuity ledger, then the frame |
| performance | Default expression, wrong gaze target, generic gesture | performance spec (mechanics + named gaze target) |
| reference-preparation | Identity/wardrobe drift traced to the reference set | reference pack (consistency-references) |
| generation-specification | Spec omits or contradicts a required fact; adjectives instead of observable mechanics | generation spec |
| model-limitation | Requirement repeatedly unmet with a correct, complete spec | method change (re-cover, split, composite, different operation) or escalate |
| editing | Shots fine individually, sequence fails (rhythm, geography, missing reaction) | edit / coverage plan |
| sound | Perspective, sync, masking, continuity of ambience | sound plan |
| technical-execution | Tool error, wrong file, wrong resolution/units | re-run tool with the fix |
| grade | Exposure/colour mismatch within grade range | grade (fcc-color), not regeneration |
| vfx-method | Repair/composite method wrong for the defect or forbidden by project policy | repair sheet (fcc-vfx-supervision) |
| timed-text | Captions/subtitles wrong in text, timing or format | timed-text file (fcc-mastering-delivery) |
| delivery-packaging | Deliverable package, naming, manifest or archive wrong | deliverables checklist / archive manifest |

## Correct the earliest defective artifact
- If the generation spec was wrong because the camera spec was wrong, fix the camera spec, re-derive the generation
  spec, then regenerate. Regenerating from the same spec repeats the defect (the reference production: behaviour failures were the most
  common rejection class and recurred until the plan changed `[P1:15 §2]`).
- Change **one declared variable per attempt** when the cause is uncertain, and write the hypothesis before the attempt.
  Keep observation ("gaze lands camera-left of target") apart from hypothesis ("target not named in world terms").
- Every correction to an approved or locked artifact is a change request; its invalidation list sets dependent units to
  `needs-recheck`. Never "fix" a downstream file to match a wrong upstream one.

## Failure classes of a generated result (shared by review, editing, generation planning)
`stochastic-artefact`, `minor-motion-glitch` — regeneration can fix (retry with the same spec or one variable) ·
`behaviour-miss`, `identity-drift`, `timing-drift` — usually a spec/reference defect first; retry only after the spec
names the fix · `grade-recoverable` — route to post (colour/VFX/edit), do not regenerate · `spec-defect`,
`planning-defect`, `reference-defect` — fix upstream, re-lock, then regenerate · `model-limitation` — redesign the
coverage inside the craft defaults (insert, split, fewer people per shot, off screen, sound), never retry the same
composition · `technical-failure` — re-run the tool · `superseded-upstream`, `editorial` — not a defect of the shot.
The enum is machine-checked in `runtime/schemas/generation_spec.schema.json` (`$defs.failure_class`).

## Attempt tracking
- Never repeat a change already in `tried` (`fcc state validate` flags duplicates).
- Paid attempts are counted by the gate (G-RETRY, per unit and operation, against the delegation's `retry_limit`).
  The delegation's `retry_limit` counts **all** paid attempts (first included); a generation spec's
  `retry_policy.limit` counts retries **after** the first and must be ≤ `retry_limit − 1`.
- A retry of paid generation needs a failure class that regeneration can plausibly fix (stochastic artefact, minor
  motion glitch). Planning defects route upstream, not to another attempt.

## Stop conditions → escalate
1. The authorized budget would be exceeded (G-BUDGET).
2. The retry limit is reached (G-RETRY).
3. The bound capability cannot satisfy the requirement (missing capability, model limitation confirmed twice with a
   correct spec).
4. The fix needs a reserved decision (fcc-authority).
5. No credible improvement path remains (the last two different corrections did not move the measured defect).
6. **Two failures of the same goal.** Stop. No third run, no new fix in between. This condition takes precedence over 3
   and 5 `[owner 2026-12-01]`.
   - *Failure:* a run or attempt rejected by review or BLOCKED, or an engineering fix after which the next run still
     fails. A `technical-failure` re-run (the tool crashed) does not count.
   - *Same goal:* the same unit, stage run or blocker, however the prompt, spec, check or tool setting changed. Only a
     change of coverage (people per shot, inserts, off screen) or of method makes a new goal, and the owner approves it.
   - *Deliver to the owner* (escalation packet below): why the *method* fails, not the last detail; the evidence
     (attempt and run ids); 2–3 redesign options with cost and risk; a recommendation. Options include fewer people
     per shot, inserts for hand work, an off-screen action, a pilot of 2–3 units, another tool.

   Repeating the same approach and hoping for a different result is what this condition exists to stop.

## Escalation packet (what the owner receives)
```
ESCALATION <id> — <unit>
Problem: <finding line(s)>
Evidence: <paths, measurements, frames>
Diagnosis: origin=<…>, why
Tried: <change → result> (each attempt; credits spent)
Options: A) … (cost, risk) B) … (cost, risk)  — recommendation: …
Decision needed: <exactly what, which authority>
```
Record it in `open_questions`; continue with unaffected units meanwhile.

## Evidence
- Spend before inputs were stable was the largest waste of the reference production (≈ 26 % of credits superseded upstream, ≈ 45 % including
  material rejected before inputs were locked) `[P1:15 §2]`. Of 184 recorded owner/director decisions, 82 were
  behaviour rejections `[P1:15 §2]`. 56 of 78 catalogued defects were catchable before generation `[P1:15 §4.3]`
  (single project; may be inflated by documentation density).
- "Tilt, not pan" for a vertical crop: correct the parameter on the axis of the defect `[P1:15 §10; owner package 04]`.
