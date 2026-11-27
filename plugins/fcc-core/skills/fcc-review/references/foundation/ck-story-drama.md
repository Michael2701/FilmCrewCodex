---
id: ck-story-drama
title: Story and drama
version: 0.1.0
concepts: [CK-03, CK-04, CK-05, CK-06]
---
# Story and drama

**Contents:** CK-03 Visual storytelling · CK-04 Dramatic structure · CK-05 Character development · CK-06 Subtext

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

**Shared rules for this cluster.** This is layer L1 (story intent). Almost everything here is **J** or **E**: a
deterministic check can only confirm that the story data exists and is linked, never that it works. Craft manuals are
IDENTIFIED, not inspected, so most craft claims are `[PK]`. A check whose inputs are missing returns UNKNOWN, never
PASS `[P1:15 RQ-02]`; missing directing is a question to its owner, never a plausible guess `[P1:15 RM-D4]`.

## CK-03 Visual storytelling
- **Principle.** Story information and emotion carried by image, action and sound rather than dialogue: framing
  selects what matters, placement and scale express relationships, décor and costume externalise character, cutting
  creates inference `[AP; S-CK-28]`.
- **Purpose.** The audience *infers* meaning, which engages them more than being told `[PK]`. Inference is what the
  Kuleshov and matched-exit demonstrations exploit `[VP; S-CK-01, S-CK-13]`.
- **Applies when.** Any beat that can be given a visible correlate; especially in forms where dialogue is sparse.
- **Consequences.** Followed ("show, don't tell"): each beat has a visible correlate (an action, an object, a spatial
  change) and reads without dialogue `[AP; PK; S-CK-45, S-CK-51 IDENTIFIED]`. Yale documents an off-centre framing
  expressing a character's failure to find a place, and décor contrast expressing social difference `[VP; S-CK-28]`.
  Unmotivated violation: beats that exist only in speech or voice-over; images that are decorative but carry no story.
- **Legitimate exceptions.** Dialogue-driven forms (screwball, Rohmer-style talk) carry story in speech `[PK]`.
  Over-explicit visual symbolism can be as heavy-handed as exposition `[PK]`.
- **Intentional departure.** A canon style rule ("talk-driven; the image observes"). Still required: each scene's
  turn (CK-04) is legible, by speech if not by image.
- **Violation signatures.**
  - Beats only in dialogue; shots that serve no beat; consecutive shots that carry the same beat with the same image
    `[P1:15 RM-ED2]`.
  - Coverage or camera variety added without narrative purpose (a viewpoint chosen only to differ from its neighbours)
    `[P1:15 RM-C6]`, `[P1:EXP EXP-05-05]`.
  - **[AI]** "Cinematic-looking" frames with no beat function: generic establishing beauty shots, gratuitous slow
    push-ins. Prompts describe *looks*, not *story events*.
- **Checks.**
  - `CK-03.D1` Every beat in the beat sheet or shot list has a stated visible correlate (action, object, spatial
    change) or is marked as dialogue-carried by decision.
  - `CK-03.D2` Every shot record names the beat it serves. Shots serving no beat, and adjacent shots serving the same
    beat from a near-identical image, are flagged as information for the editor.
  - `CK-03.J1` Does the image carry the beat? (primary)
  - `CK-03.E1` What does the juxtaposition mean in the cut?
- **Evidence.** Grade H/P. Sources: S-CK-28, -45, -51, -01, -13. Production: `[P1:15 RM-C6, RM-ED2]`,
  `[P1:EXP EXP-05-01, EXP-05-05]`.

## CK-04 Dramatic structure
- **Principle.** The causal and temporal organisation of story events into units (beats, scenes, sequences, acts) and
  turning points. Aristotle: plot as the "soul" of tragedy; unity of action; beginning-middle-end; reversal and
  recognition; events linked by probability or necessity; episodic plots as the weakest `[VP; S-CK-36]`.
- **Purpose.** It creates expectation, tension and payoff, and lets a long narrative be processed quickly
  `[VP; S-CK-08]`.
- **Applies when.** Causally driven narrative forms; any multi-scene work where the viewer must track why events follow.
- **Consequences.** Followed: each scene turns a value or changes a situation and causes the next `[PK; S-CK-47]`;
  act-level turning points fall at roughly predictable proportions of runtime `[VP (corpus norm); S-CK-08]`.
  Unmotivated violation: scenes that change nothing; unmotivated coincidence in the resolution.
- **Legitimate exceptions.** Art cinema, episodic, network and slow-cinema forms deliberately weaken causal chains.
  Ozu's films build spatial and temporal patterns "not motivated by" narrative cause and effect (Thompson & Bordwell)
  `[VP; S-CK-33]` `[VP-s; S-CK-34]`.
- **Intentional departure.** A canon form rule (episodic, pattern-driven). Still required: the declared organising
  principle (pattern, rhythm, character) is consistent. Template formulae (beat sheets) describe the norms of popular
  films; they are **not** quality criteria `[AR]`.
- **Violation signatures.**
  - Structure imposed as page-count or runtime targets.
  - A shot's start state already shows its own event as done (the shot depicts content, not a moment in a causal
    chain) `[P1:15 RM-CS2]`.
  - **[AI]** LLM-written stories over-fit to templates (a predictable midpoint, a moralising ending). Generated
    sequences of clips lack *causal* links: each shot is "a moment", not a consequence.
