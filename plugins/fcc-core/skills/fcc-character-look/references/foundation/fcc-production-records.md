---
id: fcc-production-records
title: Production records and state
version: 0.1.0
units: [where-things-live, production-state, unit-status, lock-records, shot-record, volatility, lesson-record]
---
# Production records and state

**Contents:** Where things live · Production state · Unit status · Locks · Shot record · Volatility tiers · Lesson
record

## Where things live (roles resolved by `.fcc/project.json`)
| Information | Store | Who writes | Authority |
|---|---|---|---|
| Canon | `canon/` | Owner (agent proposes via change request) | Rank 2, protected |
| Locked screenplay | role `screenplay` | Owner/writer | Rank 3, protected |
| Approved decisions, decision log | `decisions/` | Owner | Rank 1/4, protected |
| Signed owner records | `.fcc/owner/{approvals,delegations,revocations,consent}` | Owner via `fcc owner sign` | Authorization |
| Drafts for the owner | `.fcc/drafts/` | Anyone | None until signed |
| Production state | `state/production.yaml` | Agent | Working state |
| Input locks | `state/locks/<unit>.json` | Agent (`fcc lock`) | Binds paid work to exact inputs |
| Gate decisions | `state/gates.jsonl` | Gate | Record |
| Spend reservations | `.fcc/ledger/*.jsonl` (hash-chained) | Gate | Record; tool ledger is authoritative spend |
| Review records | `reviews/<packet>.md/.json` | Capture hook only | Record |
| Change requests | `changes/CR-NNN.md` | Agent | Proposal |
| Plans and specs | project role `plans` (e.g. `prep/<scene>/`) | Agent | Working artifacts |
| Assets, attempts, spend | The instrument (asset registry, job ledger, analytics) | Tool | Reference it; do not copy it |

Never duplicate tool-owned state into production state; store the id/path and read the tool.

## Production state (`fcc.state@1`)
```yaml
schema: fcc.state@1
project_id: <id>
assignment: {id: A-001, delegation: DLG-…, goal: "SC-12 to accepted cut", started: 2026-11-25}
phase: scene-prep      # breakdown | scene-prep | previs | references | generation | assembly | sound | finishing | delivery
units:
  SC-12/S03: {status: locked, plan: prep/SC-12/plan.md#S03, version: 3, lock: state/locks/SC-12__S03.json,
              attempts: 1, accepted: null, depends_on: [SC-12/S02]}
decisions_applied:      # delegated professional decisions, each citing its authority
  - {id: DD-014, unit: SC-12/S03, decision: "40 mm at 1.20 m (seated eye level)", authority: DLG-…, why: "…"}
open_corrections: [ {id, unit, defect, origin, artifact, correction, tried: [], attempt, status} ]
open_questions:   [ {id, question, needs: owner, since, blocking: [units]} ]
pending_approvals: [ {unit, kind, artifacts: [paths], requested: date} ]
completed: [ … ]
next: [ "…" ]
```
Update it after every decision, gate result, review and correction. `fcc state validate` checks structure; the
SessionStart hook prints a digest after startup, resume, clear and compaction.

## Unit status
`planned → in-review → reviewed (PASS) → locked → [approved] → generating → generated → accepted | rejected`;
`needs-correction`, `needs-recheck` (upstream changed), `blocked`, `escalated`, `assembled`, `done`.
Recovery rule: a unit marked `generated`/`accepted` is never regenerated on resume; check the instrument's ledger before
any paid call (the gate counts attempts, the tool knows results).

## Locks
`fcc lock <unit> <files…> [--identities a,b]` writes `{schema: fcc.lock@1, unit, artifacts:[{path, sha256}],
identities, locked_at}`. A lock says "these exact inputs are final for this unit". Editing a locked file invalidates the
lock (the gate compares hashes); re-locking is a new input state and dependent work goes to `needs-recheck`.
`identities: []` declares that no real person's likeness or voice is used.

## Shot record (per unit, in the plan)
Directing (beat, purpose, what the audience must understand), staging (marks, paths, timing), performance (intention,
stimulus, reaction, gaze targets, mechanics), camera (camera_spec), continuity in/out state, coverage role (master,
single, reaction, insert…), sound notes, generation spec reference, status. Templates live in the owning skills.

## Volatility tiers (what may be written where)
| Tier | Content | Lives in |
|---|---|---|
| T0 | Perception and physics (optics, geometry) | foundation |
| T1 | Craft conventions with reasons | foundation, skills |
| T2 | Professional methods and procedures | skills |
| T3 | Industry standards with versions (loudness, timed text) | skill references, dated |
| T4 | Provider/model capability cards (dated, scoped) | project or instrument (`fcc-model-qualification` writes them) |
| T5 | Prompts, project values, calibrations | project |
Never promote a T4 observation into a T1 rule.

## Lesson record (retrospectives)
`{id, observation, hypothesis, configuration (inputs, tool, version, date), attempts, outcome, applies_to (scope),
counter-evidence, status: candidate|confirmed|rejected}`. Negative results are kept. A lesson becomes a FilmCrewCodex
rule only after review shows it is not project- or model-specific.
