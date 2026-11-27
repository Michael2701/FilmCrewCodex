---
id: ck-editing-construction
title: Editing construction — coverage, reactions, inserts, montage
version: 0.1.0
concepts: [CK-25, CK-26, CK-27, CK-28]
---
# Editing construction — coverage, reactions, inserts, montage

**Contents:** CK-25 Coverage strategies · CK-26 Reaction shots · CK-27 Cutaways and inserts · CK-28 Montage theory (Soviet montage, Kuleshov effect)

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

A technically good isolated shot can still fail in the edit `[P1:EXP EXP-05-04]`. Most judgments here are `.E`: they
need the adjacent shots and the sound. Upstream: CK-01, CK-06, CK-09, CK-17, CK-19, CK-21.

## CK-25 Coverage strategies
- **Principle.** The plan of set-ups shot for a scene so the editor has choices. There are two families `[AP; PK;
  S-CK-41, S-CK-42 IDENTIFIED]`. One is master plus coverage (master, mediums, singles, overs, inserts). The other
  covers the alternatives: "cutting in the camera" or shooting only planned pieces, the oner or long take,
  multi-camera, and reactive documentary-style coverage. Practice: cover every line from the angles needed to tell the
  scene, with action overlap at intended cut points (CK-21), on one side of the axis (CK-17). The DGA teaches blocking
  and shot-list planning together for efficiency `[VP-s; S-CK-37]`. Kubrick reportedly shot wides from both directions
  but held one direction for close-ups `[VP; S-CK-32]`.
- **Purpose.** Coverage decides where meaning can still be adjusted later: performance selection, pacing, emphasis,
  rescue. Less coverage keeps authorship with the director and the staging. More coverage moves decisions to the
  cutting room `[PK]`.
- **Applies when.** Every scene that will be cut. The amount and family follow the scene's purpose, budget and the
  risk of each set-up.
- **Consequences.** Adequate coverage lets the scene be cut, tightened and rescued. Missing coverage leaves no reaction,
  no cutaway, no overlap and no clean in or out. Coverage without narrative purpose wastes budget `[P1:EXP EXP-05-05]`.
- **Legitimate exceptions.** The long take, chosen for real-time tension and shared space (long takes with tracking or
  crane movement) `[VP; S-CK-28]`. Minimal coverage to force the edit `[PK]`.
- **Intentional departure.** A canon or scene-level decision ("this scene is one take", "no reverse"). Still required:
  the chosen coverage can deliver every story beat, and the risk moves to within-shot continuity (CK-20).
- **Violation signatures.** Scenes that cannot be cut. Planned durations shorter than the recorded line plus reaction
  space `[P1:15 RM-D2]`. Variety pursued for its own sake: an unusual angle or height with no motivation
  `[P1:15 RM-C6]`. **[AI]** Coverage has its own cost profile here. Each angle is cheap to generate, but making the
  angles consistent with each other is the bottleneck. AI coverage therefore means generating sets of shots under a
  shared scene state: layout, light and wardrobe locked, and one action timeline. A long take moves the risk to drift
  within the shot. Production classes:
  - Interactions that cannot be generated reliably in one frame are planned as cuttable coverage (singles, split
    action) from the start `[P1:15 RM-ED3]`.
  - When a set-up fails repeatedly, re-cover it rather than retry `[P1:15 RM-E4, RQ-11]`.
  - Generated clips need handles, because timing is measured, not assumed `[P1:15 RM-ED4]`.
  - When the required content cannot be shot, the choice is surfaced before generation: move the prop, accept an
    insert, or split the shot `[P1:15 RM-B5]`.
- **Checks.**
  - `CK-25.D1` Shot-list completeness against a coverage template: every line covered by at least one angle; a
    reaction available; a cutaway available.
  - `CK-25.D2` Every planned duration is at least the line plus reaction space, and generated shots carry handles
    `[P1:15 RQ-10]`.
  - `CK-25.E1` Is the coverage sufficient in the edit?
  - `CK-25.J1` Does each set-up have a narrative purpose, and does the coverage family fit the scene?
