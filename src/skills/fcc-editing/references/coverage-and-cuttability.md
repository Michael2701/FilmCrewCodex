# Coverage plan and cuttability review (before generation)

**Contents:** Why the editor speaks before generation · Inputs · Building the coverage plan per beat · Set-up
purposes · Reaction space and durations · Handles · Alternates for risky set-ups · Cut motivation in the plan ·
Animatic cuttability review · AI-native coverage · What stays judgement

## Why the editor speaks before generation
In live action, coverage problems surface in the assembly, when the editor finds what was not shot `[PK; 07 §2]`. In
generated production every missing angle is a new paid unit, and its consistency with the others is the real cost
(CK-25 [AI]). Animation is the closer analogue: "In live-action, you shoot first and edit later. In animation, you
edit first and shoot later." The animatic is the rough cut that the shots are produced against, and trimming an
extra second early "can save subsequent teams hours" `[VP; S-P3-edit-03]`. Previs editors likewise build "scene
coverage … as it should be shot" and test it by cutting, with sound and temp music, before the shoot
`[VP; S-P3-edit-02]`. The reference production had no editor voice before generation: jump cuts, repetition and plans "with no air" were
found late `[P1:15 §4.2, RM-ED1, RM-ED2, RM-D2]`. `[AI]` FilmCrewCodex therefore makes the coverage plan and the
animatic review an editing deliverable *before* any paid unit.

## Inputs
Locked scene text (line ids as in the continuity ledger), the scene package (beats, what the audience must
understand and feel, §7a coverage family and set-up list from fcc-directing), camera specs and computed sizes
(fcc-cinematography), timing evidence (recorded or temp reads, previs walk times), the ledger's eyeline and screen
direction map (fcc-script-supervision), and the model-qualification cards that say which set-ups are risky
(fcc-generation-planning, fcc-model-qualification). Missing timing → durations `UNKNOWN`, not invented.

