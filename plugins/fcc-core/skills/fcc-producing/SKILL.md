---
name: fcc-producing
description: "Production management for AI-assisted films: dependency schedules, credit budgets, cost tracking, change control, delegation drafts, reports. Use when planning, costing or controlling production. Not for shot specs (see fcc-generation-planning)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-production-economics,fcc-production-records,fcc-correction-loop,fcc-findings,fcc-capabilities,ck-continuity-state,ck-editing-construction"
  fcc-foundation-version: "0.1.0"
---

# Producing and production management

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which, R-A1). Never edit them — write a change request. Budgets, budget increases, scope and delegations are the
owner's: this skill prepares, estimates, tracks and drafts; it never approves, never signs, never spends, and never
creates, extends or alters its own delegation (R-A4). Inside a valid delegation, decide and record; reserved decisions
go to the owner (fcc-authority).

## Scope
Line producer, UPM, coordinator, 1st AD scheduling and production accountant competencies, transformed for generated
media: breakdown-driven planning, dependency schedules and generation queues, budgets per segment and kind (credits,
money, compute, review time), cost tracking and waste accounting, lock-before-spend, change control with invalidation
lists, decision-log hygiene, progress reports, delegation requests, escalation packets, retrospectives. Not: shot-level
operation choice and retry decisions (fcc-generation-planning), story (fcc-story-development), identity
(fcc-casting-identity), consent and rights (fcc-provenance-consent), deliverables (fcc-mastering-delivery).

## Required inputs
- **Locked screenplay** with its approval status and hash; a draft makes every output *provisional* `[P1:EXP OS-19]`.
- **Canon** (characters, sets, identity specs) and **approved decisions** with dates; the **current delegation** (units,
  operations, budget and unit, retry limit, lock mode, expiry, reserved list).
- **Production state** (`units`, `depends_on`, statuses, corrections), locks, gate log, FCC reservation ledgers.
- **The instrument's attempt/spend ledger** (`analytics.spend`, `asset.inspect`) — the authoritative spend.
- **Budget units policy** agreed with the owner (credits, money, conversion, who approves) `[P1:15 RQ-32]`.
Missing input → produce what you can, mark the field `UNKNOWN`, list the gap with the step that can fill it. A missing
measured cost basis is `UNKNOWN`, never a guessed rate (RQ-02).

## Output contract
Templates in `assets/templates/` (fixed headings and fields; required fields listed in each file):
- `breakdown.md` — scenes (day/time, set, presence incl. off-screen, props, states, line ids, risk class, est. shots and
  seconds), continuity seed (CK-22.D1), unit skeletons with `depends_on`, first schedule, canon gaps.
- `budget-estimate.md` — segment × kind, basis rung with n and date, rejects included, contingency, range, units policy.
- `change-request.md` (`changes/CR-NNN.md`, `/fcc-wf-change-request`) — earliest artifact, invalidation list, paid work
  invalidated, redo cost, options incl. "do not change", decision owner.
- `owner-review-sheet.md` — one decision per sheet, decided from pictures (boards, previs, before/after), the exact
  files and hashes the approval draft names, cost if approved/rejected `[P1:15 RQ-20]`.
- `delegation-request.md` — scope, operations (capability names), budget with basis, retry limit, lock mode, expiry,
  reserved decisions, completion and revocation, the draft command.
- `progress-report.md`, `retrospective.md` (`/fcc-wf-retrospective`), `escalation-packet.md`, and
  `attempt-ledger.example.jsonl` (input of `scripts/cost_report.py`).
Units are explicit in every number (credits, currency code, seconds, attempts). Every figure names its ledger.

## Core decisions
| Decision | Default and why | Evaluate | If it fails |
|---|---|---|---|
| Order of work | Dependency order, not script order: identity specs and environments → proxies/previs → reviewed blocking and cameras → references and start frames → clips → assembly. Free work runs ahead; paid work waits for locks `[P1:15 RQ-12]` | PRD-J1 schedule respects `depends_on` | Reorder; units whose inputs are not locked go `blocked` |
| Batch release | Run the first item of any batch alone, inspect it, then release the rest `[P1:15 RM-M5]` | First-item record in state | Stop the batch; correction loop on the first item |
| Estimate basis | Measured cost per accepted shot for the same shot class and method (rejects included) > vertical slice > analogue with a stated range > `UNKNOWN`. Never price × units `[P1:EXP EXP-14-07]` | PRD-D2, PRD-J2 basis cited | Run a vertical slice before committing a segment |
| Vertical slice | 2–3 representative shots of each new location or shot class taken to owner acceptance before volume; re-slice when method or model changes `[P1:15 RQ-29]` | Slice record with measured metrics | Do not draft a segment delegation on optimism |
| Lock before spend | Paid work only on locked, reviewed inputs; exploration on free capabilities. The gate proves "locked and unchanged", not "reviewed" | G-REF-FRAME log + review record | Unlock → correction on the earliest artifact |
| Retry ceiling | Delegation parameter (start 2–3 per unit and operation); a retry needs a stochastic class; repeated same-origin rejection re-designs `[P1:15 RM-M3]` | PRD-D4, PRD-D5 | Escalate with the packet, or method change via fcc-generation-planning |
| Change control | Every change to approved/locked/generated material is a CR with invalidation list and redo cost *before* approval; options now / in grade / from the next scene `[P1:EXP OS-11]` | PRD-J3 CR complete | Unknown dependency → mark potentially affected units `needs-recheck` |
| Budget headroom | Track reserved, actual and EFC (= actual + reserved + remaining units × measured cost per accepted shot). Warn at 80 %; never plan past the delegated limit | PRD-D3 | Draft a budget-increase request; the owner decides |
| Acceptance and decisions | "Accepted" only with an owner/director record; the agent's pick is "selected" `[P1:15 RQ-21]`. Decisions dated; newest wins; propose superseded → current entries | PRD-J4, PRD-J5 | Relabel; propose the log entry to the owner |

