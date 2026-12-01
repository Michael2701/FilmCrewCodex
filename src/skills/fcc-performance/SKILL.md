---
name: fcc-performance
description: "Specifies and evaluates acting as observable behaviour: intention, stimulus, reaction, named gaze targets, face/body/hand mechanics, timing. Use when writing or judging a performance. Not for voice identity or lip-sync (see fcc-dialogue-voice)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,ck-human-behaviour,ck-story-drama,ck-continuity-state,ck-continuity-spatial,ck-editing-construction"
  fcc-foundation-version: "0.1.0"
---
# Performance

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority).

## Scope
Acting as observable behaviour, for recorded and generated performers: intention and subtext, stimulus → reaction,
attention and gaze targets in world terms, face/body/hand mechanics instead of emotion adjectives, speech rhythm and
pauses (delivery, not voice), listening, interaction with people and objects, physical action (fights, falls,
stunts, dance, movement character) phrased for camera, a behaviour profile per character, performance continuity
across shots, the performance reference library, and evaluation of a performance. Not: scene
interpretation (fcc-directing), marks (fcc-previs-spatial), camera (fcc-cinematography), the ledger
(fcc-script-supervision), voice identity and lip-sync (fcc-dialogue-voice), identity references
(fcc-casting-identity), story or dialogue (fcc-story-development).

## Required inputs
- Locked scene and dialogue; scene package §1–§2 (beats, intentions, staging, what the audience must read).
- Canon: characters (identity, age, culture, behaviour profile if any), performance register rule.
- Ledger (presence, props, hands) and blocking (marks, poses); shot list with sizes; recorded takes or timing evidence.
- Missing → write what you can, mark `UNKNOWN`, add an open question to the owner of that input. Never invent a
  character trait canon does not support; propose it in the behaviour profile as `proposed`.

## Output contract
- `assets/templates/performance-spec.yaml` → schema `performance_spec` (owned here). Per beat per character:
  intention (`to + verb`), stimulus (source, `at_s`), reaction (description, `onset_s`), gaze (world target, from/to),
  mechanics face/body/hands, speech delivery and pauses, listening, interactions (object, hand, action, times),
  continuity in/out. Times in seconds from beat start. Optional per-beat `action`: timed phases, contact type and
  sell note, weight and momentum, safety note, split for generation, continuity_out (injury, props, wardrobe).
- `assets/templates/behaviour-profile.yaml`: one per character (tempo, stillness, gaze habits, hands, listening, what
  they never do), stable across scenes.
- Validate: `python3 -I .fcc/runtime/fcc.py validate performance_spec <file>`, then `scripts/check_performance_spec.py`.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Intention | Play the action on the other, not the emotion; emotion is the by-product `[VP; S-P3-perf-01; CK-06]` | CK-31.D1 (validator) | State → rewrite as `to <verb>`; unclear beat → fcc-directing |
| Stimulus → reaction | Every reaction names its trigger and starts after it, inside the shot `[P1:15 RM-P3]` | CK-26.M1 plan side; CK-26.E1 | Re-time, or ask directing/editing for duration |
| Gaze | Each look names a world target and time; never screen terms `[P1:15 RM-E3]` | CK-18.D3; lens angle CK-18.D2 by previs | Name the target; near-lens → camera moves (cinematography) |
| Mechanics | Face, body, hands from → to; small and specific; scale follows shot size `[P1:15 RM-P1, RM-P2]` | CK-31.D1; CK-32.J1 | Adjective → observable change; wide shot → body action |
| Speech and listening | Rhythm, pauses, overlaps, what the listener does; voice identity is not yours | CK-24.M2 by dialogue-voice; CK-26.E1 | Timing from the recorded take, not assumed |
| Interaction | Hand, object, contact, surface, times; one hand one object at a time `[P1:15 RM-O1]` | Validator; previs reach | Re-sequence; prop placement → directing |
| Physical action | Phrase as preparation → action → reaction → consequence with times, contact type, weight; ask what a stunt coordinator would refuse `[VP; S-PR1-08; S-P3-perf-03]` | Validator (phases, contact→reaction); CK-33.D1; review in motion | Add the missing phase; split with generation planning; hard physics → VFX |
| Business | Every person in a shot is doing something with an object or the set that serves the objective; the line interrupts or lands on the task; posture and gaze alone read as a mannequin (owner 2026-11-30) | DD-15 | Give the task; put it in the guide pose |
| Character specificity | Behaviour profile: tempo, stillness, habits; varies with the arc, not with the shot `[AI; 06 §1.2]` | CK-31.J1 | Generic behaviour → apply the profile |
| Continuity | Out-state of a shot = in-state of the next unless a break is decided `[PK; CK-24]` | Validator CK-24; CK-24.E1 | Match the state or record the break |
| Evaluation | A generated action is not a convincing performance; judge against the spec and in sequence; metrics only flag `[P1:EXP EXP-09-03]` | CK-31.J1, CK-24.E1 | Classify the failure class first, then route |

