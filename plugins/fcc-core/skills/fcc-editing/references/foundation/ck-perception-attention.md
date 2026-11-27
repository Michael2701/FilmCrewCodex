---
id: ck-perception-attention
title: Perception and attention
version: 0.1.0
concepts: [CK-01, CK-02]
---
# Perception and attention

**Contents:** CK-01 Visual attention, attentional synchrony and edit blindness · CK-02 The Five C's (index entry)

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

**Shared rules for this cluster.** CK-01 is layer L0 of the dependency graph: every attention-based rationale in other
clusters (CK-11, -16, -18, -21, -22, -29, -38) cites it. A check whose inputs are missing returns UNKNOWN, never PASS
`[P1:15 RQ-02]`. Check definitions are `[AR]`/`[AI]` proposals (map §3) unless a source is given.

## CK-01 Visual attention, attentional synchrony and edit blindness
- **Principle.** In typical narrative film, viewers' gaze clusters on the same few regions at the same moments
  ("attentional synchrony"). Bottom-up cues (motion, brightness, faces, sound onsets) and top-down cues (task,
  narrative) both drive it `[VP; S-CK-01, S-CK-09]`. Viewers miss many cuts and large visual changes across cuts
  (edit and change blindness) `[VP; S-CK-02; S-CK-01 describing S-CK-23]`.
- **Purpose.**
  - Artistic: it is the mechanism by which staging, composition, lighting, sound and cutting *direct* the audience. An
    element the viewer does not attend to largely does not exist for them `[VP; S-CK-01]`.
  - Technical: it tells QC where errors are expensive (centre of interest, faces, hands, text) and where they are
    usually missed (periphery). Continuity QC should be ranked by salience to attention and story, not applied as
    uniform pixel consistency **[AI]**.
- **Applies when.** Every cut inside a scene that has one dramatic centre and must carry the eye; every frame whose beat
  depends on the viewer noticing one thing.
- **Consequences.**
  - Followed: centres of interest are placed where the eye already is, or eye movement is cued to the new location
    before the cut. Block describes co-locating centres of interest across cuts by introspection; eye-tracking now
    measures it `[VP; S-CK-01 citing S-CK-43]`. Cuts placed on attention-capturing events go unnoticed: about a
    quarter of same-scene viewpoint cuts go undetected, about a third when the cut coincides with a sudden motion
    onset, and continuity-rule cuts are missed more often than non-rule cuts `[VP; S-CK-02]`.
  - Unmotivated violation: the viewer "hunts" after the cut (Smith shows scattered gaze after a non-matched pan cut)
    `[VP; S-CK-01]`, or salience points away from the beat and the beat is missed.
- **Legitimate exceptions.**
  - Deliberately diffuse attention when the story wants the viewer to search or doubt: deep-space staging, long takes,
    ambiguity `[AP; S-CK-28]`.
  - Peripheral errors are often missed; professionals exploit this in "cheat cuts" `[VP; S-CK-28]`.
- **Intentional departure.** Declared as a canon style rule or a per-scene approved decision ("search attention: the
  viewer must find the detail"). Still required: the information the plot needs is in frame long enough to be found,
  and CK-01.M1 results are recorded as information, not violations.
- **Violation signatures.**
  - Competing salient regions; a cut lands where the eye is not; the main motion or brightest region jumps across the
    frame at the cut with no cue (gaze, pointing, motion onset, sound).
  - Unscripted attention-grabbing elements in frame (an open flame, a stranger's hand, a figure morphing in) that pull
    gaze from the beat `[P1:15 RM-O3, RM-G5]`.
  - Flicker introduced by per-frame post fixes, visible only in motion `[P1:EXP OS-14]`.
  - Opposite error: spending search effort to remove background elements that do not compete with the beat, against
    the director's dramatic priority `[P1:15 RM-D5]`.
  - **[AI]** Generators fill every region with high-detail, high-contrast texture and motion (background extras,
    flicker, particle effects), so salience competes with the subject. Brightest-region drift between shots also
    displaces the centre of interest.
- **Checks.**
  - `CK-01.D1` Every shot record names its centre of interest (who or what must read) and the beat it serves
    `[P1:15 RM-C1]`. Missing → UNKNOWN for `.M1`–`.M3` and `.E1`.
  - `CK-01.M1` Saliency or gaze-prediction model plus face and motion detection: the named centre of interest is
    among the dominant salient regions for the beat's duration. Competing regions are reported with timecode. Flag,
    not verdict; spot-check against human viewing.
  - `CK-01.M2` Centre of interest across a cut: screen distance between the outgoing and incoming centres of interest,
    and whether a cue (gaze, motion onset, sound) precedes a large jump. No universal threshold; the project sets one
    after calibration.
  - `CK-01.M3` Unscripted salient intrusions (extra people, hands, flame, light sources, text, flicker) detected over
    the whole clip and the used interval, not sample frames only `[P1:15 RM-G5]`. A hit against a script that does
    not contain the element is a finding.
  - `CK-01.E1` In the edit, at speed: does attention transfer across the cut to the incoming centre of interest?
  - `CK-01.J1` Is diffuse or competing attention intended (search, doubt, chaos)?
- **Evidence.** Grade T (strong; mostly Western viewers and Hollywood-style stimuli). Gaze stays highly synchronised
  even when viewers' understanding differs ("tyranny of film") `[VP; S-CK-09]`. Music changes where and how long
  viewers look `[VP; S-CK-25]`. Over 75 years Hollywood films became shorter-shot, more motion-filled and darker; the
  authors read this as increasing control over attention, an interpretation, not a causal test `[VP; S-CK-07]`.
  Sources: S-CK-01, -02, -07, -09, -23, -25, -43. Production: `[P1:15 RM-C1, RM-D5, RM-G5, RM-O3]`, `[P1:EXP OS-14]`.
  Gap: non-Western, non-narrative, short-form and vertical (9:16) material untested; whether viewers detect
  AI-typical errors at classic change-blindness rates is `[OQ]` (text and faces are attended, so their errors likely
  are noticed `[HY]`).

## CK-02 The Five C's (index entry)
- **Principle.** Mascelli's 1965 organisation of cinematographic craft into Camera angles, Continuity, Cutting,
  Close-ups and Composition `[PK; S-CK-40 IDENTIFIED]`. It shows that camera craft has always been defined *with* the
  cut in mind: continuity and cutting are two of the five `[PK]`.
- **Use.** A legacy checklist and cross-reference index, not a knowledge unit `[AR]`. Cite the target units:
  Camera angles → CK-12 · Continuity → CK-20 (system CK-16–24) · Cutting → CK-25 · Close-ups → CK-12, CK-26 ·
  Composition → CK-11.
- **Checks.** None of its own. Findings cite the target unit's check IDs.
- **Evidence.** Grade H. Source: S-CK-40 (IDENTIFIED, not inspected).