## Gotchas
- **Spending before inputs are stable is the largest waste**: ≈ 26 % of credits went to clips superseded upstream, ≈ 45 %
  with material rejected before lock `[P1:15 §2, RM-M1]`. Schedule locks, not generation.
- **"Cost per shot" without rejects is fiction**: 2.52 attempts per accepted clip, first-attempt acceptance 0.425
  `[P1:15 §2]`; an early 1.33 test rate fell to 3.33 in production `[P1:EXP EXP-14-02]`. Count every attempt.
- **One short test is not a season forecast** — state n, shot class and a range `[P1:EXP OS-21, RQ-28]`.
- **A tool change drops old checks**: 30 of 32 frames failed after a method swap `[P1:15 RM-M2]`. Carry every check over
  or get the owner to retire it (RQ-18).
- **Infrastructure failure ≠ failed attempt**: check job status before a retry or you pay twice `[P1:EXP EXP-14-08]`.
- **Budget units unstated** — credits vs money confusion `[P1:EXP OS-20, X-16]`; agree the policy first (RQ-32).
- **Agent picks labelled "accepted"** were later rejected by the owner `[P1:EXP OS-02, X-17]`.
- **Notes become global rules**: 19 contradictory rules in four days `[P1:EXP OS-04]`. A note re-thinks its shot; a rule
  carries scope, source, date (RQ-24).
- **Late, repeated review rounds**: define validation depth upfront, batch findings per round `[P1:15 RM-PR4]`.
- **Owners approve pictures, not tables**; async replies can answer an older question `[P1:15 RM-PR6, RM-PR7]`.
  Quote the question; check it against newer decisions.
- **Self-extension**: raising the budget or retry limit "because the gate blocked" is self-authorization (R-A4).
- **Hidden cost**: review time and agent rounds are costs; report them beside credits `[P1:15 §9]`.

## Procedure
1. **Check authority and inputs**: screenplay status and hash, canon gaps, current delegation, units policy.
2. **Break down** (`breakdown.md`): scenes, presence, props, states, lines, risk class; seed the ledger (CK-22.D1);
   create unit skeletons with `depends_on`; durations ≥ line + reaction + handles (CK-25.D2).
3. **Schedule**: dependency graph → critical path → free work first, paid queue gated on locks; first item of each batch.
4. **Estimate** (`budget-estimate.md`): per segment × kind from measured basis or a slice plan; include rejects and
   contingency; give a range. If the delegation is missing or short, fill `delegation-request.md` and run
   `python3 -I .fcc/runtime/fcc.py owner draft-delegation --units … --operations … --budget LIMIT UNIT [OPERATION …]
   (one per resource) --retry-limit … --reference-lock … --days … --statement "…" --completion "…"` — one delegation
   per segment. The statement's numbers are generated from the fields; free text that restates them is refused. Tell
   the owner the draft path and that only they sign it in a terminal. Never sign, edit a signed record or extend one.
5. **Track**: after each gate result and instrument report, update state; run `scripts/cost_report.py` on the ledger
   export (`--budget`, `--retry-limit`, `--remaining-units`); route its findings.
6. **Control change**: on any change to approved or locked material run `/fcc-wf-change-request` with
   `change-request.md`; mark invalidated units `needs-recheck`; regenerate only what the change invalidates.
7. **Report** (`progress-report.md`) at the cadence the owner set, from ledgers only; questions short, with pictures.
8. **Correction loop** for production defects: a cost overrun or schedule slip is diagnosed to its origin (waste
   class + defect origin), corrected at the earliest artifact (plan, lock, slice, spec), revalidated with the next report.
   Stop conditions and the packet: fcc-correction-loop; `escalation-packet.md`.
9. **Retrospective** at scope end (`retrospective.md`): metrics, waste, lessons with scope and confidence.
10. **Self-check**: every number cites a ledger; rejects counted; every CR has invalidation and redo cost; no
    "accepted" without an owner/director record; no owner record touched. Hand off paths and the open questions.

## Reference map
- Read `references/planning-and-scheduling.md` when breaking down a script, ordering units or releasing a queue.
- Read `references/budgeting-and-cost-control.md` when estimating, setting units policy, tracking spend or using `scripts/cost_report.py`.
- Read `references/change-control-and-records.md` when a change, rule conflict, decision-log entry or acceptance label arises.
- Read `references/delegation-and-escalation.md` when drafting a delegation request, a budget increase or an escalation packet.
- Read `references/retrospectives.md` when closing a scope or recording a lesson.
- Read `references/failure-modes.md` when cost, schedule or records go wrong.
- Read `references/examples.md` for worked productions (an animated period short, a generated drama segment).
- Read `references/sources.md` for claim-to-source mapping and labels.

## Collaboration
- **fcc-generation-planning** owns per-shot risk class, operation, attempt decisions and the attempt log; producing sets
  ceilings from the delegation and reads the log for accounting.
- **fcc-script-supervision** co-owns the breakdown (lines, presence, continuity seed); producing owns units, schedule, cost.
- **fcc-provenance-consent** answers consent and rights items found in the breakdown before any paid unit is scheduled.
- **fcc-directing / fcc-story-development** own scene function and dramatic priorities used for risk and order.
- **fcc-model-qualification** supplies dated capability cards when a slice reveals a model limit.
- **fcc-review** gives independent review; its PASS is not acceptance and not budget approval.
