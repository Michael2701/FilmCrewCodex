---
name: fcc-wf-sound-post
description: "Procedure: sound post for a cut scene: dialogue and voice, cue sheet, ambience, Foley, music, mix, compliance. Use when the picture is stable enough to spot and mix. Not for a single sound question (see fcc-sound)."
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-foundation: "fcc-authority,fcc-correction-loop"
  fcc-foundation-version: "0.1.0"
  fcc-requires: "fcc-dialogue-voice,fcc-sound,fcc-music,fcc-technical-qc,fcc-provenance-consent,fcc-editing"
  fcc-requires-mode: "all"
---

# Sound post-production

**Authority.** Approved dialogue text, voice identities (canon) and consent scopes bind. Paid voice/music generation is
gated like any spend.

## When to use
`/fcc-wf-sound-post <scene>` when the picture cut is stable enough to spot (or earlier for dialogue timing).

## Required skills
fcc-dialogue-voice, fcc-sound, fcc-music, fcc-technical-qc, fcc-provenance-consent, fcc-editing.

## Inputs
Current cut and EDL; screenplay dialogue; voice identity specs and consent records; cue sheet; deliverable loudness
spec.
Depends on: a picture cut stable enough to spot (fcc-wf-sequence), locked dialogue, voice identities with consent.
Capabilities: `generation.audio.voice`, `generation.audio.sfx`, `generation.audio.music` (paid, gated), `audio.mix`,
`qc.technical`, `edit.render`.

## Outputs
Dialogue edit and voice takes, cue sheet (every action/off-screen source covered or declared silent), music spotting
notes and cues, mix and stems, QC report, state updates.

## Decision authority
Agent (the directing role): sound design, levels, perspective, ambience, cue placement, take selection — the director
selects and ranks the takes. Owner: approves takes only where the project's authority config reserves them
(`protected_decisions` or the delegation's reserved list); voice identity changes, new dialogue, licensed music
choices, consent questions, final mix acceptance.

## Steps
1. Dialogue: verify text against the locked screenplay; timing from takes; voice identity consistency; sync review
   (metrics flag gross offsets only; humans judge close sizes).
2. Spotting: cue sheet from actions and off-screen events; ambience per space and time; Foley for contact.
3. Music: spotting session notes (function per cue: support, counterpoint, silence), source vs score, rights status.
4. Mix: intelligibility first; perspective by shot scale and space; music under dialogue without masking.
5. QC (`qc.technical`): loudness, true peak, LRA to the deliverable spec; fix and re-measure.
6. Review (dimensions sound, editing) and correction loop.

## Checks and gates
Cue coverage check, loudness/true peak measurement, G-CONSENT for any voice identity, G-BUDGET for paid audio.

## Failure routes
Unintelligible line → dialogue/mix (not new voice generation first). Ambience jumps at cuts → ambience bed continuity.
Wrong voice identity → voice spec/consent, escalate if identity change needed. Loudness fail → mix, re-measure.

## Completion criteria
Cue coverage complete, mix measured within spec, review PASS, consent verified for every voice, owner acceptance
requested.

## Carry-forward
Do not reintroduce production techniques the project rejected (check project canon for banned methods, e.g. lip-sync
tools). Voice is identity: consent scope covers language and use. Measure, never estimate loudness.
