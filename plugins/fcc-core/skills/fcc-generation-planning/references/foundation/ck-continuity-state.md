---
id: ck-continuity-state
title: Continuity of space, time, action and state
version: 0.1.0
concepts: [CK-20, CK-21, CK-22, CK-23, CK-24]
---
# Continuity of space, time, action and state

**Contents:** CK-20 Spatial and temporal continuity · CK-21 Match on action · CK-22 Prop, costume, make-up and set continuity · CK-23 Light continuity and time of day · CK-24 Performance continuity

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

**Shared rules.** Rank findings by salience to attention and story, not by uniform pixel consistency: viewers miss
large changes across cuts, and breaks in *action* matter far more than breaks in space or time `[VP; S-CK-01,
S-CK-02, S-CK-05]`. `.M` checks flag; they gate only after calibration with positive and negative controls
`[P1:15 RM-G6, RQ-14]`. Upstream: CK-01, CK-12, CK-16, CK-25.

## CK-20 Spatial and temporal continuity
- **Principle.** The conventions that make space and time read as continuous across cuts, or as intelligibly
  discontinuous. Continuity editing matches direction, position and timing. Elliptical editing omits parts of an event.
  Cross-cutting links simultaneous actions `[VP; S-CK-28]`. Practice: change angle or size enough between cuts within a
  scene. The "30° rule" is the common calibration, and the jarring "jump" is explained by theorists as unintended
  apparent motion `[VP; S-CK-01 (footnote, citing Anderson; Hochberg & Brooks)]`. Signal time jumps with transitions,
  sound bridges or clear scene changes `[VP; S-CK-28]`.
- **Purpose.** The viewer follows the event without effort. Only the viewer's *minimal expectations* about what will
  be where must be satisfied, not a full spatial model `[VP; S-CK-01]`.
- **Applies when.** Cuts inside a scene meant to read as one continuous event; every time jump inside or between
  scenes; cross-cut lines of action.
- **Consequences.** Followed: cuts recede and attention stays on story. Violated: an unintended jump, an unclear
  "how much time passed?", an unreadable cross-cut.
- **Legitimate exceptions.** The expressive jump cut for inner state, ellipsis or energy (Nouvelle Vague, music video,
  Dogme; *Dancer in the Dark*; the party ellipsis in *Traffic*) `[VP; S-CK-28]`. Match-action into an *impossible*
  space (*Last Year at Marienbad*) for unreliable memory `[VP; S-CK-01]`.
- **Intentional departure.** A canon style rule ("jump cuts are this film's ellipsis grammar") or an approved per-cut
  decision. Still required: the viewer can tell which event happens and in what order, and the temporal relation of
  cross-cut lines stays readable.
- **Violation signatures.** Unintended jump cuts: shots solved one by one end up a few degrees apart at similar size
  `[P1:15 RM-ED1]`. A sequence repeats an earlier set-up with no new information `[P1:15 RM-ED2]`. **[AI]** Regenerating a shot from
  a near-identical prompt gives micro-differences: a jump-cut feel without intent. Time of day, weather and costume
  drift inside a "continuous" scene.
- **Checks.**
  - `CK-20.D1` Angle and size difference between consecutive shots of the same subject, from camera data. Below the
    heuristic it is a flag that needs editorial justification, never an automatic reject `[P1:15 RM-ED1]`.
  - `CK-20.M1` The same, estimated from pixels; near-duplicate set-ups within a sequence.
  - `CK-20.E1` Primary: in the cut, does space and time read as intended (continuous, elliptical, simultaneous)?
  - `CK-20.J1` Is a discontinuity intended and does it serve the scene?
- **Evidence.** T + P. S-CK-01, S-CK-05, S-CK-28; production `[P1:15 RM-ED1, RM-ED2]`.

## CK-21 Match on action
- **Principle.** Cutting during a movement, so the action begun in one shot is completed in the next from a different
  angle or size `[VP; S-CK-28]`. Practice: overlap the action in coverage so the editor can choose the cut point; cut
  during the fastest part of the movement `[AP; PK]`; match the action phase and screen direction `[VP; S-CK-01]`.
- **Purpose.** It hides the cut and keeps energy, and it conveys two movements at once: the one on screen and the one
  the viewer implies `[VP; S-CK-28]`. Match-action cuts are the hardest cuts to detect: about a third were missed in
  feature-film clips `[VP; S-CK-01, S-CK-02]`. Audio plays a large role in this `[PK; unlogged follow-up summaries of
  S-CK-02 (snippet)]`.
- **Applies when.** A continuous action or an object handoff spans a cut.
- **Consequences.** Followed: the cut is nearly invisible. Violated: the viewer notices the edit, not the action.
- **Legitimate exceptions.** Graphic or match cuts that join *different* spaces or times through matched motion, for
  transformation, memory or irony `[VP; S-CK-01, S-CK-28]`. A deliberately mismatched action to unsettle `[PK]`.
- **Intentional departure.** Declared per cut. Still required: the story beat completes, and screen direction holds
  (CK-16) unless that departure is declared too.
