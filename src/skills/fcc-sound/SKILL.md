---
name: fcc-sound
description: "Sound design and mix planned with picture: cue sheet before the edit, ambience, Foley, perspective, masking, mix balance, stems. Use when a scene needs sound planned, built or mixed. Not for loudness compliance (see fcc-technical-qc)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,ck-sound-music,ck-continuity-spatial,ck-frame-scale"
  fcc-foundation-version: "0.1.0"
---

# Sound design and mix

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority). Sound design, levels, perspective and ambience are delegated; final mix acceptance,
paid generation beyond budget and licensed material are not.

## Scope
The soundtrack except voices and score: cue sheet from script and actions before the edit, ambience per space and
time, Foley for contact, hard effects, off-screen life, sound perspective, audio continuity across cuts, mix balance,
dialogue masking, loudness targets per deliverable, final mix, stems and M&E. Not: voice identity, dialogue edit and
lip-sync (fcc-dialogue-voice), music spotting and rights (fcc-music), compliance measurement (fcc-technical-qc), cut
structure (fcc-editing), consent and licences (fcc-provenance-consent).

## Required inputs
- Locked screenplay; scene package §8 (sound intent: off-screen presences, sound-producing actions, silences).
- Blocking (interactions, doors, moves), performance spec (interactions, `sound:` stimuli, off-screen targets), shot
  list; later the current EDL with picks per unit.
- Canon: sets (materials, room size), period, weather, time of day; style rules (e.g. "dialogue always close").
- Deliverable spec (loudness, true peak, layout, stems) from fcc-mastering-delivery.
- Missing → build what you can, mark `UNKNOWN`, list the gap; never invent a place, period or weather canon lacks.

## Output contract
- `assets/templates/cue_sheet.yaml` → schema `cue_sheet` (owned here): `picture{version,picks}`,
  `ambience[{id, space, time, units}]`, `cues[{id, unit, at_s, dur_s, source, on_screen, perspective, covers, pick}]`,
  `silent[{unit, at_s, reason}]`. Seconds from unit start; positions by world id, never screen side.
- `assets/templates/mix-plan.md`: balance intent, references, stem layout, loudness targets, render-integrity step.
- Validate: `python3 -I .fcc/runtime/fcc.py validate cue_sheet <file>`, then `scripts/check_cue_coverage.py`.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Plan with picture | Every scripted action and off-screen source gets a cue or a declared silence before the edit; late sound costs rounds `[P1:15 RM-S3, RQ-16]` | CK-38.D2 (`check_cue_coverage.py`) | Add cue or silent reason; origin = sound plan |
| Bind to picture | Cues record the pick they were timed on; a new pick invalidates them `[P1:15 RM-S4]` | CS-D3 with `--edl` | Re-time; sheet `needs-recheck` |
| Ambience | One continuous bed per space and time, across its cuts; room tone under everything; density follows the drama `[VP; S-CK-31]` | CK-38.D1, CK-38.E1 | Replace per-clip beds with one bed; drop-outs only on story moments |
| Foley | Contact sounds (feet, cloth, props) for every on-screen contact; weight and character over literal physics `[VP; S-PR2-27]` `[AP]` | Coverage + CK-38.J1 | Add pass; generic steps → per-character spec |
| Perspective | Level and reverb follow shot scale and space; pan follows the world position. Intelligibility outranks literal perspective `[VP; S-CK-28]` | CK-37.D1, CK-37.M1, CK-37.J1 | Fix position/reverb; declared "dialogue close" rule is information |
| Masking and balance | Dialogue first; judge beds against a measured reference, not by ear rounds `[P1:15 RM-S3]`; ≤ ~5 layers of different kinds trackable `[VP; S-CK-31; HY as law]` | CK-39.D2, mix review | Carve or drop the masking layer at the line |
| Loudness | Mix to the deliverable's dated target and method; QC measures `[VP; S-GAP-06]` | TQC lines via fcc-technical-qc | Fix the mix, re-measure every line it affects |
| Render integrity | Compare delivered audio with the mix after every render `[P1:15 RQ-30]` | CK-38.D3 | Re-render (technical execution), never re-mix |

Silence is a decision with a reason, never an omission. Record delegated choices in `decisions_applied`.

