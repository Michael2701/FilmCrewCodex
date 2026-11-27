---
name: fcc-dialogue-voice
description: Voice identity and dialogue — voice spec and continuity, timing from takes, lip-sync review, intelligibility, dialogue edit and replacement. Use when lines are cast, voiced, timed, synced or replaced. Not for acting intent (see fcc-performance).
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,ck-continuity-state,ck-sound-music,ck-human-behaviour,ck-editing-construction"
  fcc-foundation-version: "0.1.0"
---

# Dialogue and voice

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority). Dialogue text, approved voices and consent scopes are reserved: a line is spoken exactly
as locked, and a voice is never changed, cloned or extended to a new language or use without the owner.

## Scope
Voice identity spec per speaking character (timbre, age, accent, pace, register; invariants vs variation) and its
continuity; read direction with fcc-performance; speech timing taken from the approved take; lip-sync review;
intelligibility; dialogue editing, room-tone fills and replacement matching text and timing; voice consent scope via
fcc-provenance-consent. Not: acting intent and listening (fcc-performance), who the character is (fcc-casting-identity),
effects and the overall mix (fcc-sound), cut timing (fcc-editing), compliance metering (fcc-technical-qc).

## Required inputs
- Locked screenplay (exact line text, O.S./V.O. marks); voice casting brief and identity spec (fcc-casting-identity).
- Consent records for every real voice or performance used (fcc-provenance-consent).
- Performance spec (delivery, pauses, overlaps); shot list with sizes; current EDL and picks.
- Project lip-sync method decision with its proof scope, if any (see `references/timing-and-lipsync.md`).
- Missing → prepare what you can, mark `UNKNOWN`; no consent → no take of that voice (G-CONSENT).

## Output contract
- `assets/templates/voice_identity.yaml` → schema `voice_identity` (owned here): identity, invariants,
  allowed variation, pronunciation, route, dry reference, consent scope, calibrated continuity checks.
- `assets/templates/dialogue-line.yaml` (dialogue line spec, input to `generation.audio.voice`): line id, character,
  text exactly as locked, take ref, onset/offset, delivery notes, sync check results, replacement record → schema
  `dialogue_line` (owned here).
- Validate: `python3 -I .fcc/runtime/fcc.py validate voice_identity <file>` and `… validate dialogue_line <file>`.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Identity vs performance | Voice identity (timbre, age, accent) and read (intent, rhythm) are separate; both directed `[AP; 06 §1.3]` | Spec fields; CK-24.J1 | Identity drift → spec/reference; flat read → direction |
| Invariants | What never changes (timbre, accent, language) vs the range a scene may use (whisper, hoarse on day 3) | Speaker similarity with margin to the next-closest voice, calibrated `[P1:15 RQ-14, RQ-27]` | Uncalibrated → `UNCALIBRATED`, listening test decides |
| Text | Spoken words = locked text; a changed word is a screenplay change (reserved) `[P1:EXP EXP-11-06]` | Transcript diff per line | Re-take; never "accept close enough" |
| Timing | The approved take is the master; the edit and picture follow it, never the reverse `[P1:15 RQ-10, RM-ED4]` | Onset/offset measured per line | Move picture, not speech |
| Lip-sync method | Project-validated: drive picture with the approved take, or lay the take on generated lips and align per line. Rejected in project evidence: separate lip-repair passes and mouth composites `[P1:EXP X-01, X-02, EXP-11-08]` | CK-24.M2; human at close sizes | Re-cover or re-generate with the take as input; method change = owner decision |
| Sync review | Metrics catch gross offsets only; humans judge close sizes `[VP; S-AN-02; HY; S-AN-04]` | Lag per line vs +45/−125 ms detectability (sound early/late) `[VP; S-P3-dv-01]` | Low confidence → leave in place, flag `[P1:15 RM-S2, RQ-15]` |
| Intelligibility | Every word understood on the target playback, judged in the mix | Transcript vs text; listening | Dialogue edit/mix first, new take last |
| Replacement | Match text, timing, perspective, room and energy of the original `[AP; 06 §1.6]` | Line-level checks + in-cut listening | Room tone, EQ, re-read |
| Consent | Scope covers the language and the use (dialogue, dub, trailer, picture alteration) `[HY; S-AN-65]` | G-CONSENT | Stop that voice; escalate via fcc-provenance-consent |