- **Evidence.** P/H. S-CK-28, S-CK-32, S-CK-37, S-CK-41, S-CK-42; production `[P1:15 RM-D2, RM-C6, RM-ED3, RM-ED4,
  RM-E4, RM-B5]`.
  - Gap: no inspected ASC/BSC or DGA source on coverage itself (05 §9).

## CK-26 Reaction shots
- **Principle.** A shot of a character responding (listening, realising, feeling) to an action or line, usually from
  someone offscreen at that moment. Practice: shoot listening coverage with real off-camera lines. Cut to the reaction
  when it *is* the story, when the line's impact matters more than its delivery `[AP; PK]`. A behaviour change before
  the cut and a reaction after it strengthen the inference `[VP; S-CK-13 citing S-CK-64]`.
- **Purpose.** The audience often learns how to feel from the listener. Reactions carry subtext (CK-06) and emotional
  pacing (CK-30). Context changes how a (near-)neutral face is read. The effect is strongest for neutral faces and
  depends on POV linkage `[VP; S-CK-10, S-CK-11, S-CK-13]`. Holding on a reaction, or cutting to one, is a major
  instrument of meaning `[PK]`. Comedy editors use reaction shots to reveal the reacting character or to stand in for
  the audience `[VP; S-GAP-31]`.
- **Applies when.** A line or action has an impact that the story needs the audience to register.
- **Consequences.** A well-placed reaction lands the beat and its subtext. A missing, early or late one leaves the
  beat unregistered, or tells the audience what to feel.
- **Legitimate exceptions.** Withholding the reaction (staying on the speaker, or on a back) to create suspense or
  ambiguity `[PK]`.
- **Intentional departure.** A scene decision to withhold. Still required: the withheld reaction is felt as withheld,
  and it is not merely missing coverage.
- **Violation signatures.** Mugging reactions. Reactions out of sync with their stimulus. A reaction that does not
  name its trigger in the plan, so it lands before the line or after the cut `[P1:15 RM-P3]`. No reaction space
  budgeted in the duration `[P1:15 RM-D2]`. **[AI]** Generated "reactions" over-express prototype emotions (CK-32),
  are generated without knowledge of what is being reacted to, or default to generic nodding or smiling
  `[P1:15 RM-P1]`.
- **Checks.**
  - `CK-26.M1` Timing: reaction onset relative to its stimulus.
  - `CK-26.E1` Primary: does the reaction work with the adjacent shot and the sound?
  - `CK-26.J1` Is the reaction credible?
- **Evidence.** T (context effect) + P. S-CK-10, S-CK-11, S-CK-13, S-CK-64, S-GAP-31; production `[P1:15 RM-P1,
  RM-P3, RM-D2]`.

## CK-27 Cutaways and inserts
- **Principle.** An *insert* is a close shot of a detail within the scene's space: a hand, a letter, a prop. A
  *cutaway* goes to something outside the main action: another space, or a person not at the scene's centre. Usage
  varies by source: Yale's "cut-in" and "cut-away" mean moving to a closer and to a more distant view of the same space
  `[VP; S-CK-28]` (see ck-glossary). Second-unit work commonly includes establishing shots, inserts, b-roll and stunts
  `[VP (listing only); S-CK-69]`. Practice: inserts match the master's light, props and hands. Cutaways are motivated
  by an attention cue (a sound, a look) `[VP; S-CK-01 (attention cues)]`.
- **Purpose.** Inserts give information that must be read (a clue). Cutaways give context, irony, time compression or
  relief. Both bridge line crossings and continuity gaps (CK-17) `[VP; S-CK-32]`.
- **Applies when.** A detail must be read, a time cut must be covered, or attention is cued outward.
- **Consequences.** Motivated inserts and cutaways inform and smooth. Patch-only cutaways break rhythm and tell the
  viewer that something is being hidden.
- **Legitimate exceptions.** Unmotivated cutaways as poetic or associative montage (CK-28). Ozu-style intermediate
  shots that delay or redirect `[VP; S-CK-33]`.
- **Intentional departure.** A canon style rule (for example, associative cutaways). Still required: inserts of story
  information stay legible and correct.