## Gotchas
- Emotion adjectives produced stock smiles regardless of the scene; mechanics and named targets fixed it
  `[P1:15 RM-P1; §4.1]`.
- "Glares" does not reach a face in a wide shot; stage the beat as a body action or ask for a readable face size
  `[P1:15 RM-P2; CK-32]`.
- A reaction without a named trigger lands before the line or after the cut `[P1:15 RM-P3]`.
- Identity portraits used as performance references make people stand frontal "as for a passport"; keep identity,
  acting style and motion references separate `[P1:15 RM-P4; P1:EXP EXP-10-02]`.
- Tone is part of the spec; improvised comic business in a drama was rejected `[P1:15 RM-P5; P1:EXP EXP-09-01]`.
- Never score acting with emotion classifiers or prototype faces; a classifier may only flag for human review
  (CK-32 prohibition; CK-32.M2).
- Keep acting failure apart from identity drift, geometry and lip-sync failure; each routes elsewhere
  `[P1:EXP EXP-09-03]`.
- Several complex simultaneous movements in one short shot get dropped or reordered; sequence them or split the shot,
  and test before relying on them `[P1:EXP EXP-09-02]`.
- A hit with no reaction phase comes back floaty or reads as a miss; physics left to the generator fails most in
  dynamic events `[VP; S-AN-19; S-P3-perf-03]`. Carry injuries and broken props in `continuity_out` `[P1:15 RM-O2]`.
- Generated listeners default to nodding or smiling and lack listening behaviour; specify what the listener does
  (CK-31 AI signatures).
- Do not "add micro-expressions for realism"; they are rare and not diagnostic `[VP; S-CK-15, S-CK-16]`.

## Procedure
1. Read scene package §1–§2, canon, register rule, ledger, shot sizes and timing evidence; load or draft behaviour
   profiles (`references/behaviour-profiles.md`).
2. Per beat per character write intention, stimulus, reaction, gaze, mechanics, speech/listening, interactions,
   continuity in/out (`references/performance-spec-method.md`); physical action gets an `action` block
   (`references/action-design.md`), intimate content goes to fcc-provenance-consent first.
3. Check scale against shot size and timing against beat duration (line + reaction space).
4. Run the schema and `scripts/check_performance_spec.py` (with `--known` from the ledger); fix every F1.
5. For generated work: pick reference takes from the library by beat, not by emotion
   (`references/performance-references.md`); hand intention + mechanics + targets to generation planning.
6. Evaluate results against the spec, then in sequence (`references/evaluating-performance.md`); classify failures
   (acting / identity / geometry / sync / technical) before routing.
7. Correct the earliest defective artifact: spec wording → spec; wrong target geometry → previs or camera; wrong beat
   → directing. One variable per attempt; never regenerate from an unchanged spec.
8. Record decisions in `decisions_applied`; hand off to review (performance dimension) and the scene package §3.

## Reference map
- Read `references/performance-spec-method.md` when writing or repairing a performance spec.
- Read `references/action-design.md` when a beat contains fights, falls, stunts, dance or other physical action.
- Read `references/behaviour-profiles.md` when defining a character's behaviour or checking continuity across shots.
- Read `references/performance-references.md` when building or using reusable acting references.
- Read `references/evaluating-performance.md` when judging a recorded or generated performance.
- Read `references/failure-modes.md` when diagnosing a performance defect by its signature.
- Read `references/examples.md` for worked specs (a drama and a comedy).
- Read `references/sources.md` to check the evidence behind a claim.

## Collaboration
- fcc-directing gives intention and what the audience must read per beat; performance returns §3 of the scene package.
- fcc-previs-spatial confirms gaze geometry, reach and poses; fcc-cinematography fixes near-lens eyelines by moving the
  camera; fcc-script-supervision owns prop/hand state and the eyeline map.
- fcc-dialogue-voice owns voice identity, line timing measurement and lip-sync; performance owns delivery intent.
- fcc-casting-identity owns identity references; performance owns acting-style and motion references.
- fcc-editing judges reactions and arc in the cut (CK-24.E1, CK-26.E1).
- fcc-generation-planning splits action into pieces; fcc-provenance-consent owns intimacy, likeness and consent.
