---
id: ck-human-behaviour
title: Performance and human behaviour
version: 0.1.0
concepts: [CK-31, CK-32, CK-33]
---
# Performance and human behaviour

**Contents:** CK-31 Natural human behaviour · CK-32 Facial expression and micro-expressions · CK-33 Body language and proxemics

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

> **Prohibition (binding for every reviewer and generator).** Never score acting against prototype emotion faces, and
> never use facial-emotion classifiers (FER) as a quality metric for performance. The canonical faces show weak
> reliability, lack specificity, and vary by culture, person and situation. They are best seen as Western
> stereotypes, and a smile does not license inferring happiness `[VP; S-CK-14]`. Micro-expressions are rare (about 2%
> of frame-coded expressions) and not diagnostic of deception `[VP; S-CK-15, S-CK-16]`. A classifier output may only
> *flag* an over-expressed stereotype for human review (for example: "this face scores 0.99 'happy' in a grief scene,
> check it"). What an expression *means* is never machine-decidable from the face alone `[AR, from S-CK-14]`.

Behaviour was the dominant rejection class in one documented AI production: gaze, expression, action, extra or
missing people, prop handling. The fixes that worked moved the problem *before* generation. They named gaze targets,
specified mechanics instead of adjectives, and re-covered with single compositions `[P1:15 §4.1]`. Upstream: CK-09,
CK-40.

## CK-31 Natural human behaviour
- **Principle.** Credible, specific behaviour on screen. It covers the timing and economy of movement; breathing,
  blinking and gaze aversion; micro-adjustments and interaction with objects and environment; listening and
  overlapping speech; and behaviour shaped by objectives rather than displayed emotion `[PK; S-CK-53 IDENTIFIED]`.
  Practice: directors work on actions, objectives and given circumstances, not results ("play the action, not the
  emotion"), so behaviour emerges organically `[PK; S-CK-53]`. Real props and physical tasks anchor behaviour `[PK]`.
- **Purpose.** Credibility lets the audience invest. Implausible behaviour breaks immersion faster than technical
  flaws. Mori hypothesised that movement *amplifies* eeriness in near-human figures: a near-human that moves wrongly
  falls deeper into the "uncanny valley" `[VP (as hypothesis); S-CK-24]`.
- **Findings.** Ordinary emotional behaviour is often *not* facial. In a study reviewed by Barrett et al., children in
  anger situations raised their voices or whined far more often than they scowled (scowls ~16% of the time), and
  Olympic medallists smiled mainly when facing an audience `[VP; S-CK-14]`. Expression is social and contextual, not a
  readout. Deceivers tend toward *reduced* movement ("rigidity") rather than leakage `[VP; S-CK-15]`, which is useful
  for playing concealment.
- **Applies when.** Any naturalistic register. The register itself is a per-project tone parameter
  `[P1:15 RM-P5, §8]`.
- **Consequences.** Followed: the audience believes the people and reads subtext. Violated: the viewer watches the
  rendering, not the character.
- **Legitimate exceptions.** Stylised performance traditions are legitimate choices, not failures of naturalism:
  melodrama, kabuki-influenced styles, typage, deadpan, slapstick `[VP; S-CK-28]`.
- **Intentional departure.** A canon performance-register rule. Still required: the behaviour is consistent with the
  declared style and motivated by the character's objective inside it.
- **Violation signatures.** Performance specified with emotion adjectives instead of observable action, so the result
  is generic `[P1:15 RM-P1]`. Identity references doubling as pose references, so figures stand frontal "as for a
  passport" `[P1:15 RM-P4]`. A beat improvised away, or a tone mismatch (comic business in a drama) `[P1:15 RM-P5]`.
  A hand operating an object it does not touch `[P1:15 RM-O1]`. **[AI]** Generated humans show a constant low-level
  idle sway; blinking that is too regular or absent; gaze locked to the lens; smiles held too long; hands that fidget
  without purpose; objects handled without weight; speech without breath; everyone moving at the same tempo; crowd
  members repeating motions. Synthetic dialogue scenes lack overlapping speech and listening behaviour.
- **Checks.**
  - `CK-31.D1` The performance spec is observable: objective, trigger, action (face, body, hand, from/to), and timing
    inside the shot length, with tone stated `[P1:15 RQ-09]`.
  - `CK-31.M1` Blink-rate and gaze statistics, motion-energy profiles, crowd-repetition detection. These only *flag*.
    Natural ranges are context-dependent `[AR]`.
  - `CK-31.J1` Primary: is the behaviour credible and specific for this person in this situation?
- **Evidence.** H/P + T (expression science). S-CK-14, S-CK-15, S-CK-24, S-CK-28, S-CK-53; production
  `[P1:15 RM-P1, RM-P4, RM-P5, RM-O1, §4.1]`.
  - Gap: screen-acting pedagogy texts not accessed (05 §7).

## CK-32 Facial expression and micro-expressions
- **Principle.** Facial movement can be *described* objectively with FACS Action Units (anatomically based components)
  `[VP-s; S-CK-17; AU table seen in S-CK-14]`. "Micro-expressions" are very brief (≈1/25–1/5 s) involuntary
  expressions said to reveal concealed emotion `[VP; S-CK-16]`. Practice: screen acting favours smaller, specific,
  internally motivated expression in close-up, with the scale of performance matched to shot size `[PK; S-CK-53]`.
  Avoid "indicating", that is, showing the emotion label `[PK]`.
- **State of the science.** The basic-emotion view (Ekman tradition) holds that a small set of universal emotions has
  characteristic facial signals, modulated by display rules `[PK; S-CK-68 IDENTIFIED]`. The constructionist review
  (Barrett et al. 2019) finds that people smile, frown and scowl in the hypothesised situations more than chance. But
  reliability is weak and specificity is lacking, and the same configuration expresses different states. Media,
  movies included, help teach the canonical faces `[VP; S-CK-14]`. Basic-emotion researchers contest this review
  `[PK]`, but its core point, heavy context dependence, is not seriously disputed `[HY]`. In 697 frame-coded
  expressions, microexpressions occurred in about 2%, from about 22% of participants, and only in the upper *or* lower
  face. Untrained observers detected deception only slightly above chance `[VP; S-CK-16]`. Burgoon argues
  microexpressions are too rare and non-specific to be a valid deception cue `[VP; S-CK-15]`.
- **Purpose.** Faces are a primary channel, but *audiences read faces through context*: the preceding shot, the music,
  the situation (CK-28, CK-39) `[VP; S-CK-13, S-CK-14]`. Restraint lets context do the work. Neutral faces take on
  context most strongly `[VP; S-CK-13]`.
- **Applies when.** Close and medium shots where the face can carry the beat. In wide shots, stage the emotion as a
  body action, and give emotional turns a readable face size `[P1:15 RM-P2]`.
- **Consequences.** Followed: specific, readable faces that context completes. Violated: indicated stereotypes that
  read as false, or emotion assigned to a face too small to carry it.
- **Legitimate exceptions.** Broad expression in comedy, melodrama, animation, silent-era styles and musicals, where
  exaggerated faces are a *code* the audience shares `[PK; S-CK-28 (acting traditions)]`.
- **Intentional departure.** A canon register rule (for example, "broad, silent-era faces"). Still required: the
  prohibition above. A declared broad style is judged by experts within that style, not by a classifier.
- **Violation signatures.** Faces defaulting to smiles regardless of the scene `[P1:15 RM-P1]`. An emotion word
  ignored on a small face `[P1:15 RM-P2]`. **[AI]** Prompting an emotion word produces the stereotype configuration
  (wide smile, furrowed brow), often at maximal intensity. Prompt the situation, the objective and the physical action
  instead. Do not "add micro-expressions for realism": their prevalence and diagnosticity are weakly supported
  `[VP; S-CK-15, S-CK-16]`. Generated faces are rarely neutral enough for context editing (CK-28).
- **Checks.**
  - `CK-32.M1` FACS AU intensity and temporal profiles. Use them only descriptively: expression continuity at cuts
    (CK-24), asymmetry or artefacts, and whether a "neutral" face is neutral enough for context editing.
  - `CK-32.M2` Stereotype flag: a classifier label strongly at odds with the scene's stated situation is routed to
    `CK-32.J1`. It never yields a score.
  - `CK-32.J1` What the expression means in context, judged by a human or an expert reviewer.
  - `CK-32.E1` Does the face read as intended with its adjacent shots and sound?
- **Evidence.** C (contested), with the strongest evidence *against* simple face-to-emotion inference. S-CK-13,
  S-CK-14, S-CK-15, S-CK-16, S-CK-17, S-CK-68; production `[P1:15 RM-P1, RM-P2]`.
  - Gap: Ekman-side responses to Barrett et al. 2019 not inspected (05 §9).

## CK-33 Body language and proxemics
- **Principle.** Posture, gesture, orientation, touch and *interpersonal distance* as communicative behaviour. Hall's
  proxemics distinguishes intimate, personal, social and public distance zones. They were derived from observation and
  interview, and they are culture-specific `[PK; S-CK-19 (IDENTIFIED); unlogged secondary text (snippet)]`. A
  42-country survey (n≈8,900) found the ordering intimate < personal < social everywhere, averaging roughly 32 / 92 /
  135 cm. Magnitudes varied by country, age, gender and climate `[VP-s; S-CK-18]`. Gesture meanings are
  culture-specific `[PK]`.
- **Purpose.** Distance and orientation *are* relationship. Approach and withdrawal in blocking (CK-09) make status and
  intimacy shifts legible. A culturally wrong distance reads as aggression, coldness or intimacy the scene did not
  intend `[PK]`.
- **Applies when.** Two or more people share the frame or the space. Practice: stage distance and orientation from
  the relationship and objective, adjusted for the characters' culture and setting. Camera distance often mirrors
  interpersonal distance `[AP; PK]`.
- **Consequences.** Followed: relationships read without dialogue. Violated: unintended subtext, or physically
  impossible staging.
- **Legitimate exceptions.** Violating a character's proxemic expectation is a dramatic event: menace, seduction,
  comedy. Theatrical cheating: actors stand closer or more open to camera than in life, and it reads as natural
  `[PK]`.
- **Intentional departure.** A blocking decision or an approved cheat. Still required: bodies do not interpenetrate,
  and the culture's norms are respected unless the violation is the point (CK-40).
- **Violation signatures.** Bodies passing through each other or through furniture, so blocking must be checked as
  bodies over time `[P1:15 RM-B2]`. Principals overlapping on one screen line `[P1:15 RM-B4]`. Interactions out of
  physical reach `[P1:15 RM-B3]`. **[AI]** Characters interpenetrate or stand at implausible distances. Conversation
  partners are not oriented to each other. Crowds at uniform spacing. Extra or doubled people in multi-person frames
  `[P1:15 RM-G1]` (a provider limit, not a craft rule). Gestures from the wrong culture or period. Touch rendered
  without contact physics.
- **Checks.**
  - `CK-33.D1` Distances, orientation and collisions against layout metadata over the whole shot.
  - `CK-33.M1` Pose and depth estimation of interpersonal distance and orientation; head count against the shot's
    presence record (CK-22).
  - `CK-33.J1` Cultural and relational appropriateness. It needs cultural expertise (CK-40).
- **Evidence.** T (distance norms; moderate) + H. S-CK-18, S-CK-19; production `[P1:15 RM-B2, RM-B3, RM-B4, RM-G1]`.