- **Violation signatures.** Inserts with the wrong hands, light or prop state. Cutaways used only to patch. A prop
  introduced in an insert with no established source in the scene reads as a mistake `[P1:15 RM-O5]`. **[AI]**
  Generated inserts of text (letters, screens) contain illegible or changing text. Insert hands do not match the actor
  (skin, rings, sleeves). A "hands only" insert is rendered as a full figure. Design such inserts around the known
  limit rather than retry them `[P1:15 RM-O5]`.
- **Checks.**
  - `CK-27.D1` Insert text content matches the script.
  - `CK-27.M1` Text legibility (OCR); hand and costume match to the actor.
  - `CK-27.E1` Is the placement motivated and is the rhythm intact?
- **Evidence.** P. S-CK-01, S-CK-28, S-CK-32, S-CK-33, S-CK-69; production `[P1:15 RM-O5]`.

## CK-28 Montage theory (Soviet montage, Kuleshov effect)
- **Principle.** *Montage* has two senses: a synonym for editing, and the Soviet approach that juxtaposes shots to
  produce meanings present in neither shot alone (Kuleshov, Pudovkin, Vertov, Eisenstein) `[VP; S-CK-28]`. Eisenstein's
  1929 typology: metric, rhythmic, tonal, overtonal and intellectual montage `[VP-s; S-CK-59 (IDENTIFIED; snippet
  seen)]`. The "montage sequence" (compressed time with music) is a later Hollywood usage `[PK]`.
- **Purpose.** Juxtaposition creates inference, metaphor, irony and emotional colouring: the intellectual montage of
  *October*; the baptism intercut with killings in *The Godfather* `[VP; S-CK-28]`. "Creative geography" builds one
  apparent space from separate locations `[VP; S-CK-01]`.
- **Status of the Kuleshov evidence** `[VP; S-CK-13 unless noted]`. The original footage is lost and contemporary
  reports conflict. Prince & Hensley (1992; n=137, single trial): a null result, later criticised as underpowered
  `[VP; S-CK-13]` `[VP-s; S-CK-12]`. Mobbs et al. (2006; n=14, fMRI): context changed attributions, with context shown
  *before* the face `[VP; S-CK-11, S-CK-13]`. Barratt et al. (2016; n=36): "some sort of" effect, with valence and
  arousal significant only for some conditions `[VP; S-CK-10, S-CK-13]`. Music alone shifts judgments of neutral faces
  (an auditory Kuleshov effect) `[VP; S-CK-13]`. The mechanism is unresolved. The effect depends on POV linkage
  `[VP; S-CK-13 citing S-CK-64]`. Egizii et al. mention confirming studies with caveats `[VP; S-CK-22]`. Teach it as
  a real, modest, context- and design-dependent effect. It is not a guarantee that any face plus any cutaway yields
  any emotion `[AR]`.
- **Applies when.** Meaning is meant to arise from juxtaposition: associative sequences, intercutting, context-led
  reactions (CK-26).
- **Consequences.** Designed juxtaposition makes the audience infer. Accidental juxtaposition produces unintended
  meanings.
- **Legitimate exceptions.** Continuity-style editing suppresses the visibility of juxtaposition, while Soviet-style
  collision makes it visible. Both are legitimate styles with different aims `[AP; S-CK-28]`.
- **Intentional departure.** A declared editing style. Still required: the intended inference is stated in the cut
  notes, so a reviewer can judge whether it reads.
- **Violation signatures.** Accidental comedy from juxtaposition. "Montage" used as filler. **[AI]** Auto-assembly
  produces juxtapositions with no intended inference. Generated faces are rarely neutral enough to take on the
  context's colouring (CK-32).
- **Checks.**
  - `CK-28.E1` Does the juxtaposition produce the intended inference, and no unintended one?
  - `CK-28.J1` Is the montage style appropriate to the film?
- **Evidence.** T (mixed) + H. S-CK-01, S-CK-10–S-CK-13, S-CK-22, S-CK-28, S-CK-59, S-CK-60, S-CK-64.
  - Gap: Eisenstein and Kuleshov primary texts not accessed; Prince & Hensley only secondary (05 §7).
