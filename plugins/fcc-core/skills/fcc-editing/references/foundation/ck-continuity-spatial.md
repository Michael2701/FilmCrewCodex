---
id: ck-continuity-spatial
title: The spatial-continuity system
version: 0.1.0
concepts: [CK-16, CK-17, CK-18, CK-19]
---
<!-- Size note: this file may run to ~3,000 tokens (README allows it for this cluster); the geometry tests need it. -->
# The spatial-continuity system

**Contents:** CK-16 Screen direction · CK-17 The 180-degree rule (axis of action) and line-crossing techniques · CK-18 Eyeline matching · CK-19 Shot/reverse-shot

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

**Shared rules for this cluster.** Layer L4. Dependency: CK-17 → CK-16; CK-17 → CK-18 → CK-19; upstream CK-01, CK-09,
CK-10, CK-13. These conventions are **orientation safeguards whose importance scales with how much the scene depends
on spatial relations** `[AR (synthesis)]`, not quality guarantees. Findings are layered: measured geometry (`.D`),
measured pixels (`.M`), editorial and artistic notes (`.E`/`.J`); only critical continuity blocks, and every deliberate
exception is recorded with its source `[P1:15 RQ-06]`. Geometry inputs: ground-plane positions per shot, camera pose
(ck-optics-perspective F6), and a **stated coordinate convention** (axes, handedness, units); an ambiguous convention
has produced real defects `[P1:15 RM-PR2]`, `[P1:EXP EXP-04-09]`. Name people, targets and objects by world identity,
never by "left/right of frame" `[P1:15 RM-E3, RM-E5]`. Missing inputs → UNKNOWN, never PASS `[P1:15 RQ-02]`. Check
definitions are `[AR]`/`[AI]` proposals unless a source is given.

## CK-16 Screen direction
- **Principle.** The left/right orientation of movement, gaze and position on the 2D screen, kept consistent across
  cuts so that onscreen space reads as continuous. Murch frames it as the translation of 3D space into the 2D plane of
  the screen `[VP; S-CK-30]`.
- **Purpose.** Consistent direction tells the viewer that a journey continues, that pursuer and pursued converge, or
  that two people face each other. Matched exits and entrances can join different locations into one apparent
  trajectory `[VP; S-CK-01]`.
- **Applies when.** A movement, chase, journey or object handoff continues across a cut; any scene with opposing forces.
- **Consequences.** Followed: a character who exits frame right enters the next shot frame left, moving the same way
  `[VP; S-CK-01]`; a journey keeps one direction (often left-to-right for "outbound") `[AP; PK]`; opposing forces move
  in opposite directions `[AP; PK]`. Matched exit/entrance cuts carry gaze smoothly across the cut; reversing direction
  forces a re-search `[VP; S-CK-01]`. Unmotivated violation: a chase seems to reverse; a traveller seems to turn back.
- **Legitimate exceptions.** A deliberate reversal marks a turnaround (a character turning back, a change of fortune)
  `[AP; PK]`. A neutral shot (movement toward or away from the lens) or an onscreen turn resets direction
  `[VP (character movement, cutaways); S-CK-32]`.
- **Intentional departure.** Per-cut decision ("reversal marks the turn"). Still required: the reversal is the only
  change at that cut, so it reads as meaning rather than error.
- **Violation signatures.**
  - Coverage of one moving action from opposite sides, so characters swap screen sides mid-walk `[P1:15 RM-E2]`.
  - Positive pattern: an object leaving one shot picture-right enters the next from the left by design, and the
    handoff direction is part of the shot record `[P1:15 RM-E6]`.
  - **[AI]** Independently generated shots of "the same chase" have random left/right motion. Horizontally mirrored
    regenerations flip text and asymmetric costume details. Vehicles drive in contradictory directions across cuts.
- **Checks.**
  - `CK-16.D1` Projected direction: for each moving subject, sign of the image-x velocity (F6 projection of its path)
    in consecutive shots of one continuous movement is equal; exit edge of shot n is opposite the entry edge of shot
    n+1. A shot whose motion is mainly in depth (|image-x velocity| below the project tolerance) is neutral and resets.
  - `CK-16.D2` Shot-list annotations: every shot of a continuing movement or handoff records direction and exit/entry
    side; a reversal without a decision or a neutral/turn shot between is a finding.
  - `CK-16.M1` From pixels: motion vectors and exit/entry sides by optical flow and tracking; mirrored-frame detection
    (flipped text, swapped asymmetric details).
  - `CK-16.E1` Is a reversal intentional and readable in the cut?
- **Evidence.** Grade P + T (attention). One experiment found right-to-left motion rated less positive and less active
  `[VP; S-CK-22]`: a single US sample with one stimulus, so `[HY]` for generalisation. Sources: S-CK-01, -22, -30, -32.
  Production: `[P1:15 RM-E2, RM-E6]`. Gap: `[OQ]` screen direction in right-to-left reading cultures untested.

