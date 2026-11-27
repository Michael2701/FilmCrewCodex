---
name: fcc-wf-breakdown
description: "Procedure: break a locked screenplay into units: story days, sets, presence, props, wardrobe, continuity seed, risk, schedule, estimate. Use when a screenplay is locked or redrafted. Not for story notes (see fcc-story-development)."
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-foundation: "fcc-authority,fcc-production-records,fcc-production-economics"
  fcc-foundation-version: "0.1.0"
  fcc-requires: "fcc-producing,fcc-script-supervision,fcc-story-development,fcc-generation-planning"
  fcc-requires-mode: "all"
---

# Screenplay breakdown

**Authority.** The locked screenplay is read, never edited. Ambiguities in the text are questions for the owner/writer;
interpretation choices inside the text are recorded as delegated decisions.

## When to use
`/fcc-wf-breakdown` when a screenplay (or a new draft) is locked, before scene preparation.

## Required skills
fcc-producing, fcc-script-supervision, fcc-story-development (scene function), fcc-generation-planning (risk class).

## Inputs
Locked screenplay; canon (characters, sets, props); approved decisions; any previous breakdown.
Depends on: a locked screenplay (else the breakdown is provisional) and canon characters/sets.

## Outputs
`<plans>/breakdown.md` (template in fcc-producing): per scene — story day/time, location/set, characters present
(presence), props, wardrobe states, special requirements, dialogue lines count, dramatic function, risk class, estimated
shots; continuity items list (seed of the ledger); unit skeletons in production state (`planned`); first schedule
(dependency order) and budget estimate from measured cost per accepted shot (or flagged as unknown).

## Decision authority
Agent: unit ids, risk classes, order of preparation, estimates. Owner: anything that changes the text; budget approval
(the estimate is a proposal, a delegation draft can be prepared).

## Steps
1. Verify the screenplay is locked (hash recorded in decisions); otherwise mark the breakdown provisional.
2. Scene by scene: extract story day, time, set, characters present (incl. off-screen), props handled, wardrobe states,
   effects, every dialogue line id.
3. Continuity items: anything handled, seen in two scenes, or named → ledger seed.
4. Risk class per scene: many characters, contact, complex blocking, crowds, period detail, children, animals, text on
   screen, physical events.
5. Unit skeletons and dependencies (sets before scenes, identity specs before references).
6. Schedule and budget estimate: units × measured cost per accepted shot (vertical slice if none), with uncertainty.
7. List canon gaps (missing heights, set dimensions, look per story day) as tasks for the owning skills.

## Checks and gates
Every scripted line appears in exactly one scene record; every speaking character exists in canon; no unit lacks a set.

## Failure routes
Missing canon → task for the owning skill or owner question. Text ambiguity → owner/writer question, provisional
choice recorded.

## Completion criteria
Breakdown covers every scene and line; ledger seed exists; units in state; estimate and canon gaps reported.

## Carry-forward
Presence includes off-screen characters. Estimates count rejected attempts. Never edit the screenplay.
