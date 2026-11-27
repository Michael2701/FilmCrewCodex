---
id: ck-sound-music
title: Sound and music
version: 0.1.0
concepts: [CK-37, CK-38, CK-39]
---
# Sound and music

**Contents:** CK-37 Sound perspective · CK-38 Environmental sound and ambience · CK-39 Music as a dramatic instrument

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

**Shared rules for this cluster.** Sound is planned with picture, not after it: a cue sheet derived from script and
actions exists before the edit `[P1:15 RM-S3, RQ-16]`. Sound events are bound to the picture version they were
timed on, and a picture change invalidates dependent cues `[P1:15 RM-S4]`. Levels are judged against a reference
(masking, loudness), not by repeated ear rounds `[P1:15 RM-S3]`. After every render, compare the deliverable's audio
with the mix: a short dropout can appear in the render while the mix is intact `[P1:15 RQ-30]`. Dialogue sync is
CK-24. Upstream: CK-01, CK-28.

## CK-37 Sound perspective
- **Principle.** The sense of a sound's position and distance, built from volume, timbre, pitch, reverberation and
  stereo or spatial information. It typically matches the image's camera distance and the acoustic of the space
  `[VP; S-CK-28]`. Practice: classical Hollywood often *sacrificed* sound perspective for intelligibility, keeping
  dialogue close and clear in wide shots `[VP; S-CK-28]`. Dialogue is usually centred while music and atmospheres are
  spread; audiences accept this because they localise speech by the image `[VP; S-CK-31]`. "Worldizing" re-records
  sound in real spaces so it matches the on-screen acoustic `[VP; S-CK-31]`.
- **Purpose.** It places the audience in space and grounds the image, as when a voice muffles and clears while a
  character moves away and back (*The Magnificent Ambersons*) `[VP; S-CK-28]`. Perspective can also be *subjective*:
  what a character hears.
- **Applies when.** The scene wants space (distance, a room, offscreen sources), weighed against intelligibility.
- **Consequences.** Followed: picture and sound occupy one space. Violated: dry, close dialogue over a wide, reverb
  that contradicts the visible room, or offscreen sources from the wrong side.
- **Legitimate exceptions.** Intelligibility usually overrides literal perspective `[VP; S-CK-28]`. Subjective sound
  (internal diegetic sound, e.g. *The Stendhal Syndrome*) deliberately ignores physical perspective `[VP; S-CK-28]`.
- **Intentional departure.** A mix decision or canon rule (for example, "dialogue always close"). Still required: the
  dialogue stays intelligible, and offscreen sources keep screen direction (CK-16) unless declared.
- **Violation signatures.** Dialogue identical in a wide and a close-up *where the scene wants space*. A reverb
  mismatch with the visible room. Offscreen sources that do not match screen direction. **[AI]** Synthetic speech and
  generated dialogue are "studio-dry" and close-miked regardless of shot. Generated audio and video often come from
  separate generators with no shared spatial model.
- **Checks.**
  - `CK-37.D1` Pan position against on-screen or declared offscreen position.
  - `CK-37.M1` Level and direct-to-reverberant (DRR) or reverb estimates against shot scale and space type.
  - `CK-37.J1` Is the intelligibility-versus-perspective trade-off right for this scene?
- **Evidence.** P. S-CK-28, S-CK-31, S-CK-55, S-CK-56.
  - Gap: Chion and Sonnenschein (S-CK-56, S-CK-55) are IDENTIFIED, not inspected (05 §7).

## CK-38 Environmental sound and ambience
- **Principle.** Room tone, atmospheres and background effects that establish space, time, weather, offscreen life and
  continuity, including offscreen sound and sound bridges `[VP; S-CK-28]`. Practice: record room tone, build
  atmospheres in layers spread across the spectrum, and vary density with the story `[VP; S-CK-31]`. Murch's "law of
  two-and-a-half": beyond about two sources of the same kind, listeners hear a group, not individuals. About five
  layers are trackable if spread from "encoded" (speech) to "embodied" (music) `[VP; S-CK-31]`. This is a practitioner
  heuristic; as a perceptual law it is `[HY]`.
- **Purpose.** Ambience builds offscreen space and can deceive (an apparent live conversation that is a dubbing
  session) `[VP; S-CK-28]`. It carries continuity: a continuous ambience smooths picture cuts, and a sound bridge
  preserves mood across scenes `[VP; S-CK-28]`. Audio contributes strongly to edit blindness. A follow-up study
  reports that edit blindness largely disappears without audio `[PK; unlogged follow-up study to S-CK-02 (snippet)]`.
  Persson's Kuleshov conditions include a continuous soundtrack across the glance–object–glance shots `[VP; S-CK-13]`.
  Offscreen people can be implied or heard rather than shown (CK-22) `[P1:15 RQ-25]`.
- **Applies when.** Every scene. Ambience is the default bed against which picture cuts are heard.
- **Consequences.** Followed: cuts are smoothed, the place is alive, and density can rise and fall with the drama.
  Violated: every picture cut becomes audible, and the world sounds empty or generic.
