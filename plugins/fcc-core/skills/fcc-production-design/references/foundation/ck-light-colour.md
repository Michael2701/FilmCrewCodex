---
id: ck-light-colour
title: Light and colour
version: 0.1.0
concepts: [CK-34, CK-35, CK-36]
---
# Light and colour

**Contents:** CK-34 Lighting motivated by the environment · CK-35 Colour psychology · CK-36 Colour continuity

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

Light continuity within a scene is CK-23 (ck-continuity-state). Detailed colourist practice belongs to the
post-production discipline research, not here. Upstream: CK-08, CK-01.

## CK-34 Lighting motivated by the environment
- **Principle.** Light designed so that its direction, quality, colour and intensity appear to come from sources
  plausible in the story world (windows, practicals, fire, sky, screens), even when film lights produce it. Practice:
  identify the source or sources in the scene, keep key direction consistent with them across coverage (CK-23), use
  practicals in frame to justify light, and shape for face and mood within the motivation `[VP; S-CK-29; AP; PK]`.
  Three-point lighting is a classical *studio* standard. It is not inherently motivated `[VP; S-CK-28]`.
- **Documented practice — *Barry Lyndon*** `[VP; S-CK-29]`. Windows were the primary source in period houses, so
  window light was the motivating source, often simulated with lamps behind diffusion outside the windows. In one
  dining room, light from a single centre window was judged more effective than light from all around. Candle-lit
  scenes used no fill, because fill would have looked artificial. They were shot with f/0.7 lenses at roughly three
  foot-candles, with the film push-processed one stop. Lighting drew on research into period illumination and
  paintings. The cinematographer deliberately lit more from the side than the "flat" Dutch masters: interpretation,
  not copying.
- **Purpose.** It anchors time, place and mood, making light part of the world rather than a studio imposition, and it
  allows expressive shaping within plausibility.
- **Applies when.** Naturalistic styles; every scene with visible or implied sources.
- **Consequences.** Followed: the world is believable and the mood is grounded. Violated: light "from nowhere" reads
  as artifice the film did not choose.
- **Legitimate exceptions.** Expressionist and stylised lighting (low-key noir, horror under-lighting, high-key
  musicals) declares its artificiality `[VP; S-CK-28]`. "Movie moonlight" and other conventional cheats are accepted
  codes `[PK]`. Motivated does not mean dim. The *Barry Lyndon* cinematographer also noted that some created effects
  looked better than reality and were controlled for composition `[VP; S-CK-29]`.
- **Intentional departure.** A canon lighting style. Still required: consistency within the declared style, scene by
  scene.
- **Violation signatures.** A strong key with no possible source. Shadows contradicting visible sources. A rim light
  in a single-source scene. Practical and effect states (lit, on, open) left undefined per shot, so the wrong sources
  appear lit `[P1:15 RM-CS5]`. An unscripted flame or lamp appears in frame `[P1:15 RM-O3]`. **[AI]** Generators add
  "cinematic" rim light, haze and volumetric beams regardless of the stated sources. Practicals in frame do not cast
  light. Faces are lit evenly in a candle-lit scene. Shadows fall in several inconsistent directions.
- **Checks.**
  - `CK-34.D1` Lighting plot against the scene description (CG or virtual production), and per-shot practical states
    against the state ledger (CK-22).
  - `CK-34.M1` Shadow-direction and light-source estimation against the visible sources.
  - `CK-34.J1` Is a stylisation intended?
- **Evidence.** P. S-CK-28, S-CK-29, S-CK-44; production `[P1:15 RM-CS5, RM-O3]`.
  - Gap: only one ASC case study inspected (05 §7).

## CK-35 Colour psychology
- **Principle.** Claimed systematic effects of hue, lightness and chroma on emotion, cognition and behaviour, and
  their use in film (colour scripts, character colours).
- **Evidence (weak and context-dependent)** `[VP; S-CK-20 unless noted]`. The literature is "nascent", and its
  theory is either very specific (mostly about red) or vague. Most studies vary hue without controlling lightness and
  chroma, and samples are often underpowered. Meaning depends on context: blue is positive on a winner's ribbon and
  negative on meat. The author advises prudence about real-world application. The *Annual Review* abstract likewise
  calls for work on boundary conditions and generalisability `[VP-s; S-CK-21]`. Popular film-colour handbooks propose
  hue-emotion associations `[IDENTIFIED S-CK-54]`. Treat these as **craft heuristics and cultural codes**, not
  psychological laws `[AR]`.
