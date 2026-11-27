# Department briefs: translating intent into executable decisions

**Contents:** Principle · The translation test · Brief per department · Required content vs framing · Gaze and
position language · Sound intent · Generation planning brief · Disagreements · Handoff contents

## Principle
A brief is an artifact, not a conversation summary `[AR; 07 §6]`. It gives each department the beat-level goal, the
decisions that are theirs, the constraints, the deliverable and the check that proves it. It never pre-empts a
department's own decision with false precision ("40 mm, 1.55 m") unless directing has a motive for that exact value.
Every agent receives the authoritative files it decides on, not quotations of them `[P1:15 RM-PR3]`.

## The translation test
Directorial intent is executable when another skill can act on it without asking what it means.

| Intent as often written | Executable form | Owner of the next step |
|---|---|---|
| "She feels trapped" | B3: she backs to the counter (named mark), the doorway is behind him; must see: her face and the doorway in one frame (should) | previs (marks), cinematography (required content) |
| "Tense dinner" | B1–B4: nobody looks at the father; he eats; the son watches the father's hands; reaction available on every line of the father | performance (gaze targets), editing (reactions) |
| "Cover the argument" | Two singles on the near side of the axis, one two-shot master; cut on the mother's step at B4; insert of the letter at B5 | cinematography, editing |
| "He looks off-screen left" | He looks at the clock above the door (OBJ-CLOCK) | performance, script supervision |
| "Make it cinematic" | Not a brief. State the beat, the audience's knowledge and the feeling; let the departments propose | — |

## Brief per department
- **Cinematography:** per shot: beat, required content (who/what must read, with priority), camera motive (eye line,
  POV, high/low angle and why), movement motive, light motivation from the world. Cinematography returns
  `camera_spec` and computed framing.
- **Previs-spatial:** marks, routes, timings, door and prop states, poses (seated, kneeling), what must be visible
  together; asks for `blocking.validate` and `camera.verify` at an agreed depth.
- **Performance:** per beat per character: intention (to + verb), stimulus, what the audience must read from them,
  register. Performance returns `performance_spec` with mechanics, gaze targets, timing.
- **Script supervision:** story day, presence in and out, prop and wardrobe states, which beats reset the axis,
  intended axis crossings with their decision id.
- **Editing:** coverage plan, intended cut points, where a reaction carries the beat, where geography must be
  re-established; asks for a cuttability pass and an animatic review.
- **Production design / props:** what the space and objects must say (class, period, wear), which surfaces receive
  which props, which openings are used.
- **Sound / dialogue-voice:** off-screen presence, sound-producing actions, overlaps, silences, delivery intent per
  line (delivery mechanics belong to performance; voice identity to dialogue-voice).

## Required content vs framing
Say what must be seen and how important it is; let cinematography and previs find the frame. Asking a camera for what
it physically cannot see was the commonest early camera defect `[P1:15 RM-C1]`. A required-content line names
subjects and features in world terms and a priority, e.g. `must: mother's face (readable, ≥ medium close size);
should: the doorway; prefer: the clock`.

## Gaze and position language
Use named world targets for every look and position. Screen terms ("frame right", "towards camera") are ambiguous
across angles and push looks into the lens `[P1:15 RM-E3; CK-18.D3]`. State the axis convention when handing
coordinates `[P1:15 RM-PR2]`.

## Sound intent
Directing states what sound must do for the beat (presence of an unseen person, a stimulus for a reaction, silence
before the turn). Sound planned after picture acceptance had to be added late `[P1:15 RM-S3]`; put the intent in §8
so fcc-sound can build a cue sheet with picture.

## Generation planning brief
When shots will be generated: name the high-risk beats (multi-person interaction, contact, off-screen gaze, small
props), the set-ups already split for the method, the start-frame before-state for each shot (not its event)
`[P1:15 RM-CS2]`, and the stop conditions. Provider limits used in these choices are cited from the project's dated
capability card, never stated as craft rules `[P1:15 RQ-11]`.

## Disagreements
Inside delegation, directing decides and records both positions and the reason (`decisions_applied`). If the choice
touches a reserved item (story, dialogue, canon, the creative brief or a protected decision, budget), escalate with the packet from
fcc-correction-loop. Conflicting department proposals go into the package as options with trade-offs, never picked
silently `[AR; 07 §7.1]`.

## Handoff contents
Every brief carries: source versions (screenplay, canon, spatial model), author skill, approval state, open questions
with ids and owners, and the changes since the previous version `[AR; 07 §6]`.
