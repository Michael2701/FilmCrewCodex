---
name: fcc-model-qualification
description: Camera test for generative models - runs a fixed, owner-budgeted qualification set for this project and writes a dated, scoped capability card. Use when a model is new, changed or failing anew. Not for shot planning (see fcc-generation-planning).
metadata:
  version: "0.1.0"
  fcc-layer: "L3"
  fcc-invocation: "explicit"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-capabilities,fcc-production-records,fcc-production-economics,ck-continuity-state,ck-continuity-spatial,ck-frame-scale,ck-human-behaviour,ck-camera-movement"
  fcc-foundation-version: "0.1.0"
disable-model-invocation: true
---

# Model qualification

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Qualification spends money, so it runs only under an owner authorization for its own budget unit and every
paid run passes the gate like any generation. It measures and records; it never approves, never spends outside the
gate, and never turns a model limitation into a cinematic rule (fcc-authority, R-A2).

## Scope
The "camera test" for a generative model or provider in *this* project: choose the capabilities the coming shots
depend on, run a fixed test set on project fixtures, score each test (D/M/J), and write a dated, scoped capability
card (tier T4). Re-qualify on model change, card expiry or a new failure class. Not: designing or repairing shots
(fcc-generation-planning), judging craft (fcc-review), running QC screens (fcc-technical-qc), producing deliverables
(fcc-mastering-delivery), grading or mixing (fcc-color, fcc-sound).

## Required inputs
- **Model identity** as the project supplies it: provider and model as opaque strings, version as reported, the bound
  capability (`generation.video.submit`, …) and its cost estimate from `.fcc/bindings.json`.
- **Need**: the coming shot list or shot classes (people per frame, partial figures, off-screen gaze, moves, dialogue).
  Without it, test only the core identity set and say the card is generic.
- **Fixtures**: approved identity and wardrobe kits, locked start/end frames from previs, canon heights, set references
  — by path and hash. Missing fixture → that test is `not-run`, never improvised from a generic prompt.
- **Authorization**: a signed delegation covering the qualification unit, budget cap and attempt count. None → write
  the plan as a draft for the owner and stop before any paid run.
- Existing capability cards, QC calibration records, and the production evidence behind a new-failure trigger.

## Output contract
- `assets/templates/qualification_plan.yaml`: tests, fixtures, controls, n, cost per run, cap, stop rules; drafted for
  owner authorization (the plan is a request, not an authorization).
- `assets/templates/capability_card.yaml`, schema `runtime/schemas/capability_card.schema.json`: provider/model/version,
  `as_of`, `expires`, tests `[{id, class, setup, n, result, evidence, cost, confidence}]`, verdicts per capability,
  limitations with scope, evidence, expiry and re-qualify trigger. Validate with `python3 -I .fcc/runtime/fcc.py validate
  capability_card <file>`. Stored as a project T4 record (not canon); superseded cards are kept as history.
- Lesson records (fcc-production-records) for anything that might generalise — as candidates, never as rules.

## Core decisions
| Decision | Default and why | Evaluate / if it fails |
|---|---|---|
| Whether to qualify | New model or provider; reported version changed; card expired (default ≤ 90 days `[HY; 06 §6]`); a shot class not on the card; a new failure class confirmed with a correct, complete spec `[P1:15 RQ-11]` | Trigger recorded on the card |
| What to test | Only capabilities the coming shots depend on, hardest first; a camera test, not a benchmark study `[AI; 06 §5 #9]` | Each test maps to a shot class in the plan |
| Fixtures | Project-native, hashed, reused unchanged on re-qualification so results compare; generic prompts do not predict this film | Fixture hashes on the card |
| Controls | One known-good (already qualified operation or approved clip) and one known-bad per scored metric; screens without controls score `J` only `[P1:15 RQ-14]` | Controls listed per test |
| n and budget | Screening n = 2 per test (n = 1 is `observed_once`); cap = sum of estimates + small reserve; no retries inside a test — a failure is data `[P1:EXP OS-21]` | Cap in plan; gate ledger matches |
| Scoring | D by measurement, M via calibrated `qc.frames` tripwires, J by a blind reviewer or the owner; per test `pass / partial / fail / not-run / invalid` | Scorer recorded per test |
| Verdict per capability | `qualified` only for the case tested; else `qualified-with-limits` (scope stated), `not-qualified`, `untested`. Proof scope = n, shot size, people, duration, operation `[P1:15 RQ-28]` | No verdict without test ids |
| Wording of a limitation | Dated observation about this model and scope ("as of 2026-11, …, 0 of 2 at 3 people in frame"), with expiry and re-qualify trigger; never "keep shots static" `[AR; 06 §6 rule 2]` `[P1:15 RM-PR5]` | Reviewer check: no imperative craft rule |
| Spec defect vs model limit | A failure counts against the model only when the spec was correct and complete; otherwise the test is `invalid` and the spec is fixed first (fcc-correction-loop) | `invalid` tests carry the spec finding |