## CK-17 The 180-degree rule (axis of action) and line-crossing techniques
- **Principle.** For an interaction, an imaginary line (the axis of action) runs between the main subjects or along the
  direction of movement. Keeping all set-ups on one side preserves left/right positions, gaze directions and movement
  directions across cuts `[VP; S-CK-01, S-CK-28]`.
- **Purpose.** Orientation: who is talking to whom, who is chasing whom. David Mullen ASC is quoted: the rule exists
  for one reason, to avoid confusion; if the audience isn't confused it is "not that critical"
  `[VP (secondary quote); S-CK-32]`.
- **Applies when.** Scenes that depend on spatial relations (dialogue between two or more, chases, threat
  positions). Weight falls as dependence on spatial relations falls `[AR (synthesis)]`.
- **Consequences.** Followed: screen positions and eyelines stay stable, so cuts recede. Unmotivated crossing: two
  characters both look screen-left in their singles and appear to face the same way; a chase appears to reverse.
  Measured cost is smaller than folklore: viewers can detect violations when tested and violations can confuse
  `[VP; S-CK-04]`, but eye movements after reversed-angle cuts show almost no evidence of confusion
  `[VP; S-CK-03]`, viewers often miss crossings in normal viewing `[VP; S-CK-01]`, and violations did not reduce
  liking `[VP; S-CK-04]`.
- **Line-crossing techniques** `[VP; S-CK-32 unless noted]`:
  1. The camera moves across the line within a shot (arc, dolly), carrying the viewer (*Fight Club* phone-booth arc;
     *Requiem for a Dream* swooping arcs).
  2. Characters move and redefine the axis within a shot.
  3. A cutaway or transition shot between the two sides.
  4. A neutral, on-axis shot (looking or moving straight toward or away from the lens), then the new side
     `[AP; PK; S-CK-41 IDENTIFIED]` (not covered by the inspected source).
  5. A new establishing shot redefines the geography `[AP; PK]`.
- **Legitimate exceptions.** Ozu nearly always cuts across the axis, by 180° or 90°, so cuts are conspicuous and
  eyelines "wrong": a coherent alternative system, not error `[VP; S-CK-33; IDENTIFIED S-CK-34]`. Matthew Libatique ASC
  describes a snap line-cross in *Requiem for a Dream* to mark a tonal shift `[VP (secondary quote); S-CK-32]`. In *The
  Shining* Kubrick shot wides from both directions but kept screen direction consistent in close-ups `[VP; S-CK-32]`.
- **Intentional departure.** Per-cut decision or canon system (as Ozu). Still required: the viewer can tell who is who
  after the cross (`.E1` still runs, as information).
- **Violation signatures.**
  - Each set-up solved alone, with no cut-level check; consecutive set-ups of one
    action placed on opposite sides of the line without a technique from the list `[P1:15 RM-E1, RM-E2]`.
  - **[AI]** The most common failure when each shot is generated from text alone: no shared camera model. Mirrored
    reverse shots and characters swapping screen sides are the norm unless positions and camera side are constrained.
- **Checks.**
  - `CK-17.D1` Side-of-line: for axis subjects A, B (or A and its direction of travel) and camera C on the ground plane,
    `s = sign((Bx−Ax)(Cy−Ay) − (By−Ay)(Cx−Ax))`. All set-ups of a scene segment share one `s`. Distance to the line
    `p = |…| / |B−A|`; p below the project tolerance, or an optical axis along the line, marks a neutral set-up.
  - `CK-17.D2` Screen order: the projected image-x order of A and B (F6) is the same in every set-up showing both.
  - `CK-17.D3` Every sign change of `s` between consecutive set-ups has a recorded technique (1–5) or a declared
    departure; otherwise finding.
  - `CK-17.M1` From pixels: face screen side and gaze direction per shot, compared across cuts.
  - `CK-17.E1` Does a crossing confuse in context?
  - `CK-17.J1` Is the crossing expressive?
