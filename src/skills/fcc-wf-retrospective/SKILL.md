---
name: fcc-wf-retrospective
description: "Procedure: retrospective: economics from ledgers, waste and defect-origin classes, lessons with scope, proposed updates. Use when a scene or assignment ends or after an escalation. Not for live budget control (see fcc-producing)."
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-foundation: "fcc-authority,fcc-production-economics,fcc-production-records,fcc-correction-loop"
  fcc-foundation-version: "0.1.0"
  fcc-requires: "fcc-producing,fcc-generation-planning"
  fcc-requires-mode: "all"
---

# Production retrospective

**Authority.** Lessons are proposals. Promoting a lesson into canon is an owner decision; into FilmCrewCodex, a library
change after review.

## When to use
`/fcc-wf-retrospective` at the end of a scene, segment or assignment, or after an escalation.

## Required skills
fcc-producing, fcc-generation-planning. If model behaviour was involved, read the project's capability cards and
recommend that the owner run `/fcc-model-qualification` (user-invoked; the agent cannot start it).

## Inputs
Production state (corrections, decisions, escalations), gate log, FCC ledgers, the instrument's spend/attempt ledger,
review records, change requests.
Depends on: completed or escalated units, ledgers and review records of the scope.

## Outputs
`<plans>/retrospective-<scope>.md` (template in fcc-producing): metrics (cost per accepted shot, attempts per accepted
shot, waste share by class, preventable share), defect origins histogram, lessons (lesson-record format), proposed
updates (canon CRs, capability cards, library issues).

## Decision authority
Agent: analysis and proposals. Owner: canon changes and next budget.

## Steps
1. Pull numbers from ledgers (never from memory); reconcile FCC reservations with instrument spend.
2. Classify every rejected/unused paid attempt by waste class and defect origin.
3. Find the earliest preventable point for each class; what check would have caught it.
4. Write lessons with configuration, evidence, scope (project / model-version / general) and counter-evidence; keep
   negative results.
5. Propose updates: model-specific → capability card; project-specific → canon CR; general craft → library issue.

## Checks and gates
Every number cites its source ledger; every lesson has evidence and scope.

## Failure routes
Ledgers disagree → report both, flag for owner review. Unknown origin → mark unknown, do not guess.

## Completion criteria
Retrospective written with metrics, classified waste, lessons and proposals; state `completed` updated.

## Carry-forward
Never generalise a model limitation into a cinematic rule. Count rejects in all costs. Keep negative results.