- **Violation signatures.** The action repeats (too much overlap) or skips frames. Hand positions mismatch. An object
  passed across a cut takes a physically implausible time between exit and entry `[P1:15 RM-O2]`, or its exit and
  entry sides are left to chance instead of being recorded in the shot record `[P1:15 RM-E6]`. **[AI]** Separately generated shots
  share no action timeline. Arm or prop positions at the out-point do not match the in-point. Motion speed differs.
  With no overlapping coverage, the motion phase cannot be chosen. Generated timing differs from the planned timing,
  so the edit must *measure* action onsets, not assume them `[P1:15 RM-ED4]`. Mitigation **[AI]**: generate the second
  shot conditioned on the first shot's last frames or pose.
- **Checks.**
  - `CK-21.D1` Overlap (handle) duration available in both source shots at the intended cut point.
  - `CK-21.D2` The object or actor exit side, entry side and exit-to-entry time are recorded and physically plausible.
  - `CK-21.M1` Pose continuity at the cut (keypoint distance after viewpoint normalisation).
  - `CK-21.M2` Motion-speed continuity across the cut.
  - `CK-21.E1` Does the cut feel continuous at speed?
- **Evidence.** T + P. S-CK-01, S-CK-02, S-CK-28; production `[P1:15 RM-O2, RM-E6, RM-ED4]`.

## CK-22 Prop, costume, make-up and set continuity
- **Principle.** Consistent physical state of objects, wardrobe, hair, make-up, wounds and set dressing across shots
  and takes within the story's continuous time. The script supervisor and the departments track it with continuity
  logs and photos per set-up, matching takes and matching master to coverage `[PK; S-CK-67 IDENTIFIED]`.
- **Purpose.** It maintains the illusion and avoids distraction. Changes of state (a glass emptying, a wound
  worsening) also carry story time and story progress.
- **Applies when.** Within continuous story time, weighted by salience `[AR]`: centre of interest, story-relevant
  objects, identity cues, text. Viewers miss many changes, even to attended actors across cuts `[VP; S-CK-01
  describing S-CK-23]`; a wall disappears behind a telephone in a cheat cut in *Meet Me in St. Louis* `[VP; S-CK-28]`.
- **Consequences.** A salient error breaks belief or plants a false clue. A non-salient one usually costs nothing,
  and over-enforcing it costs performance and budget.
- **Legitimate exceptions.** Deliberate discontinuity that signals unreality or memory `[VP; S-CK-01]`. Editors
  routinely accept minor mismatches for a better performance. This is the Rule-of-Six ordering, in which 3D continuity
  ranks last. The ordering is a heuristic and its percentages are not literal `[VP; S-CK-30]`.
- **Intentional departure.** An approved decision naming the mismatch accepted (for example, a take chosen for
  performance). Still required: identity cues, story-relevant object states and readable text stay correct.
- **Violation signatures.**
  - *Presence is not visibility.* "Where everyone is" (state ledger) and "who must be seen" (shot requirement) are
    different records. If they are merged, people whose marks are in the shot's field vanish from frame, or people who
    should be implied or heard off-screen get forced into frame `[P1:15 RM-CS1, RQ-25]`.
  - A recurring prop changes identity between shots because it has no approved reference `[P1:15 RM-CS3]`. A small
    prop comes out at the wrong scale because its reference carries no scale `[P1:15 RM-H4]`.
  - The start state already shows the shot's event as done `[P1:15 RM-CS2]`.
  - Set dressing configured separately drifts from the script's state `[P1:15 RM-CS4]`. Practical states (lit, open,
    on) are undefined per shot `[P1:15 RM-CS5]`. An attention or hazard prop appears where it is not scripted
    `[P1:15 RM-O3]`. A hand operates an object it is not touching `[P1:15 RM-O1]`.
  - No end-of-scene or end-of-segment state is handed over to the next `[P1:15 RM-CS6]`.
  - **[AI]** Logos and text garble or change. Jewellery, buttons and tattoos appear and disappear. Hand-held props
    change shape. Food or drink state resets. Costume colour shifts with regeneration. "Subject consistency" is a
    standard benchmark dimension, which shows the problem is pervasive `[VP-s; S-CK-27]`. A face-only identity check
    passes two visibly different people, so identity must cover the whole person (age, build, costume, face)
    `[P1:15 RQ-27]`.
- **Checks.**
  - `CK-22.D1` State-ledger completeness per shot: presence, position, in-view flag, held items, prop and practical
    states at start and end. The ledger is derived from the script, not set separately `[P1:15 RQ-07]`.
  - `CK-22.D2` Reference-image similarity thresholds for designated hero items.
  - `CK-22.M1` Object tracking and attribute comparison across shots against the continuity bible, including
    whole-person identity.
  - `CK-22.E1` Is the mismatch visible at the cut, in an attended region?
  - `CK-22.J1` Salience weighting and acceptability (accept for performance, or fix).
