---
name: fcc-wf-finish-deliver
description: "Procedure: finishing and delivery of an accepted cut: conform, grade, repair, captions, QC, deliverables, provenance; never publishes. Use when picture and sound are locked. Not for single QC checks (see fcc-technical-qc)."
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-foundation: "fcc-authority,fcc-findings"
  fcc-foundation-version: "0.1.0"
  fcc-requires: "fcc-color,fcc-vfx-supervision,fcc-mastering-delivery,fcc-technical-qc,fcc-provenance-consent,fcc-dialogue-voice"
  fcc-requires-mode: "all"
---

# Finishing and delivery preparation

**Authority.** Publication and release are owner decisions; this workflow prepares deliverables and evidence, it never
publishes. Approved picture and sound are not altered beyond the approved finishing scope.

## When to use
`/fcc-wf-finish-deliver` after picture lock and sound acceptance.

## Required skills
fcc-color, fcc-vfx-supervision, fcc-mastering-delivery, fcc-technical-qc, fcc-provenance-consent, fcc-dialogue-voice
(captions text).

## Inputs
Locked cut (EDL with asset hashes), approved look, mix and stems, deliverables specification (platform or festival),
consent and provenance records. Capabilities: `asset.inspect`, `color.measure`, `color.grade`, `post.composite`,
`post.paint`, `edit.render`, `qc.technical`, `package.build`, `package.validate`.
Depends on: picture lock (sequence accepted by the owner), sound accepted, consent records for every likeness/voice.

## Outputs
Graded master, repaired shots list, caption/SDH files, audio description script if required, QC report per deliverable,
deliverables checklist, provenance/AI-use disclosure package, archive manifest.

## Decision authority
Agent: technical normalisation, shot matching inside the approved look, repairs inside the approved scope, deliverable
formatting. Owner: look changes, publication, disclosure wording, distribution choices.

## Steps
1. Conform: verify every timeline asset is the accepted version (hash).
2. Colour: technical normalisation of generated media into the managed pipeline, then look and shot matching.
3. VFX/repair: method per defect (cleanup, composite, regeneration only when policy allows).
4. Captions/SDH and accessibility per spec; text against the locked dialogue.
5. Technical QC per deliverable (`qc.technical`): loudness/true peak, video specs, captions timing, photosensitivity.
6. Provenance package: generation records, consent records, human-authorship trail, AI-use disclosure per territory
   (legal content is volatile: re-verify dates; route legal questions to a human).
7. Deliverables checklist and archive manifest; owner acceptance request.

## Checks and gates
Asset immutability (hash match), QC pass per spec line, consent coverage for every likeness/voice in the final.

## Failure routes
QC fail → owning stage (mix, grade, captions) then re-measure. Missing consent → stop that deliverable, escalate.
Conform mismatch → EDL/asset registry.

## Completion criteria
All deliverables pass QC; provenance package complete; owner acceptance requested; nothing published.

## Carry-forward
Separate technical normalisation from creative look. Metrics reject, humans accept. Never publish.