## Gotchas
- **Sound after picture acceptance.** "Not enough sounds: laughter, sounds of people's actions" arrived after
  picture lock and cost extra generation and review rounds `[P1:15 RM-S3]`. Derive cues from blocking and performance.
- **Ear rounds without a reference.** A radio bed went −34 → −40 → −45 dBFS over three owner rounds `[P1:15 RM-S3]`.
  State the level relative to measured dialogue; masking is measured (CK-39.D2), then judged.
- **Stale cues.** Cues timed on one clip were silently wrong after a new pick `[P1:15 RM-S4]`. Record `pick`.
- **Per-clip ambience.** Generated clips carry their own short beds; concatenated, the ambience jumps at every cut
  (CK-38 [AI]). Strip or duck clip beds and run one bed per space.
- **Generic world.** Generated ambience is the same birdsong everywhere or contradicts place, period or weather
  (CK-38 [AI]); check against canon (CK-38.M1) and listen (CK-38.J1).
- **Dry close sound on a wide.** Synthetic sound is studio-dry regardless of shot (CK-37 [AI]). Match space and scale
  unless intelligibility or a declared rule wins.
- **Off-screen from the wrong side.** Pan by the source's world position against the camera, so it follows screen
  direction across reverses (CK-37.D1, CK-16).
- **Off-screen people vanish.** Present but unseen people must be heard or declared silent `[P1:15 RQ-25]`.
- **Reaction without its sound.** A performance stimulus `sound:<cue>` needs the cue at that time, or the reaction
  plays to nothing (CS-D6; `[P1:15 RM-P3]`).
- **Rendering lies.** A render dropped 32 ms while the mix was intact `[P1:EXP OS-13]`.
- **Paid generation for a mix problem.** Masking and level defects are mix corrections; do not regenerate assets.

## Procedure
1. Read §8 sound intent, screenplay, canon world, blocking, performance spec, shot list.
2. `scripts/check_cue_coverage.py --list <sources>` → action ids; write ambience beds per space and time, then one
   cue per action and off-screen source, or a silent entry with its reason (`references/cue-sheet-method.md`).
3. Set perspective per cue from shot scale, space and world position (`references/perspective-and-ambience.md`).
4. Run the schema and the coverage check; fix every F1; make F4 time matches explicit.
5. Source sounds: production sound, library, recorded or generated (`generation.audio.sfx`, paid → gate; provenance
   recorded). One sample first, then the batch.
6. Build and mix against references (`references/mix-and-delivery.md`; `audio.mix`): dialogue first, masking
   measured, beds continuous; stems and M&E as the spec requires.
7. Hand loudness and integrity measurement to fcc-technical-qc (`qc.technical`); never type a value.
8. On a new pick: rerun with `--edl`, re-time stale cues, re-mix and re-measure what changed.
9. Correction loop: diagnose origin (missing cue → sheet; jump → bed; masking → mix; dropout → render; wrong
   world → canon read) → correct the earliest artifact → revalidate the same check and what it feeds.
10. Self-check: coverage PASS on the current picks, no unbound cue, every silence reasoned, perspective set, QC
    lines requested. Hand off sheet, mix plan and stems; request review (sound dimension) and owner acceptance.

## Reference map
- Read `references/cue-sheet-method.md` when deriving cues from script, blocking and performance, or re-timing.
- Read `references/perspective-and-ambience.md` when choosing levels, reverb, pan, beds, bridges or drop-outs.
- Read `references/mix-and-delivery.md` when balancing, checking masking, setting loudness targets, stems, M&E.
- Read `references/failure-modes.md` when a sound defect needs a diagnosis.
- Read `references/examples.md` for worked sheets (a thriller stairwell, a 1957 courtroom).
- Read `references/sources.md` for the evidence behind a claim.

## Collaboration
- fcc-directing gives sound intent (§8); fcc-performance names sound stimuli; fcc-previs-spatial gives positions.
- fcc-dialogue-voice owns dialogue stems, takes and sync; fcc-music owns score and source cues (spotting notes);
  this skill owns the bed, effects, Foley and the overall mix balance.
- fcc-editing owns picks and the EDL; sound re-times on every turnover.
- fcc-technical-qc measures; fcc-mastering-delivery owns the spec; fcc-provenance-consent clears library and
  generated sound.
