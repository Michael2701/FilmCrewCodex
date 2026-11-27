---
id: ck-staging-space
title: Staging and space
version: 0.1.0
concepts: [CK-08, CK-09, CK-10]
---
# Staging and space

**Contents:** CK-08 Mise-en-scène · CK-09 Blocking and staging · CK-10 Establishing geography

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

**Shared rules for this cluster.** Layer L2 (world and staging); CK-08 → CK-09 → CK-10, and CK-09/CK-10 feed the axis
of action (CK-17). The deterministic checks need a scene model: set geometry with elevations, positions and routes
per shot, a stated coordinate convention. Without it they return UNKNOWN, never PASS `[P1:15 RQ-02]`. A spatial
infeasibility found before generation costs a review round; found after, it costs paid regeneration `[P1:15 §4.1]`.
Check definitions are `[AR]`/`[AI]` proposals unless a source is given.

## CK-08 Mise-en-scène
- **Principle.** Everything placed before the camera and how it is arranged: setting and décor, lighting, costume and
  make-up, performance and figure placement, and the representation of space (deep or shallow, offscreen, frontality)
  `[VP; S-CK-28]`.
- **Purpose.** It externalises mood, class, psychology and relationships. Yale documents *2001*'s sterile décor,
  *Senso*'s rich vs barren interiors marking social difference, and deep staging in *The Color of Paradise* expressing a
  blind child's difficulty and emotional distance `[VP; S-CK-28]`.
- **Applies when.** Every frame; most strongly where décor or costume must say something the dialogue does not.
- **Consequences.** Followed: every visible element serves the story or is neutral; lighting schemes match genre and
  tone (three-point for glamour, high-key for comedy and musicals, low-key for noir and suspense) `[VP; S-CK-28]`.
  Unmotivated violation: elements that contradict period, class or character; decorative excess that steals
  attention (CK-01).
- **Legitimate exceptions.** Genre associations are conventions of a tradition, not meanings intrinsic to the
  technique; readings "aren't exclusive" `[VP; S-CK-28]`. Clutter and visual noise can be intended, for chaos or
  realism.
- **Intentional departure.** A canon design rule (palette, period liberties, stylisation). Still required: the design
  bible is the single reference that `.M1`/`.D1` run against, and deliberate anachronism is listed there.
- **Violation signatures.**
  - Furniture or set dimensions not checked against real or period references, then built upon by blocking
    `[P1:15 RM-PD1]`; set elevations assumed silently `[P1:15 RM-PD5]`.
  - Sets that look newly built where the story needs a lived-in, worn place `[P1:15 RM-PD6]`.
  - **[AI]** Plausible-but-wrong set dressing (anachronisms, garbled signage, impossible architecture). "Average"
    décor with no character specificity. Generators redraw the room between or within shots, especially from weak
    geometric conditioning `[P1:15 RM-PD4]`. Set elements change between shots (CK-22).
- **Checks.**
  - `CK-08.D1` Colour palette of frames vs the reference palette.
  - `CK-08.D2` The set spec states every dimension and elevation the staging depends on; assumptions are listed as
    unconfirmed until the production designer confirms them `[P1:15 RM-PD5]`. Age and wear are stated design
    parameters `[P1:15 RM-PD6]`.
  - `CK-08.M1` Object detection against the design bible (period, class, character).
  - `CK-08.M2` Set fidelity per frame by region class (floor, wall, furniture) against the set model, re-checked in every
    sampled frame; edge-line agreement alone is too weak `[P1:15 RM-PD3]`.
  - `CK-08.J1` Expressive fit.
- **Evidence.** Grade H/P. Sources: S-CK-28, -46. Production: `[P1:15 RM-PD1, RM-PD3–PD6]`.

