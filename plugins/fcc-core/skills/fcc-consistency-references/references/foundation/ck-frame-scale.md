---
id: ck-frame-scale
title: Frame, shot scale and character scale
version: 0.1.0
concepts: [CK-11, CK-12, CK-13]
---
# Frame, shot scale and character scale

**Contents:** CK-11 Shot composition · CK-12 Shot sizes and camera angles · CK-13 Scale and height relationships between characters

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

**Shared rules for this cluster.** Layer L3 (image formation); upstream CK-01 and CK-14 (CK-14 → CK-12 → CK-13).
Shot size, framing and camera angle are *computed* from camera, lens and positions with the formulas F1–F6 of
ck-optics-perspective; a mismatch between the computed value and a label is a finding, not a style choice
`[P1:15 RM-C2, RQ-05]`. Shot-scale names are defined in the production's shot-scale table (frame height per size,
relative to the figure), because scale is relative to the other shots of the same film `[VP; S-CK-28]`. Missing
inputs → UNKNOWN, never PASS `[P1:15 RQ-02]`. Check definitions are `[AR]`/`[AI]` proposals unless a source is given.

## CK-11 Shot composition
- **Principle.** The arrangement of visual elements within the frame (position, balance, lines, depth planes,
  negative space, headroom and lead room, foreground framing) in relation to the aspect ratio `[VP; S-CK-28]`.
- **Purpose.** It guides attention (CK-01) and expresses relationships: off-centre isolation, frames within frames,
  the aspect ratio changing the sense of space; graphic matches across cuts create links or metaphors `[VP; S-CK-28]`.
- **Applies when.** Every frame, over the whole duration of the shot, not only its first frame.
- **Consequences.** Followed: lead room in the direction of gaze or motion, anticipating the off-screen target
  `[AP; PK]`; eyes typically in the upper part of the frame for singles `[AP; PK]`; matched framing for paired singles
  in dialogue `[AP; PK]`; centres of interest co-located across cuts `[VP; S-CK-01 citing Block]`. Unmotivated
  violation: the eye is pulled to tangents, cut-off limbs at joints or an accidentally centred irrelevant object; the
  required content is not legible.