- **Evidence.** T (perception) + P. S-CK-01, S-CK-23, S-CK-27, S-CK-28, S-CK-30, S-CK-67; production
  `[P1:15 RM-CS1–CS6, RM-O1, RM-O3, RM-H4, RQ-25, RQ-27]`.
  - Gap: script-supervision manuals (S-CK-67) are IDENTIFIED, not inspected.

## CK-23 Light continuity and time of day
- **Principle.** Consistent key direction, quality, colour temperature, contrast and ambient level across the shots of
  a scene, and a time-of-day progression across scenes. Practice: keep the motivated source's direction consistent
  *relative to the set*, not to the camera. On a reverse the source "moves" in camera-relative terms (CK-34). On
  *Barry Lyndon*, the lights simulating window daylight were rigged on movable rostrums so that reverse angles showing
  the outside could be accommodated. Windows were gelled and ND'd to balance against exterior brightness
  `[VP; S-CK-29]`.
- **Purpose.** Light says *when* and *where*; changes in light are story events (dusk, a storm). Matched light keeps a
  scene in one moment `[PK]`.
- **Applies when.** All coverage of one scene moment; scene-to-scene when story time advances.
- **Consequences.** An unmotivated shift reads as a time jump (CK-20) or an error; shot and reverse feel like two
  moments.
- **Legitimate exceptions.** Expressionist lighting changes within a scene for a psychological shift. A "cheated" key
  in close-ups for beauty `[PK]`.
- **Intentional departure.** A canon lighting rule or an approved cheat. Still required: the scene's time of day and
  source logic stay readable, and the cheat is not visible at the cut.
- **Violation signatures.** **[AI]** The key flips sides between shot and reverse. Shadows point in inconsistent
  directions within a frame. Golden-hour light in one shot, noon in the next. Practical lamps on but not illuminating.
  The sky through windows does not match the time of day. Small exposure or colour differences are recoverable in the
  grade. Sending them to regeneration instead wastes budget `[P1:15 RM-M4]` (CK-36).
- **Checks.**
  - `CK-23.D1` White-balance and exposure metadata in camera workflows; scene time-of-day tags equal within a
    continuous scene.
  - `CK-23.M1` Light-direction estimation (face shading, cast-shadow vectors) against the scene's declared sources.
  - `CK-23.M2` Colour-temperature estimation across the shots of a scene.
  - `CK-23.E1` Is a difference visible at the cut?
  - `CK-23.J1` Is it an acceptable cheat?
- **Evidence.** P. S-CK-29, S-CK-44; production `[P1:15 RM-M4]`.

## CK-24 Performance continuity
- **Principle.** Consistency across takes and set-ups of an actor's physical business (hand, prop, head position, the
  timing of moves on lines), emotional level and vocal level, so that coverage can be intercut `[PK; S-CK-53, S-CK-67
  IDENTIFIED]`. Practice: the script supervisor notes business on specific words. Actors repeat physical business while
  keeping the emotional life fresh `[PK]`.
- **Purpose.** Editors can pick the best moment from any angle without visible jumps; the emotional trajectory stays
  continuous.
- **Applies when.** Coverage of the same dramatic moment is meant to be intercut.
- **Consequences.** Followed: free choice in the cut. Violated: the best take is unusable, or the scene resets
  emotionally at each cut.
- **Legitimate exceptions.** Editors put emotional truth ahead of physical match. Murch ranks emotion first and 3D
  continuity last `[VP; S-CK-30]`. Some directors deliberately vary takes and accept physical mismatch `[PK]`.
- **Intentional departure.** An approved performance choice that accepts a physical mismatch. Still required: the
  emotional arc across the cut is continuous, or its jump is the point.
- **Violation signatures.** An emotional level jumps between angles (tears in the wide, dry in the close-up). A
  reaction or move is not timed to its trigger: it lands before the line or after the cut `[P1:15 RM-P3]`. Speech
  starts late, drops a word or shortens after a big body move `[P1:15 RM-S1]`. One offset assumed for a multi-line clip
  misaligns individual lines `[P1:15 RM-S2]`. A sync fix on one line silently moves others `[P1:15 RM-ED5]`. Keep acting,
  identity-drift, geometry and lip-sync failures as separate classes `[P1:EXP EXP-09-03]`. **[AI]** Each shot's performance is generated independently, so emotional intensity,
  breathing state, sweat and tear state, and posture reset at every cut. Lip-sync and voice energy do not match the
  face.
- **Checks.**
  - `CK-24.M1` Pose and expression trajectory comparison at cut boundaries (descriptive FACS AUs, CK-32).
  - `CK-24.M2` Audio-visual sync per line: transcript match, envelope correlation, measured lag. Low-confidence
    measurements leave items in place `[P1:15 RM-S1, RM-S2, RQ-15]`. A sync metric can reject; visual acceptance decides (the
    highest sync score once belonged to the visually rejected variant) `[P1:15 X-02]`.
  - `CK-24.E1` Is the emotional arc continuous across the cut?
  - `CK-24.J1` Is the performance truthful?
- **Evidence.** P. S-CK-30, S-CK-53, S-CK-67; production `[P1:15 RM-P3, RM-S1, RM-S2, RM-ED5, X-02]`.
