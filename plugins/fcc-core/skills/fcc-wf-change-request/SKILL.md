---
name: fcc-wf-change-request
description: "Procedure: one change to an approved or locked artifact: earliest artifact, invalidation list, redo cost, decision record, no silent rebuilds. Use when something approved must change. Not for draft corrections (see fcc-producing)."
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-foundation: "fcc-authority,fcc-production-records,fcc-production-economics"
  fcc-foundation-version: "0.1.0"
  fcc-requires: "fcc-producing,fcc-script-supervision"
  fcc-requires-mode: "all"
---

# Change request

**Authority.** Changes to owner instructions and signed records, canon, the screenplay and protected creative decisions
(ranks 1–4a, fcc-authority) are made only by the owner. Production decisions of the directing role (rank 4b) — also an
earlier director's — the director may keep or revise on the record (`decisions_applied`, ADR-0029), and changes to
agent-locked inputs inside delegation are agent decisions; both still follow this procedure.

## When to use
`/fcc-wf-change-request` whenever something approved, locked or already generated must change (owner note, discovered
canon error, upstream correction).

## Required skills
fcc-producing, fcc-script-supervision; plus the discipline that owns the changed artifact.

## Inputs
The change (what, who asked, evidence), the dependency structure (production state `depends_on`, locks, scene packages,
EDL), spend so far.
Depends on: the dependency links in production state, locks and shot records (unknown links → conservative re-check).

## Outputs
`changes/CR-NNN.md` (template in fcc-producing): what, why, evidence, artifacts changed, invalidated downstream units,
paid work invalidated and its cost, options, decision needed, decision owner; state: affected units `needs-recheck`.

## Decision authority
Owner: CRs touching ranks 1–4a (owner instructions and signed records, canon, screenplay, protected decisions), or
whose redo cost exceeds the remaining delegated budget. Agent (the directing role): CRs on production decisions (4b)
and on its own locked inputs inside delegation (record the decision and reason).

## Steps
1. Identify the earliest artifact that must change; never patch downstream copies instead.
2. Walk dependencies: every unit, frame, clip, cut, mix that used it → invalidation list.
3. Cost: credits and time already spent on invalidated work; estimated redo cost.
4. Options (including "do not change"), recommendation.
5. Owner CR → write the CR and the owner question; continue unaffected work. Agent CR → decide, record, proceed.
6. On approval: apply the minimal diff, set invalidated units to `needs-recheck`, re-run their validations and reviews;
   re-lock; regenerate only what the change actually invalidates.

## Checks and gates
Locks and approvals become invalid automatically when hashes change (gate). Review of the changed items plus
dependents.

## Failure routes
Dependency unknown → mark the potentially affected units `needs-recheck` (conservative). Cost exceeds budget →
owner decision.

## Completion criteria
CR recorded with decision; invalidated units re-checked; no downstream artifact silently rebuilt; state consistent.

## Carry-forward
State what each change invalidates before spending on it. Upstream changes after spend were the largest waste of the reference production.
Never edit approved records; propose.