## Gotchas
- **A provider limit became a framing rule.** "Secondary people fully visible or out" turned into a full-body framing
  requirement until the director scoped it to unintended partial secondary figures `[P1:15 RM-PR5]`; "tail frame needs
  1080p" was applied to every model `[P1:EXP X-20]`. Every limitation carries its model, version and scope.
- **Proof scope over-claimed.** An audio-driven lip method passed once, with one speaker, and was briefly treated as
  solved `[P1:EXP OS-09]`. Name n, speakers, shot size and length on every verdict.
- **One attempt is not a rate.** The project's own calibration labelled results "one attempt each, so not yet a success
  rate" `[P1:EXP OS-21]`; keep confidence states `observed_once / repeated / measured` and allow retraction.
- **Untested conditioning tricks.** A stick-figure pose guide changed placement error from 5 % to 4.5 % and raised extra
  people from 24 % to 40 % `[P1:15 RM-G2]`. Adopt a technique only after a measured A/B with controls.
- **Negative instructions are not a test fix.** "No flame" was ignored 4 of 4 `[P1:EXP EXP-08-04]`; test positive
  specifications.
- **Spec defects mistaken for model limits.** Retest with a corrected spec before writing a limitation; with explicit
  order and timing the action still landed mid-line twice, while a split shot worked — that is a limitation of one
  operation, not of "action" `[P1:EXP EXP-08-01]`.
- **Metrics are not scores of quality.** The highest sync confidence lost to the owner's eye `[P1:EXP X-02]`; an
  uncalibrated identity check warned on nearly every take `[P1:15 RM-G6]`.
- **The model changes behind the same name.** Hosted services may update silently `[HY; 06 §1.22]`; record the version
  as reported plus the date, and re-run a two-test sentinel when outputs shift.
- **Qualification spend disappears into production.** One early run spent 264 of 879 credits on calibration
  `[P1:EXP EXP-13-11]`; book it under its own unit and report it in the economics metrics.
- **Retrying a failed test until it passes** turns a test into a selection. Record every attempt; the card counts all.
- **Prices and rates are volatile.** Record observed cost per unit with its date on the card, never in a skill.

## Procedure
1. **Trigger.** Record why now (new model, version change, expiry, new shot class, new failure class with evidence).
2. **Need.** Extract shot classes from the plan; pick tests from `references/test-set.md` that those classes depend on;
   order by risk to the schedule.
3. **Plan.** Fill `qualification_plan.yaml`: fixtures (hashes), controls, n, operation, cost per run from the binding,
   cap, stop rules, scorer per test. Write it to `.fcc/drafts/` as the owner's authorization request.
4. **Wait for authorization.** No signed delegation for the unit → stop; nothing paid runs.
5. **Run free checks first** (fixtures load, previs frames, QC calibration current). Then submit each paid run through
   the bound capability; the gate checks authorization, lock, budget and attempt count. After an infrastructure
   failure, check the job ledger before resubmitting (no duplicate payment) `[P1:EXP EXP-14-08]`.
6. **Score** each run: D measurements, M via `qc.frames` (FLAGs confirmed by a human), J by a blind reviewer given
   frames and one line of intent `[P1:EXP OS-08]`. Mark `invalid` when the spec, fixture or tool was at fault.
7. **Decide verdicts** per capability with scope; write limitations as dated observations with expiry and trigger.
8. **Write the card** (`capability_card.yaml`), validate it, mark the previous card `superseded` (newest card for the
   same provider/model/version scope wins, R-A1). Record spend from `analytics.spend`, not from estimates.
9. **Self-check**: every verdict cites tests; no limitation is phrased as a craft rule; all attempts counted; card
   validates; `expires` and triggers set.
10. **Hand off** the card path to fcc-generation-planning and the spend to fcc-producing; propose lesson candidates.

## Reference map
- Read `references/test-set.md` when choosing tests, fixtures, scoring classes and pass criteria.
- Read `references/running-a-qualification.md` when sizing n and budget, using controls, scoring, stopping or
  accounting.
- Read `references/capability-card.md` when writing verdicts and limitations, setting expiry, superseding or retracting.
- Read `references/failure-modes.md` when a qualification result is disputed or production contradicts a card.
- Read `references/examples.md` for worked qualifications (period feature, animated short, small-apartment drama).
- Read `references/sources.md` for claim-to-source mapping and labels.

## Collaboration
- **fcc-generation-planning** consumes the card at shot design (re-cover rather than retry where a capability is
  not qualified) and reports new failure classes back as triggers.
- **fcc-technical-qc** supplies calibrated screens and the people/identity/scale/gaze measurements.
- **fcc-review** provides blind J scoring; it does not see the plan's hypotheses.
- **fcc-producing** (economics) books qualification spend and decides re-slicing when the method changes.
- The **owner** authorizes the budget and accepts any creative compromise a limitation forces.
