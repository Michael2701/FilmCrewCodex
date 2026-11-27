# Behaviour profiles and performance continuity

**Contents:** Why a profile · What goes in it · Deriving traits from evidence · Using the profile · Arc vs drift ·
Performance continuity across shots · Continuity in generated work · Checks

## Why a profile
Character specificity is what separates a performance from "generic pleasant human" behaviour, a typical generated
default (CK-05 AI signatures). A character's behavioural signature — tempo, gestures, stillness, how they listen —
stays stable across scenes while varying with the arc `[AP; 06 §1.2]`. The profile writes that signature down so every
spec, reference choice and review uses the same one. Template: `assets/templates/behaviour-profile.yaml`.

## What goes in it
- Traits (3–7), each with **how it shows** in observable terms and its **source**.
- Tempo: walk, speech, reaction latency.
- Default stillness; gaze habits (default target, avoidance, when eyes are held); hands at rest, habitual business,
  what the hands never do.
- Listening behaviour; behaviour under pressure; things the character never does.
- Culture and period norms for distance, touch and gesture (CK-33, CK-40).
- Arc notes: where and how the profile is allowed to change, by scene.
- Reference takes from the performance library (acting style, motion) — never identity references.

## Deriving traits from evidence
1. Script: action lines, what the character does when not speaking, what others say about them, what they choose
   under pressure (character revealed by choice, CK-05).
2. Canon: character bible, approved decisions, the register rule.
3. Research for period and culture (CK-40); a human expert for cultural appropriateness (CK-33.J1).
4. Anything not supported by these is `source: proposed` — a delegated suggestion recorded in `decisions_applied`, not
   canon. Changing an *established* identity or character trait is reserved (fcc-authority).

## Using the profile
- Choose mechanics from the profile, not from a generic table: a character whose stress shows as stillness does not
  fidget in the spec.
- Choose tactics consistent with the profile, unless the beat is the point where the character breaks pattern — then
  say so in the spec (`subtext` or `scale_note`) so review does not flag it as drift.
- Give each character a distinct tempo in multi-person scenes; everyone moving at the same tempo is a generated
  signature (CK-31 AI signatures).

## Arc vs drift
A change is arc when the script motivates it and the profile's `arc_notes` record it; otherwise it is drift. Review
flags drift as F4 (recommendation) unless it contradicts canon (F2).

## Performance continuity across shots
- **Physical business** (hand, prop, head position, timing of moves on words) repeats across set-ups of the same
  moment so coverage can intercut `[PK; CK-24]`. The script supervisor notes business on specific words; the spec's
  `continuity_in`/`continuity_out` and interactions carry it.
- **Emotional and energy level** continues across the cut; tears in the wide and dry in the close-up is a defect
  (CK-24 signatures). Breath state, sweat, tears are state fields.
- **Exceptions:** editors put emotional truth ahead of physical match `[VP; S-CK-30]`. An approved choice that accepts
  a physical mismatch is recorded as `continuity_break` with its decision id.

## Continuity in generated work
Each generated shot resets intensity, breath and posture unless told otherwise (CK-24 AI signatures). Put the in-state
into each shot's spec and the start frame (the before-state, not the event `[P1:15 RM-CS2]`), and keep the profile and
reference takes the same across the shots of a scene.

## Checks
- `CK-24` (validator): out-state of a beat equals the next beat's in-state for shared keys, unless a break is decided.
- `CK-24.M1` pose/expression trajectory at cut boundaries: descriptive only.
- `CK-24.E1` arc continuous across the cut — sequence review.
- `CK-31.J1` credible and specific for this person — reviewer or human.