- **Legitimate exceptions.** Silence or abrupt ambience drop-outs as dramatic events. Hyper-real ambience for
  subjectivity `[PK]`.
- **Intentional departure.** A sound-design decision naming the drop-out or the stylisation. Still required: the
  departure is placed on a story moment, not caused by a clip boundary.
- **Violation signatures.** Ambience that jumps at picture cuts. Dead silence under dialogue. Audible loops.
  "Logjams" where everything plays at once `[VP; S-CK-31]`. Action sounds and offscreen life missing after picture is
  accepted, then added late `[P1:15 RM-S3]`. **[AI]** Generated clips carry their own short ambience beds, so
  concatenating them yields ambience jumps at every cut. Generated ambience is generic (the same birdsong everywhere)
  or contradicts the visible place, time or weather.
- **Checks.**
  - `CK-38.D1` Noise-floor and spectrum discontinuity at picture cuts; loop detection.
  - `CK-38.D2` Cue-sheet coverage: every scripted action and offscreen source has a cue, bound to the current picture
    version `[P1:15 RM-S4, RQ-16]`.
  - `CK-38.D3` Render integrity: the delivered audio matches the mix, sample-identical or within a measured tolerance
    `[P1:15 RQ-30]`.
  - `CK-38.M1` Audio-event tagging against the scene description (place, time, weather).
  - `CK-38.E1` Do picture cuts read smoothly, and do drop-outs land on story moments?
  - `CK-38.J1` Is the design quality and density right?
- **Evidence.** P + T. S-CK-02, S-CK-13, S-CK-28, S-CK-31, S-CK-55; production `[P1:15 RM-S3, RM-S4, RQ-16,
  RQ-25, RQ-30]`.

## CK-39 Music as a dramatic instrument
- **Principle.** Score and source music used to shape emotion, attention, pacing, continuity, characterisation
  (themes) and meaning. Music may be diegetic or non-diegetic `[VP; S-CK-28]`. Practice: the score supports or
  counterpoints the scene's subtext rather than duplicating the obvious. It enters and exits at motivated moments,
  leaves space for dialogue, and uses themes for continuity across the film `[AP; PK]`. Music dropped out for a key
  line of dialogue in the *Apocalypse Now* mix `[VP; S-CK-31]`.
- **Purpose.** Music changes how neutral scenes and faces are judged (the auditory Kuleshov effect), and changes
  judgments of characters' likability and intentions `[VP; S-CK-13 reviewing studies]`. It directs visual attention,
  speeding orientation to targets and lengthening fixations `[VP; S-CK-25]`. Cohen's Congruence-Association Model:
  *structural congruence* between music and image directs attention, and *associations* supply meaning to the
  viewer's working narrative `[VP; S-CK-25 summarising S-CK-26]`. Murch treats music as an "emotional cutaway"
  `[VP; S-CK-30]`. Gorbman's "unheard melodies" tradition analyses classical scoring conventions `[IDENTIFIED
  S-CK-57]`.
- **Applies when.** Any scene where music is present, or where its absence is a choice.
- **Consequences.** Followed: music adds what picture and dialogue do not. Violated: it tells the audience what to
  feel, masks dialogue, or flattens emotional pacing (CK-30).
- **Legitimate exceptions.** Counterpoint and anempathetic music (cheerful music over violence) for irony and horror;
  "anempathetic" is Chion's term `[PK; S-CK-56 IDENTIFIED]`. No score at all, for realism. Wall-to-wall score is a
  legitimate style in some genres `[PK]`.
- **Intentional departure.** A canon music rule ("anempathetic score throughout", "no score"). Still required:
  dialogue stays intelligible, and entries and exits are placed, not accidental.
- **Violation signatures.** Unintentional "mickey-mousing". Telling the audience what to feel when the scene already
  does. Music masking dialogue. A music bed set inaudibly low or masking by ear, without a level reference
  `[P1:15 RM-S3]`. **[AI]** Generated music is uniform in intensity, ignores cut points and dialogue, has no thematic
  memory across scenes, and is genre-generic. AI-assembled edits often lay one track under everything (CK-30).
- **Checks.**
  - `CK-39.D1` Music presence and timing map across the film.
  - `CK-39.D2` Dialogue masking: spectral overlap and level of music under speech.
  - `CK-39.M1` Tempo and key against cut rhythm (CK-29).
  - `CK-39.E1` Does the music do its dramatic job in this cut?
  - `CK-39.J1` Is the scoring stance (support, counterpoint, silence) right for the scene?
- **Evidence.** T (emotion and attention effects) + P. S-CK-13, S-CK-25, S-CK-26, S-CK-28, S-CK-30, S-CK-31,
  S-CK-56, S-CK-57; production `[P1:15 RM-S3]`.
  - Gap: little on non-Western scoring (05 §7).
