---
id: ck-editing-time
title: Editing in time — rhythm and emotional pacing
version: 0.1.0
concepts: [CK-29, CK-30]
---
# Editing in time — rhythm and emotional pacing

**Contents:** CK-29 Editing rhythm · CK-30 Emotional pacing

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

**Descriptive, not normative.** Shot-length and intensity statistics *describe* a cut. No inspected source gives an
optimal rhythm or tension profile, so no statistic here is a target or a pass/fail threshold. Murch's Rule of Six
(emotion > story > rhythm > eye-trace > 2D plane > 3D space) is a professional heuristic. Its percentages are not
literal: Murch says he "had to make the numbers jump around" `[VP; S-CK-30]`. Upstream: CK-01, CK-04, CK-25.

## CK-29 Editing rhythm
- **Principle.** The perceived pace and regularity of cutting combined with movement and sound: beat, accent, tempo.
  Mise-en-scène, cinematography, sound and editing produce it together `[VP; S-CK-28]`. Practice: vary shot length
  with content complexity and dramatic intensity, with faster cutting for action and tension and longer holds for
  absorption and emotion. Cut on attention events (CK-01). Keep a film-specific rhythmic "signature". Murch picks
  out-points in real time by feel and warns against frame-scrubbing `[VP; S-CK-30]`.
- **Purpose.** Rhythm modulates arousal and tension and creates expectation. A rising cutting rate with a musical
  crescendo marks the showdown prelude in *The Good, the Bad and the Ugly* `[VP; S-CK-28]`. Repeated cross-cutting
  patterns set up expectations that can be violated for shock (Smith's Marienbad firing-range example)
  `[VP; S-CK-01]`. Two-shots and group shots let the editor slow the rhythm and let a group play as "one character".
  The coverage available shapes the cutting `[VP; S-GAP-30]`.
- **Descriptive evidence.**
  - Hollywood shot lengths have grown correlated with their neighbours, approaching 1/f structure (150 films,
    1935–2005). The authors *suggest* this helps hold attention `[VP; S-CK-06]`.
  - Shots have become shorter and carry more motion `[VP; S-CK-07]`.
  - Average shot length fell from roughly 8–11 s in the studio era to roughly 3–6 s around 2000 (Bordwell)
    `[VP-s; S-CK-35]`. These are period descriptions, not norms.
- **Applies when.** Every edited sequence. It weighs most in action, dialogue with turn-taking, and sequences cut to
  music.
- **Consequences.** Followed: pace tracks the drama, and expectation can be set up and paid off. Violated: a
  mechanical feel, cuts that fight the musical or speech phrase, and attention that drifts or tires.
- **Legitimate exceptions.** Slow cinema and long takes (*Cries and Whispers* as a slow, still example)
  `[VP; S-CK-28]`. Deliberate monotony. Rhythmic montage independent of content (Eisenstein's metric montage)
  `[VP-s; S-CK-59]`.
- **Intentional departure.** A canon rhythm rule (for example, "metric cutting to the beat in the title sequence").
  Still required: the rhythm is chosen for the scene, and cuts do not clip speech or the action's peak.
- **Violation signatures.** Uniform shot lengths. Cuts against the musical or speech phrase. Rhythm imposed from a
  template. Plans with "no air": durations fixed before the takes existed, so lines and reactions get crushed
  `[P1:15 RM-D2]`. The same image repeated at sequence level, flattening rhythm `[P1:15 RM-ED2]`. **[AI]** Generators
  produce clips of fixed durations, which biases assemblies toward uniform lengths. Generated timing drifts from plan
  timing, so the used interval of a clip must be chosen by measured onsets `[P1:15 RM-ED4]`. Auto-editing to a beat
  grid gives metric rhythm without dramatic motivation.
- **Checks.**
  - `CK-29.D1` Shot-length statistics: ASL, distribution, autocorrelation. These are descriptive, so the report has
    no pass/fail.
  - `CK-29.D2` Cut-to-beat alignment, and cuts falling inside a spoken word or phrase.
  - `CK-29.D3` Uniform-length flag: the share of shots at the generator's default durations.
  - `CK-29.E1` Does the rhythm serve the scene?
  - `CK-29.J1` Is the film's rhythmic signature consistent, or deliberately broken?
- **Evidence.** T (descriptive) + P. S-CK-01, S-CK-06, S-CK-07, S-CK-28, S-CK-30, S-CK-35, S-CK-59, S-CK-66,
  S-GAP-30; production `[P1:15 RM-D2, RM-ED2, RM-ED4]`.
  - Gap: no evidence on *optimal* rhythm; Pearlman not accessed (05 §7). Transfer to vertical and short-form
    formats is an open question (05 §9).

## CK-30 Emotional pacing
- **Principle.** How emotional intensity, tension and release are distributed over a scene, a sequence and the film:
  build, peak, breathing room, contrast. Practice: alternate intensity with release. Place the strongest emotional
  material where structure has earned it (CK-04). Let reactions breathe after peaks by holding the shot `[AP; PK]`.
- **Purpose.** It prevents habituation and makes peaks land. Murch's principle for sound applies generally: density
  should vary like loudness. A constantly dense track tires the audience as much as a constantly loud one
  `[VP; S-CK-31]`. Murch's top priority for a cut is that it is true to the emotion of the moment `[VP; S-CK-30]`.
- **Descriptive evidence.** Corpus work shows act-level variation in shot duration, motion, music and luminance
  across popular films `[VP; S-CK-08]`. `[OQ]` There is little direct evidence on optimal tension-release profiles.
- **Applies when.** Assessing a scene in its sequence, and a sequence in the film. A single shot cannot be judged
  for pacing.
- **Consequences.** Followed: peaks land and the audience has room to feel. Violated: wall-to-wall intensity numbs,
  and peaks without set-up feel unearned. Preview audiences' complaints often point to a problem *elsewhere*
  ("referred pain") `[VP; S-CK-30]`. A pacing note may need a fix upstream of where it is felt.
- **Legitimate exceptions.** Sustained, unrelieved tension as an aesthetic (some thrillers and horror). Flat affect
  as a style (deadpan) `[PK]`.
- **Intentional departure.** A canon tone rule (for example, "no release until the final act"). Still required: the
  sustained level is a choice visible across the whole, not the sum of shots that each maxed out.
- **Violation signatures.** Wall-to-wall intensity: constant music, constant close-ups, constant fast cutting.
  Emotional peaks without set-up. No breathing room after a key line, because durations ignore reaction space
  `[P1:15 RM-D2]`. **[AI]** Each generated shot "maxes out" intensity (dramatic light, swelling score, emotive faces),
  which flattens the curve. One music track laid under everything (CK-39).
- **Checks.**
  - `CK-30.D1` Descriptive curves over time: loudness, cut rate, music presence, shot scale. No target curve exists.
  - `CK-30.M1` Intensity proxies per shot, plotted and never scored: FACS AU intensity (CK-32.M1, never an emotion
    classifier), light contrast, score density.
  - `CK-30.E1` Does the edited whole earn and land its peaks?
  - `CK-30.J1` Is the tonal arc right for the work? Audience testing is the professional ground truth
    `[VP; S-CK-30 (previews)]`.
- **Evidence.** P + T (descriptive). S-CK-08, S-CK-30, S-CK-31; production `[P1:15 RM-D2]`.