- **Legitimate exceptions.** "Short-siding" (no lead room) to express confinement or threat `[AP; PK]`. Frontality and
  symmetrical centring as a stylistic signature (Argento's portrait-like frontality, documented by Yale)
  `[VP; S-CK-28]`.
- **Intentional departure.** A canon framing rule (centred frontality, short-siding for a character). Still required:
  the shot's required content is visible (`.D2` never becomes information).
- **Violation signatures.**
  - Camera placed where it physically cannot see the required content (walls, doors, other people, small props in
    the way) `[P1:15 RM-C1]`; framing judged at one instant, so the subject leaves the frame edge or the top of the head
    exits at a later key moment `[P1:15 RM-C5]`, `[P1:EXP EXP-04-04]`.
  - Thirds-placement treated as a rule: `[OQ]` no inspected evidence that it improves viewer response in film.
  - **[AI]** Default centred subject with a shallow-DoF "portrait" look; inconsistent headroom between matching
    singles; reframing on regeneration moves a character's screen position across a cut (breaks CK-16/18).
- **Checks.**
  - `CK-11.D1` From metadata or projection: subject position in frame, headroom ratio, lead-room side vs gaze or
    motion vector, aspect ratio. Values are information unless a canon rule sets them.
  - `CK-11.D2` Required-content visibility: every element the shot record requires (faces, hands, props) projects
    inside the frame and unoccluded (props count as occluders) at every key moment of the shot (F6 projection test)
    `[P1:15 RM-C1, RM-C5]`.
  - `CK-11.M1` Subject detection and position from pixels vs the record.
  - `CK-11.E1` Centre of interest across the cut (→ CK-01.M2).
  - `CK-11.J1` Expressive intent of the composition.
- **Evidence.** Grade H/P (+T for attention). Sources: S-CK-28, -01, -43. Production: `[P1:15 RM-C1, RM-C5]`,
  `[P1:EXP EXP-04-04]`.

## CK-12 Shot sizes and camera angles
- **Principle.** Shot scale runs from extreme long to extreme close-up, defined relative to the human figure and to the
  other shots of the film. Angle: high, low or level; camera height; canted ("Dutch") framing `[VP; S-CK-28]`.
- **Purpose.** Scale controls intimacy vs context (*Citizen Kane* tracks Kane's power through his changing figure
  scale); angle is often used for power and vulnerability (Yale's *Color of Paradise*: a low-angle father, high-angle
  dependants) `[VP; S-CK-28]`.
- **Applies when.** Every shot; progression rules apply inside a scene.
- **Consequences.** Followed: progress from wider to closer as emotional intensity rises `[AP; PK]`; save the closest
  sizes for the most important moments `[AP; PK; S-CK-61 IDENTIFIED]`; match sizes for paired singles `[AP; PK]`.
  Unmotivated violation: scale jumps with no reason; close-ups so frequent they lose force (Bordwell's "intensified
  continuity" notes the trend toward closer singles `[VP-s; S-CK-35]`); an emotional turn played in a size where the
  face cannot read.
- **Legitimate exceptions.** **Angle meanings are not fixed**: the same high angle can signify God watching over the
  characters rather than their weakness `[VP; S-CK-28]`. Ozu's consistently low camera is a system, not a power
  statement; one account says it kept the camera from adopting a human viewpoint `[VP; S-CK-33]`. Canted framing has
  become a genre and music-video convention `[VP; S-CK-28]`.
- **Intentional departure.** A canon camera system (fixed height, fixed size range) or per-shot decision. Still
  required: the computed size matches what the record claims (`.D1`), and an unusual height or angle states its
  motivation.
- **Violation signatures.**
  - Shot size named by label but not computed: the lens and distance actually give a wide shot where the plan says
    medium `[P1:15 RM-C2]`.
  - Unusual heights or angles introduced only for variety `[P1:15 RM-C6]`.
  - Emotion carried by a face too small to read; in wide shots emotion must be staged as body action `[P1:15 RM-P2]`;
    identity-critical shots with very small faces lose identity in generation `[P1:EXP OS-16]` (threshold
    provider-specific `[HY]`).
  - **[AI]** Prompted shot sizes are not honoured (a "medium shot" comes out as a medium close-up); angle and size
    drift between takes of the "same" setup; default eye-level medium shots.
- **Checks.**
  - `CK-12.D1` Computed shot size: frame height at the subject distance (CK-14.D2, F2) classified with the production's
    shot-scale table and compared with the label.
  - `CK-12.D2` Computed angle: camera pitch and roll from metadata, and vertical angle to the subject's eyes (F6),
    compared with the declared angle (high, low, level, canted).
  - `CK-12.D3` Any height, angle or lens outside the production's default band carries a stated motivation
    `[P1:15 RM-C6]`.
  - `CK-12.M1` Shot-scale classification from face and body proportion; tilt and roll estimation from pixels.
  - `CK-12.E1` Scale progression across the scene in the cut.
  - `CK-12.J1` Appropriateness of size and angle to the beat.
- **Evidence.** Grade H/P. Sources: S-CK-28, -33, -35, -40, -61. Production: `[P1:15 RM-C2, RM-C6, RM-P2]`,
  `[P1:EXP OS-16]`.

## CK-13 Scale and height relationships between characters
- **Principle.** The relative apparent size and eye level of characters within the frame and across cuts.
- **Purpose.** It expresses status, dominance, childhood and vulnerability, and carries *continuity of identity*: the
  audience learns how big each person is.
- **Applies when.** Any scene with characters of different heights or poses (seated, kneeling, a child); any
  shot/reverse between them.
- **Consequences.** Followed: relative heights stay consistent across cuts; in singles, camera height is set relative
  to each character's eyeline to express the relationship (looking down at the child) `[AP; PK]`. Unmotivated
  violation: the viewer misreads who is taller or who dominates; a child reads as an adult.
- **Legitimate exceptions.** Productions cheat heights, e.g. with risers; Yale documents cheat cuts used "to disguise
  leading men's shorter stature" `[VP; S-CK-28]`. Deliberate scale distortion for fantasy (forced perspective),
  subjective states or comedy `[PK]`.
- **Intentional departure.** Canon records the cheat or distortion (which shots, which ratio). Still required: the
  cheat is consistent across the scene, and eyelines (CK-18) follow the *story* heights.
- **Violation signatures.**
  - An adult-height camera on a kneeling or seated person or a child, producing a steep unmotivated top-down view or
    only the top of the head in frame `[P1:15 RM-C4, RM-H3]`.
  - Pose heights derived from one crude ratio (seated = fixed fraction of standing) instead of anthropometry plus
    furniture `[P1:15 RM-H2]`.
  - Relational height wording written by hand ("reaches her waist") that contradicts the canon numbers
    `[P1:15 RM-H5]`; props whose scale is set by a reference image alone `[P1:15 RM-H4]`.
  - **[AI]** Height ratios change between shots; generators normalise figure sizes, so a child comes out near adult
    height `[P1:15 RM-H1]`; eyelines in shot/reverse imply the wrong height relationship; crowd scale inconsistent with
    the set.
- **Checks.**
  - `CK-13.D1` Camera height vs canon eye height for the subject's pose (standing, seated, kneeling); vertical angle
    computed (F6). A high or low angle without a stated motivation is a finding `[P1:15 RM-C4]`.
  - `CK-13.D2` Relational wording (who reaches whose shoulder) and the expected on-screen head-top gap between
    characters are computed from canon heights and the camera model, never hand-written `[P1:15 RM-H1, RM-H5, RQ-08]`.
    Pose-height functions have regression tests for different statures `[P1:15 RM-H2]`.
  - `CK-13.M1` Measured relative head heights (and prop size relative to hand or body) in frame vs the `.D2`
    expectation.
  - `CK-13.E1` Consistency of relative scale across cuts.
  - `CK-13.J1` Is a scale distortion intended?
- **Evidence.** Grade P. Source: S-CK-28. Production: `[P1:15 RM-C4, RM-H1–H5, RQ-08]`. Adult standing and
  seated eye-height ratios: an anthropometric survey inspected in Phase 3 (S-P3-casting-01, see fcc-casting-identity
  sources). Gap: no age-by-age child proportions; canon must supply them.
