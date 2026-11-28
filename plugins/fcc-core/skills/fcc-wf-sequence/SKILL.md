---
name: fcc-wf-sequence
description: "Procedure: assemble accepted shots and review the sequence (geography, continuity across cuts, reactions, rhythm) with minimal re-cuts. Use when shots must be cut into a scene. Not for coverage planning (see fcc-editing)."
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-foundation: "fcc-authority,fcc-correction-loop,fcc-findings"
  fcc-foundation-version: "0.1.0"
  fcc-requires: "fcc-editing,fcc-directing,fcc-script-supervision,fcc-sound"
  fcc-requires-mode: "all"
---

# Sequence assembly and review

**Authority.** Approved screenplay and decisions bind the cut; picture lock and final acceptance are owner decisions.
The agent assembles and refines inside delegation.

## When to use
`/fcc-wf-sequence <scene>` when the scene's shots are accepted (or to cut an animatic in previs).

## Required skills
fcc-editing, fcc-directing, fcc-script-supervision, fcc-sound (temp), fcc-review (reviewer).

## Inputs
Accepted clips with handles, coverage plan, scene package, takes/dialogue timing, ledger, previous cut (if any).
Depends on: accepted clips with handles (fcc-wf-shot-generation) and the coverage plan.

## Outputs
Edit decision list and timeline (`edit.assemble`), review render (`edit.render`), "what changed" report vs the previous
cut, sequence review record, notes routed to owning skills.

## Decision authority
Agent: selection, order inside the scripted sequence, trims, J/L cuts, temp sound. Owner: picture lock, any structural
change to the scripted order or dialogue.

## Steps
1. Assemble from the coverage plan; choose performances; place cuts on motivated moments (action, look, line).
2. Check cut-level continuity (`continuity.check_cuts` on actual shots if bound): axis, screen direction, eyelines,
   match on action, prop/wardrobe states at cuts.
3. Watch at speed: geography at position-dependent beats, reactions for key lines, rhythm, emotional progression.
4. Independent sequence review (kind sequence; dimensions editing, continuity, performance, sound) of the windows the
   cut uses, across every cut (TC-8). Required before finish and acceptance; a retake or re-trim re-reviews the changed
   cuts and their neighbours.
5. Correct with the smallest change: trim/re-order first; then a pickup or insert; regeneration only for a missing
   necessary shot (through shot generation).
6. Produce the "what changed" report for every new version; update state.

## Checks and gates
Deterministic: the EDL validates against its schema (`python3 -I .fcc/runtime/fcc.py validate edl <file>`: every event
carries an asset id and a sha256; UNKNOWN blocks lock). The runtime does not compare those hashes with the files: do
it with the binding's `asset.inspect` where bound, else hash each referenced file (`sha256sum`) against the accepted
asset's recorded hash and record the result. Cut-level geometry checks; handles exist. Judgement: sequence review on
the windows the cut uses (E-class items and TC-8 need the cut).

## Failure routes
Missing reaction or coverage → coverage plan → shot generation (new unit). Geography lost → insert/wide or re-order.
Continuity at a cut → choose another take or trim; else ledger → shot. Rhythm → trims, J/L cuts.

## Completion criteria
Sequence review PASS (no open F1–F3), notes resolved or escalated, owner acceptance requested with the review render
and change report.

## Carry-forward
Individually successful shots do not make a successful scene; judge the sequence. Minimal diffs between versions, each
reported. Never speed up dialogue takes to fit.