- **Checks.**
  - `CK-04.D1` Declared turning points exist in the outline and their runtime positions are computed. Proportions are
    reported against the corpus norm as information, never as a target.
  - `CK-04.D2` Every scene record states what changes in it and what it causes; every shot record separates its
    before-state from its event `[P1:15 RM-CS2, RQ-07]`.
  - `CK-04.J1` Does the scene turn?
  - `CK-04.E1` How does the structure pace in the cut (→ CK-30)?
- **Evidence.** Grade H (craft) + T (corpus). Popular films divide into four acts (setup, complication, development,
  climax), with optional prolog and epilog; shot duration, motion, luminance, music and conversation co-vary with this
  structure `[VP; S-CK-08]`. Manuals' acts, plot points, midpoint and want/need are
  `[PK; S-CK-47–S-CK-50, S-CK-63 IDENTIFIED]`. Sources: S-CK-36, -08, -33, -34, -47–-50, -63.

## CK-05 Character development
- **Principle.** How a character is defined (desire, obstacle, values, contradictions) and how they change, or
  conspicuously fail to change, through choices under pressure. Aristotle: character is revealed by what a person
  chooses or avoids; speech that reveals no choice does not express character `[VP; S-CK-36]`.
- **Purpose.** Audiences track goals and predict choices, which drives engagement `[PK]`. Nearly all protagonists are
  introduced in the setup `[VP-s; S-CK-08]`.
- **Applies when.** Any character the audience is asked to follow; identity continuity applies to every recurring
  person, including minor ones.
- **Consequences.** Followed: character revealed through action and choice, not adjectives; behaviour consistent with
  established traits unless the change is *dramatised*. Unmotivated violation: out-of-character actions for plot
  convenience; arcs announced in dialogue; the viewer no longer knows who is who.
- **Legitimate exceptions.** Flat or static characters in comedy, allegory and genre roles. Opacity (Bresson, Ozu) can
  be the point `[PK]`.
- **Intentional departure.** Canon declares a character as static, opaque or deliberately inconsistent (unreliable,
  doubled). Still required: visual identity stays stable unless the change is itself the story.
- **Violation signatures.**
  - Identity reduced to a face match: the same character reads as two different people (age, build, costume) although
    a face-similarity check passed `[P1:EXP OS-07]`; small or back-turned faces lose identity `[P1:EXP OS-16]`.
  - **[AI]** Identity drift between shots (face, age, build, costume). Behaviour that is "generic pleasant human"
    rather than specific. Characters who all speak in the same register.
- **Checks.**
  - `CK-05.D1` The character bible has the fields each scene needs (desire, state, wardrobe, identity reference); the
    scene's character state is recorded.
  - `CK-05.M1` Whole-person identity consistency (face, age, build, costume) across shots, scored with a margin over the
    next-closest character. It gates only after calibration with positive and negative controls; an uncalibrated check
    that warns on almost every take is noise `[P1:15 RM-G6, RQ-14]`.
  - `CK-05.J1` Psychological consistency and arc.
- **Evidence.** Grade H. Want vs need, arc and contradiction are `[PK; S-CK-47, S-CK-48, S-CK-50 IDENTIFIED]`. Sources:
  S-CK-36, -08, -47, -48, -50, -53. Production: `[P1:15 RM-G6]`, `[P1:EXP OS-07, OS-16]`.

## CK-06 Subtext
- **Principle.** Meaning (intention, feeling, conflict) present in a scene but not stated: the gap between what
  characters say or do and what they want or feel `[PK; S-CK-51, S-CK-53 IDENTIFIED]`.
- **Purpose.** The audience does the inferential work, which produces engagement, irony and tension `[PK]`. Kuleshov
  context effects are a perceptual cousin: viewers assign inner states from context `[VP; S-CK-13]`.
- **Applies when.** Naturalistic drama; any scene where characters have reasons not to say what they want.
- **Consequences.** Followed: write and play the *objective or action* (what the character is trying to do to the
  other), not the emotion; carry the unstated with staging, look, timing and pauses `[PK; S-CK-53]`. Unmotivated
  violation: "on-the-nose" dialogue that names feelings; actors indicating emotion.
- **Legitimate exceptions.** Melodrama, musicals, comedy and children's media often externalise inner states on
  purpose. Direct address and soliloquy are conventions in their own right `[PK]`.
- **Intentional departure.** Canon register rule ("characters say what they feel"). Still required: the register is
  consistent across characters and scenes, so it reads as style, not accident.
- **Violation signatures.**
  - Performance specified as emotion adjectives: the adjective either does not reach the image or comes out as a
    default expression; observable mechanics (brows, eyes, mouth, body action) carry it better `[P1:15 RM-P1]`.
  - **[AI]** LLM dialogue is strongly on-the-nose by default. Generated performances "display" the emotion named in
    the prompt (see CK-32).
- **Checks.**
  - `CK-06.D1` Text heuristic for explicit emotion naming in dialogue. A hit is a flag for the writer, not a verdict.
  - `CK-06.J1` Is the subtext present and playable? (primary)
  - `CK-06.E1` Does the subtext land in the reaction shot and the cut (→ CK-26)?
- **Evidence.** Grade H (craft tradition; little empirical work found). Sources: S-CK-51, -53, -13. Production:
  `[P1:15 RM-P1]`. Gap: `[OQ]` no inspected empirical study of subtext comprehension; no validated measure; expert
  panels are the only ground truth.