## Building the coverage plan per beat
1. **Start from the cut, not the camera.** For each beat write the intended cut pattern in one line ("master to
   establish, her reaction on 'still have', insert of the title, back to the two-shot on the handoff") and only then
   list the set-ups it needs.
2. **List lines** with speaker, duration and its evidence (`recorded_take` > `temp_read` > `walk` > `estimate`).
3. **List set-ups** with purpose, size, subject (world id), the lines they play under (`covers_lines`), the lines
   they react to (`reacts_to`), handles, planned duration, risk and alternate.
4. **Mark reactions needed** — lines whose impact the story needs the audience to register on a listener (CK-26).
   A reaction that is deliberately withheld is a declared departure with a decision id, not a gap.
5. **Record cut motivation** for every intended cut: action, look, line, sound, reaction or time; the cut point in
   words; overlap for action cuts; planned J/L split.
6. **Run `scripts/check_coverage.py`**, fix F1/UNKNOWN, then ask for review.

## Set-up purposes (vocabulary of the plan)
| Purpose | What it gives the cut | Typical need |
|---|---|---|
| master | geography, a safe through-line, the rhythm of the whole | scenes with moves, entrances, position-dependent beats |
| two-shot / over | the relationship; lets a group play as one; slows the rhythm `[VP; S-GAP-30]` | turns, handoffs, intimacy |
| single | performance selection, emphasis, pace control | every line whose delivery matters |
| reaction | the listener; subtext; where the audience learns how to feel (CK-26) `[VP; S-GAP-31]` | lines with impact |
| insert | a detail that must be read (letter, prop, hand) (CK-27) | story information, clue, action detail |
| cutaway | context outside the main action; time compression; bridge (CK-27) | ellipsis, attention cue outward |
| pov | what a character sees, tied by a look (CK-18) | discovery, threat |

These are coverage roles; what the audience must understand from a shot is the shot record's `purpose`
(fcc-directing), never redefined here. Variety is never a purpose: an unusual height or lens needs a stated motivation `[P1:15 RM-C6; P1:EXP EXP-05-05]`.
Repetition needs a reason too: a set-up repeated for another beat names its purpose (return, echo, anchor)
`[RETRO-2 R8]`.

## Reaction space and durations
- Planned duration ≥ the covered lines + reaction space when a reaction must land (CK-25.D2, `[P1:15 RQ-10]`). One
  plan of 3.8 s held a 3.87 s take; four more had "no air" `[P1:15 RM-D2]`.
- Durations come from evidence: recorded or temp takes, previs walk times, action beats. An estimate is flagged and
  re-derived before generation.
- Reaction space is a scene/project value, not a norm. Start around one second and adjust per beat; comedy timing,
  grief and suspense all differ `[PK]`.
- Never make a line fit by speeding up the take; lengthen the plan or change the cut pattern. Speed changes alter
  pitch and the performance's rhythm `[PK]`; the reference production made it binding policy never to time-stretch speech
  `[P1:15 §8]` (a project parameter there; here a strong default).

## Handles
- Handles are media beyond the used interval at head and tail. The editor needs them to choose cut points, make
  transitions and split edits, and to slip a take whose timing drifted.
- Generated clips need them more than shot footage: line onsets landed up to 1.9 s late and the edit started clips
  0.5–1.9 s in; only 59 % of accepted clip time was used `[P1:15 RM-ED4]`. Plan generation length = planned duration
  + head + tail handles (CV-D3).
- Animation practice pads dialogue shots by a few frames at head and tail and produces a little more footage than the
  run time `[VP; S-P3-edit-03]`; live action typically has generous overlap because takes run on `[PK]`. The minimum is
  a project value (`defaults.min_handle_s`).
- In the timeline model, the asset's available range exceeds the clip's used (source) range; transitions consume
  media beyond the cut point `[VP; S-P3-edit-01]`.

## Alternates for risky set-ups
- When a set-up is known to be hard for the method (two-person interaction in one frame, off-screen gaze with two faces,
  readable text), plan a cuttable alternate from the start: singles, split action, an insert `[P1:15 RM-ED3]`.
- An off-screen gaze with two faces in frame failed 8 of 8; the director re-covered as singles, each accepted at the
  first attempt `[P1:15 RM-E4; P1:EXP EXP-06-08]`. Re-cover rather than retry `[P1:15 RQ-11]`.
- The risk class comes from dated capability cards (T4), never from a craft rule; the alternate rule is the plan's own
  policy (`alternates_required_for`), so its violation is F1 against the plan.

## Cut motivation in the plan
Cut on an attention event: a movement, a look, a line, a sound onset (CK-01). Action cuts need the action to overlap in
both set-ups (CK-21.D1) and the exit/entry side and time recorded for handoffs (CK-21.D2, `[P1:15 RM-E6, RM-O2]`).
Look cuts need the eyeline map: from the eye point to a named world target (CK-18.D1); the reverse must land on the
target the look named. Sound cuts and split edits (J: incoming sound leads; L: outgoing sound runs under) bridge
picture changes and carry ellipses (CK-20).

## Animatic cuttability review
Cut the previs stills or renders to the plan's timing with the recorded or temp lines (`render.animatic`), then review
with `assets/templates/sequence-review.md` at speed:
1. Each cut: motivation reads; eyelines meet; screen direction holds; angle/size change is enough (CK-20.D1 is a flag
   needing editorial justification, never an automatic reject `[P1:15 RM-ED1]`).
2. Sequence: geography at position-dependent beats (CK-10.E1); repetition (`[P1:15 RM-ED2]`: an ending that repeated
   an earlier set-up 6 s later was merged into one held two-shot); reactions present and timed; air after key lines.
3. Rhythm and pacing: descriptive only (CK-29.D1); does it serve the scene?
4. Route each finding to the earliest artifact: missing set-up → coverage plan (and directing if the cut pattern is
   wrong); eyeline → camera spec or eyeline map; duration → plan timing; geography → coverage (a re-establishing view)
   or lens choice with fcc-cinematography.
In the reference production the segment's animatic, cut from previs stills with real takes, was reviewed and approved by the owner; the
practice is confirmed, its effect on spend was not measured `[P1:EXP EXP-05-03; P1:15 §7]`.

## AI-native coverage `[AI]`
- Generate coverage as a *set* under one scene state (layout, light, wardrobe locked; one action timeline), not shot by
  shot (CK-25 [AI]).
- Prefer cutting patterns that keep each generated unit simple (one action, one gaze target, one speaker), and let the
  cut carry the interaction.
- Generators bias toward fixed clip lengths; do not let the default length decide the cut (CK-29.D3).
- The plan records which set-ups exist *only* as alternates; they are generated only if the primary fails, which keeps
  the editorial waste class small (fcc-production-economics).

## What stays judgement
Whether coverage is sufficient for the scene (CK-25.E1), whether a reaction is credible (CK-26.J1), whether the family
fits the scene (CK-25.J1). The checker proves consistency of the plan, not that the scene will cut.