- **Evidence.** Grade P + T (mixed). Sources: S-CK-01, -03, -04, -28, -30, -32, -33, -34, -41, -65 (Kraft and
  d'Ydewalle studies IDENTIFIED, not read). Production: `[P1:15 RM-E1, RM-E2]`.

## CK-18 Eyeline matching
- **Principle.** A cut from a character looking offscreen to what they see (or whom they address), with gaze direction
  and height consistent with the target's position `[VP; S-CK-28]`. Murch: imaginary eyeline "laser beams" should
  intersect across shot/reverse, like "clashing swords" `[VP; S-CK-30]`.
- **Purpose.** It binds separate shots into one space and one relationship, and produces POV and Kuleshov-type
  inferences `[VP; S-CK-13]`. Viewers follow head turns and gaze shifts to the target, often before the cut
  `[VP; S-CK-01]`.
- **Applies when.** Every offscreen look whose target appears in an adjacent shot; every shot/reverse.
- **Consequences.** Followed: gaze direction, angle and height match the target's position and relative height (CK-13);
  the actor looks close to the lens for intimacy without looking into it `[AP; PK]`; the target appears where the gaze
  cued attention `[VP; S-CK-01]`. Unmotivated violation: characters seem to look past each other or at a third person;
  a seated person appears to look up at someone standing lower.
- **Legitimate exceptions.** Direct address into the lens breaks the fourth wall deliberately `[AP; PK]`. Ozu's
  deliberately "wrong" eyelines `[VP; S-CK-33]`. Gaze can cue attention offscreen without the eyes leaving their screen
  location `[VP; S-CK-01]`.
- **Intentional departure.** Declared per shot (direct address) or as a canon system. Still required: the target the
  look refers to is unambiguous in the cut.
- **Violation signatures.**
  - Across a cut both characters look picture-right "as if at a third person" `[P1:15 RM-E1]`.
  - Gaze written in camera terms or not at all; the look drifts into the lens `[P1:15 RM-E3]`.
  - Off-screen partner placed almost behind the camera: a near-lens target, which generators turn into camera gaze
    `[P1:15 RM-C3]` **[AI]**.
  - **[AI]** Generated faces default to looking at or near the lens; gaze direction is weakly controllable, so
    shot/reverse pairs often fail to "meet"; gaze drifts within a shot. Where an eyeline cannot be generated reliably
    with two faces in frame, re-cover it as singles rather than retry `[P1:15 RM-E4]`.
- **Checks.**
  - `CK-18.D1` Expected gaze: from the eye point E to the named world target T, `g = T − E`; project E and E + g into the
    image (F6) for screen direction. In a look/target pair the two screen-x directions are opposite; pitch sign agrees
    with relative eye heights (CK-13).
  - `CK-18.D2` Gaze-to-lens angle `α = angle(T − E, L − E)`, L = lens position. Small α is flagged before shooting or
    generation; the threshold is project-set and, for generators, a provider limit, not a craft rule `[P1:15 RM-C3]`.
  - `CK-18.D3` Every look in the shot record names its target by world identity; screen-relative wording is a finding
    `[P1:15 RM-E3]`.
  - `CK-18.M1` Gaze estimation (yaw, pitch) per shot vs the `.D1` expectation, over the whole used interval.
  - `CK-18.E1` Do the eyelines meet in the cut?
- **Evidence.** Grade P + T. Sources: S-CK-01, -13, -28, -30, -33. Production: `[P1:15 RM-C3, RM-E1, RM-E3, RM-E4]`.

## CK-19 Shot/reverse-shot
- **Principle.** Alternating shots of characters, typically in conversation, often over-the-shoulder or matched
  singles, edited on the axis and with matching eyelines `[VP; S-CK-28, S-CK-01]`.
- **Purpose.** It controls whose reaction we see when, gives the editor control of performance and timing (CK-25/26),
  and builds relationships through repeated framing. Conversational turns cue the cut; viewers' gaze anticipates the
  next speaker `[VP; S-CK-01]`.
- **Applies when.** Dialogue or exchange between characters cut as separate set-ups.
- **Consequences.** Followed: matching sizes and angles for equal relationships, asymmetry for imbalance `[AP; PK]`;
  consistent screen positions `[VP; S-CK-01]`; cut on or slightly before the turn change, *or* stay on the listener
  `[AP; PK]`. Unmotivated violation: unequal sizes or heights imply a power relation the scene does not intend; the two
  sides look like different places or times.
- **Legitimate exceptions.** Two-shot or long-take dialogue avoids fragmentation when *shared space* is the point
  `[AP; PK]`. Yale's *Stendhal Syndrome* example applies shot/reverse to a person and a painting, so the painting seems
  to look back `[VP; S-CK-28]`. Shot/reverse can fabricate presence: Smith's *Last Year at Marienbad* example
  `[VP; S-CK-01]`.
- **Intentional departure.** Declared asymmetry ("she is always framed tighter"). Still required: CK-17 and CK-18
  hold, or their departures are declared too.
- **Violation signatures.**
  - Interactions too complex to render in one frame planned as one shot; cuttable singles from the start work better
    `[P1:15 RM-ED3]` **[AI]**.
  - **[AI]** Lighting direction, background, wardrobe and time of day differ between the two sides (CK-22/23).
    Mirrored axis (CK-17). Mouths or reactions out of sync with the dialogue track (CK-24).
- **Checks.**
  - `CK-19.D1` Size and height parity: computed frame heights (CK-14.D2) and camera-to-eye angles (F6) of the paired
    singles agree within the project tolerance when the relationship is declared equal; differ as declared otherwise.
  - `CK-19.D2` Screen positions of the pair are opposite and stable across the exchange (CK-17.D2, CK-18.D1).
  - `CK-19.M1` From pixels: screen side, gaze, key-light direction, background and wardrobe consistency between sides.
  - `CK-19.E1` Rhythm and choice of speaker vs listener in the cut.
  - `CK-19.J1` Is the pattern (or its avoidance) right for the scene?
- **Evidence.** Grade P + T. Sources: S-CK-01, -28. Production: `[P1:15 RM-ED3]`.