## CK-09 Blocking and staging
- **Principle.** The planned positions and movements of actors and camera within a set over the course of a scene.
- **Purpose.** It makes relationships and power shifts visible (who moves toward or away from whom, who holds the
  centre), shapes the scene's rhythm, and determines what coverage is possible `[PK; S-CK-41, S-CK-42, S-CK-52
  IDENTIFIED]`.
- **Applies when.** Every scene with people; the physical checks apply to every move, door and hand contact.
- **Consequences.**
  - Followed: block from the actors' intentions first, then place the camera. The DGA teaches blocking plans and shot
    lists together as an efficiency and coordination tool `[VP-s; S-CK-37]`. One documented director's method: a
    private blocking rehearsal at call with actors, DP, 1st AD and script supervisor, blocking the actors are
    comfortable with, lighting from that staging, then rehearsing shot and performance; it illustrates practice, not a
    norm `[VP; S-GAP-29]`. Moves are motivated by intention (approach, avoid, claim space) and can reset the axis of
    action (CK-17) `[VP; S-CK-32]`.
  - Unmotivated violation: aimless moves; actors "parked" for the camera; staging that makes the edit impossible (no
    clean entrances or exits); staging that is physically impossible in the set.
- **Legitimate exceptions.** Static, frontal tableau staging as a style (Ozu, Andersson, Anderson) `[PK]`. Improvised
  staging with a reactive camera in vérité styles `[VP; S-CK-28 (handheld)]`.
- **Intentional departure.** A canon staging style (tableau, improvised). Still required: the physical checks
  (`.D2`) hold, because a declared style does not make a body pass through a table.
- **Violation signatures.**
  - Blocking written as prose or typed coordinates with no walk-through: people through people or furniture, marks
    inside walls, unreachable seats, actors inside a door's sweep, hand contacts at impossible reach or force
    `[P1:15 RM-D1, RM-B1–B3]`.
  - Principals stacked on one line of sight or nearly overlapping through the lens `[P1:15 RM-B4]`.
  - Prop placement fixed before shot design, so the required action cannot be shot `[P1:15 RM-B5]`.
  - **[AI]** No persistent scene layout: characters teleport between shots, relative positions mirror, walking paths
    contradict room geometry, in-shot movement drifts aimlessly.
- **Checks.**
  - `CK-09.D1` Positions per shot match the floor plan and the scene-state record (start and end marks, facing, pose).
  - `CK-09.D2` Physical feasibility over time: bodies (not points) sampled along routes against set, doors (sweep,
    reach) and other actors; key moments sampled densely; the full validation depth is fixed before the first review
    round and all findings are batched `[P1:15 RQ-04, RM-PR4]`.
  - `CK-09.D3` Minimum on-screen separation of principals, computed through each camera (projection F6 in
    ck-optics-perspective); threshold set by the project `[P1:15 RM-B4]`.
  - `CK-09.M1` Pose and position estimation from frames vs the record.
  - `CK-09.J1` Is each move motivated?
  - `CK-09.E1` Is the staging cuttable (entrances, exits, overlap for match on action, CK-21)?
- **Evidence.** Grade P/H. Sources: S-CK-37, -41, -42, -52, -32, -28, S-GAP-29. Production:
  `[P1:15 RM-D1, RM-B1–B5, RQ-04]`.

## CK-10 Establishing geography
- **Principle.** Giving the audience a usable mental layout of a space: who is where relative to whom and to exits or
  objects. Traditionally done with an establishing or master shot and re-establishing shots `[VP; S-CK-28]`.
- **Purpose.** Spatial clarity is the precondition for suspense based on position (the threat behind the door), and
  lets later close shots be read without re-orientation `[PK]`.
- **Applies when.** Scenes whose drama depends on positions, distances, exits or hidden areas; after major moves.
- **Consequences.**
  - Followed: a wide view early, re-established after major moves. Smith's evidence complicates this: viewers do not
    hold complete spatial maps; what matters is *clear screen locations* for each character and rapid orientation to
    each new shot's content `[VP; S-CK-01 citing Germeys & d'Ydewalle; Block]`. Geography can be built without a
    master, through gaze cues alone; in Smith's *Blade Runner* example three characters are never shown together
    `[VP; S-CK-01]`.
  - Unmotivated violation: the audience cannot say where characters are when it matters.
- **Legitimate exceptions.** Withholding geography for disorientation (horror, subjective states). "Creative
  geography": Kuleshov and Pudovkin joined shots from different locations into one apparent space with matched exits and
  entrances `[VP; S-CK-01]`. Ozu's intermediate "empty" shots are *not* conventional establishing shots `[VP; S-CK-33]`.
- **Intentional departure.** Declared per scene ("geography withheld until beat N"). Still required: geography that a
  later beat depends on is delivered before that beat, and withheld space stays consistent when finally shown.
- **Violation signatures.**
  - A run of tight long-lens singles against a blank background: the viewer no longer knows where the scene is
    `[P1:15 RM-C7]`.
  - Views through doors or windows that show the wrong adjoining space `[P1:EXP OS-18]`; an approved master view whose
    other angles contradict it `[P1:EXP OS-03]`.
  - Off-screen continuity confused with on-screen visibility: "where everyone is" turned into "everyone must be seen",
    forcing crowded frames `[P1:EXP OS-05]`; or the reverse, people on their marks missing from frames that show
    their place `[P1:15 RM-CS1]`.
  - **[AI]** Separately generated establishing and close shots disagree: the window is on a different wall, furniture
    differs, the exterior does not match the interior. Reverse angles generated from text put fixed set pieces on the
    wrong side `[P1:EXP OS-12]`.
- **Checks.**
  - `CK-10.D1` With a set model: every fixed feature visible in a shot (openings, large furniture, views through
    openings) projects where the model puts it; reverse and new angles derive from geometry, not text
    `[P1:EXP OS-12, OS-18]`.
  - `CK-10.D2` Presence vs frustum: every person whose mark lies inside the camera frustum and unoccluded appears in
    the shot spec, and nobody outside it is required to be seen (ledger itself: CK-20/CK-22) `[P1:15 RM-CS1]`.
  - `CK-10.M1` Layout matching of environment features across shots of the same space.
  - `CK-10.E1` In the sequence: is geography legible at each position-dependent beat? `[P1:15 RM-C7]`
  - `CK-10.J1` Is withholding geography intended?
- **Evidence.** Grade P + T. Sources: S-CK-28, -01, -33. Production: `[P1:15 RM-C7, RM-CS1]`,
  `[P1:EXP OS-03, OS-05, OS-12, OS-18]`.