- **Purpose.** Colour works mainly *within a film's own system*: contrast and affinity across scenes `[PK; S-CK-43
  IDENTIFIED]`, motifs attached to characters or ideas, palette changes that mark story turns, and culturally learned
  associations, which vary. Practice: define a palette per world, character or act, use contrast to direct
  attention, and change colour when the story changes `[AP; PK]`. Yale's examples are muted palettes for sterility
  (*2001*) and graphic matches by colour (*Women on the Verge…*) `[VP; S-CK-28]`.
- **Applies when.** Designing palettes and colour arcs; reviewing whether colour carries the intended code.
- **Consequences.** A designed internal code gives colour meaning the audience learns. A lookup-table approach gives
  generic or contradictory signals.
- **Legitimate exceptions.** Counter-coding (a warm palette for horror) can be powerful precisely because
  associations are learned `[PK]`.
- **Intentional departure.** The palette is canon. Still required: the code is built and kept within the film.
- **Violation signatures.** Colour used as a fixed lookup ("red = danger") without building the code in the film.
  **[AI]** Default teal-and-orange or high-saturation looks regardless of story. Style prompts ("moody") yield one
  uniform grade across all scenes, so there is no colour arc.
- **Checks.**
  - `CK-35.D1` Palette extraction and colour-arc plots across scenes, descriptive only.
  - `CK-35.E1` Contrast between adjacent scenes.
  - `CK-35.J1` Meaning: does the colour carry the film's own code? No colour-to-emotion lookup may serve as a rule
    or a score `[AR]`.
- **Evidence.** C (weak) for psychology; H/P for film practice. S-CK-20, S-CK-21, S-CK-28, S-CK-43, S-CK-54.

## CK-36 Colour continuity
- **Principle.** Consistent colour (white balance, skin tones, wardrobe and set colours, grade) across the shots of a
  scene, and controlled change across scenes. Practice: shot-to-shot matching in grading, reference charts and
  LUT/colour-management pipelines, and costume and art palettes locked per scene `[PK; S-CK-44 IDENTIFIED]`.
- **Purpose.** It keeps the scene in one time and place. Unmotivated shifts read as time or place changes
  (CK-20, CK-23).
- **Applies when.** Shots of one scene moment; recurring wardrobe and skin across the film.
- **Consequences.** Followed: invisible. Violated: the cut announces a false change, or identity cues (skin,
  costume) waver (CK-22).
- **Legitimate exceptions.** Deliberate palette shifts for flashback, subjectivity or turning points (CK-35)
  `[AP; PK]`.
- **Intentional departure.** A canon or scene decision naming the shift. Still required: matching within each side of
  the shift.
- **Violation signatures.** Recoverable colour or exposure differences sent to regeneration instead of the grade
  `[P1:15 RM-M4]`. A per-frame colour fix approved on stills that flickers or floats in motion `[P1:EXP OS-14]`.
  **[AI]** Skin tone and wardrobe hue drift between generations. White balance changes between shot and reverse.
  Assemblies from different generators show different "house looks".
- **Checks.**
  - `CK-36.D1` Colour statistics per shot: mean and variance in a perceptual colour space; skin-patch ΔE between
    matched shots; wardrobe ΔE against reference.
  - `CK-36.D2` Defect routing: a colour or exposure mismatch within grade range goes to post, not regeneration
    `[P1:15 RQ-13]`.
  - `CK-36.M1` Any post-processed clip is reviewed in motion at full frame rate with a flicker measure
    `[P1:EXP OS-14]`.
  - `CK-36.E1` Is the shift visible at the cut?
  - `CK-36.J1` Is a shift intended?
- **Evidence.** P. S-CK-44; production `[P1:15 RM-M4, RQ-13; P1:EXP OS-14]`.
  - Gap: colourist practice sources sit outside this map (05 §7); S-CK-44 is IDENTIFIED, not inspected.