## Gotchas
- **A generator's own voice is not the character's.** The project discarded provider voices and laid recorded takes
  on generated lips `[P1:15 RM-S1]`; a generated clip's speech is never accepted as dialogue without the voice spec.
- **Provider lip timing is its own.** Lines started 0–2.54 s late, a word was dropped, a line shortened after a big
  body move `[P1:15 RM-S1]`. Measure each line by transcript and envelope; never assume.
- **One offset per clip is wrong.** In a two-line clip one line played well before the lips; align per line
  `[P1:15 RM-S2]`, and a fix to one line must not move its neighbours `[P1:15 RM-ED5]`.
- **The best sync score lost.** The highest sync confidence belonged to the variant rejected for a soft mouth and
  teeth `[P1:EXP X-02]`. A score never selects; it only rejects gross offsets.
- **Repair passes cost the face.** Full-frame lip repair lowered eye detail (42.5 → 29.6, relative measure); the
  mouth composite chosen next was retired within two days and is banned in the project `[P1:EXP EXP-11-03, X-01]`.
  Do not propose either unless the current project policy allows it and the owner approves; the default fixes are
  re-time, re-cover, or regenerate with the take as input.
- **Proof scope.** Audio-driven generation passed once with one speaker on one shot `[P1:EXP EXP-11-09, OS-09]`; it is
  proven for that case only (n, speakers, size, length) `[P1:15 RQ-28]`. Test multi-speaker shots before relying on it.
- **Room in the reference.** A cloned voice copies the reference's room and mic colour into every line
  `[VP; S-AN-08]`; record references close and dry.
- **Stretching speech to fit picture** changes the performance; the reference project forbade it (project policy);
  adjust picture in/out or plan the shot longer `[P1:15 §8, RQ-10]`.
- **Shot too short for the line** forces a late in-point (59 % of clip time used) `[P1:15 RM-ED4]`; give durations ≥
  line + reaction + handles (CK-25.D2).
- **Same read everywhere.** Monotony across lines is a sequence defect; judge reads in context (CK-24.E1).

## Procedure
1. From the voice brief, write `voice_identity` per character: identity, invariants, variation, pronunciation,
   route, dry reference, consent scope; calibrate speaker similarity on approved and next-closest voices
   (`references/voice-identity.md`). Owner approves the voice (reserved).
2. Per line, write `dialogue-line.yaml`: text copied from the locked script, delivery notes from fcc-performance.
3. Produce or select takes (recorded performer, or `generation.audio.voice` under G-CONSENT, G-BUDGET); one take
   first, then the batch. Check text, identity, intelligibility; reject failures.
4. Hand the approved take's onset, offset and pauses to fcc-performance, fcc-editing and generation planning: shot
   durations come from the take (`references/timing-and-lipsync.md`).
5. After picture: measure lag per line (transcript, envelope; gross offset metric); align per line by moving picture;
   human check at close sizes for onset, pauses, mouth closure, identity, seams and flicker in motion
   `[P1:EXP EXP-11-07]`.
6. Dialogue edit: fills with room tone, alt-take mining, replacement list with reason codes
   (`references/dialogue-editing.md`); deliver dialogue stems to fcc-sound.
7. Correction loop: wrong word → take; identity drift → reference/spec; late line → alignment or shot duration;
   unreadable mouth → re-cover or regenerate with the take; masking → mix. Correct the earliest artifact; revalidate.
8. Self-check: every line's text matches, consent verified, lag measured, close sizes human-checked, no rejected
   method used. Record `decisions_applied`; hand off stems and line records; request review.

## Reference map
- Read `references/voice-identity.md` when writing a voice spec, choosing a route, or checking voice continuity.
- Read `references/timing-and-lipsync.md` when timing shots from takes, aligning lines, or reviewing lip-sync.
- Read `references/dialogue-editing.md` when cleaning, filling, replacing lines or judging intelligibility.
- Read `references/failure-modes.md` when diagnosing a dialogue or voice defect.
- Read `references/examples.md` for worked cases (generated two-hander, 1957 courtroom, animated series dub).
- Read `references/sources.md` for the evidence behind a claim.

## Collaboration
- fcc-casting-identity writes the voice brief; this skill turns it into the production spec and keeps it.
- fcc-performance owns delivery intent and listening; this skill owns identity, measured timing and sync.
- fcc-editing places lines and moves picture; fcc-sound owns the mix that carries the dialogue stem.
- fcc-provenance-consent checks every voice use against its scope; fcc-generation-planning receives line timing.
