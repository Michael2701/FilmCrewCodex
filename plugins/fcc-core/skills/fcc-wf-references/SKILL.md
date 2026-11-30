---
name: fcc-wf-references
description: "Procedure: prepare, validate and lock reference frames and packs, or request owner frame approval, before paid generation. Use when reviewed shots need start frames or references. Not for generating clips (see fcc-wf-shot-generation)."
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-foundation: "fcc-authority,fcc-correction-loop,fcc-production-records,fcc-production-economics"
  fcc-foundation-version: "0.1.0"
  fcc-requires: "fcc-consistency-references,fcc-generation-planning,fcc-character-look,fcc-casting-identity,fcc-cinematography,fcc-provenance-consent"
  fcc-requires-mode: "all"
---

# Reference preparation and validation

**Authority.** Identity, wardrobe and set canon bind. Locking inputs is delegated only when the delegation says
`reference_lock: delegated`; otherwise the owner approves the exact frame hashes (signed record).

## When to use
`/fcc-wf-references <scene or units>` after previs/scene prep PASS, before shot generation.

## Required skills
fcc-consistency-references, fcc-generation-planning, fcc-character-look, fcc-casting-identity, fcc-cinematography
(framing), fcc-provenance-consent. Independent review runs through fcc-wf-review (the reviewer agent preloads fcc-review;
the author does not load it).

## Inputs
Reviewed scene package and camera specs; previs frames/plates; identity specs and look sheets; environment
references; delegation (lock mode, budget for stills if paid); consent records for any real likeness.
Depends on: reviewed scene package and camera specs (fcc-wf-scene-prep / fcc-wf-previs), identity specs and look sheets.

## Outputs
Reference pack per unit (`reference_pack` schema), start/end frame candidates with suitability checks, review records,
`state/locks/<unit>.json` (delegated mode) or an approval draft in `.fcc/drafts/` (owner mode), state updates.

## Decision authority
Agent: choose candidates, reject defective frames, prepare packs, lock (delegated mode). Owner: approve frames (owner
mode), any identity or wardrobe canon change, consent questions.

## Steps
1. For each unit list required references by role (identity, wardrobe for the story day, environment/layout plate,
   pose, lighting, composition) from the camera spec and generation needs.
2. Produce candidates with free capabilities first (render.reference on the previs scene); paid stills only through the
   gate.
3. Validate each frame **whole-frame**: framing vs camera spec, identity/whole person, wardrobe/props per ledger, scale vs
   canon heights, light direction and time of day, start-frame suitability (pose leads into the first beat, no motion
   blur, readable eyes and hands), end-frame needs.
4. Run `check_reference_pack.py` (fcc-consistency-references) and the generation spec checker for the shots.
5. Independent review of the frame set (`/fcc-wf-review`, kind reference_frame).
6. Correct and repeat until PASS (correction loop; record attempts and spend).
7. Lock **only after the PASS of step 6 on these exact files** (owner mode: never ask the owner to sign inputs the
   independent review has not passed; a failed review after the signature costs the owner a second signature). Lock: delegated mode → `python3 -I .fcc/runtime/fcc.py lock <unit> <files…> --identities <ids or empty>`; owner
   mode → `python3 -I .fcc/runtime/fcc.py owner draft-approval --unit <unit> --kind reference_frame --artifact <f> …
   --identities <…> --statement "<what is approved>"` (several units reviewed together, e.g. all start frames of a
   segment: one draft for one signature, `--unit-artifact <unit> <f>` repeated instead of `--unit`/`--artifact`), prepare the owner review sheet (fcc-producing template
   `owner-review-sheet.md`: pictures, what changed, the decision asked) and add the unit to `pending_approvals`; the owner signs in a
   terminal. Continue with other units meanwhile.
8. `python3 -I .fcc/runtime/fcc.py check generation.video.submit <unit> --estimate <n>` (dry, no reservation) to confirm
   the gates would pass.

## Images and context (token economy, E36)
Frames and reference sheets reach the main session only as text verdicts; build sheets by code, downscale them (long
side about 1024 px) before anyone looks, and let a subagent do the looking. One review packet per stage for all units.

## Checks and gates
G-REF-FRAME (hash-bound lock/approval), G-CONSENT (identities declared, consent records), G-REVIEW when required.
Any edit to a locked file invalidates the lock automatically.

## Failure routes
Identity drift → reference pack (not the prompt). Wardrobe/story-day error → look sheet + ledger. Scale → identity spec
or proxy. Framing → camera spec. Frame superseded after lock → re-lock, mark dependent units `needs-recheck`, never
generate from a superseded frame.

## Completion criteria
Every unit in scope is locked (or signed-approved) with current hashes, reviewed PASS, identities declared, and the dry
gate check passes; state lists any units waiting for the owner.

## Carry-forward
Review before the owner signs, lock before spend; never generate from frames that may still change (the reference production: ≈ 26 % of credits went to clips from frames
replaced the same day). Review whole frames. Declare identities (`[]` if none). Owner approval is a signed record, never
words in the chat.
