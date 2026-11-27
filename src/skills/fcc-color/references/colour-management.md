# Colour management from capture or generation to master

**Contents:** Two kinds of encoding · The colour pipeline document · Tagging and the UNKNOWN rule · ACES and OCIO
concepts · CDL exchange · Normalising generated and rendered media · Bit depth, latitude and banding · Monitoring and
review conditions · Output and deliverables · Capabilities and gaps

## Two kinds of encoding
- **Scene-referred**: values proportional to the light in the scene (linear, or log of linear), independent of any
  display. Camera raw and log, CG renders written as linear float, and ACES2065-1 / ACEScg are scene-referred. Grading
  and compositing in a scene-referred space keep light behaving like light `[VP; S-P3-color-03]` `[PK]`.
- **Display-referred**: values already encoded for a display (Rec.709 with BT.1886, sRGB, P3, PQ). A tone curve and a
  gamut decision have been applied, so highlights are compressed or clipped and the "look" of the transform is baked
  in `[PK]`.
- Generated video and stills arrive display-referred in almost every case, often 8-bit, often without a declared
  colour space (assumed sRGB/Rec.709) `[HY; 02B R-C5-05, R-C1-05]`. A render engine's "view transform" (a filmic or
  high-contrast view in a 3D tool) is a display rendering: a PNG or JPEG plate written through it carries that look;
  a linear EXR from the same render does not `[PK]`. Know which one you were given.
- Consequence: treat each source class as what it is. Do not pretend display-referred clips are scene-linear and do
  not "linearise" them without a tested inverse — the result is a guess, not recovered light `[PK]`.

## The colour pipeline document
Written before the first frame is generated or graded, shared with every department `[VP; S-GAP-04]` (workflow memo,
colour management plan, source-of-truth monitor) `[VP; S-PR2-01]` (colour pipeline defined before day 1). Fields (the
`pipeline` section of `assets/templates/look-spec.md`):
- working space for grading and for compositing (e.g. a log grading space and a linear compositing space);
- per source class: encoding, tag, input transform (or "display-referred, normalise only"), tested on a reference;
- look application point (before the output transform), and how looks travel (CDL, LUT, project file);
- output transforms per deliverable (SDR BT.709/BT.1886; HDR PQ/HLG; web sRGB), and trims;
- review and mastering display conditions;
- naming, versioning and hashes for LUTs, CDLs and configs (they are assets: registered, versioned, hashed).

## Tagging and the UNKNOWN rule
Every asset entering the grade has explicit primaries, transfer function, matrix and range. "File format extension
does NOT imply a color space" `[VP; S-P3-color-01]`. Untagged or contradictory tags → `UNKNOWN`, identify by test
(a known reference rendered or generated through the same path, compared on a calibrated display), then tag in the
pipeline record — never in the source file. Tag errors are technical defects (fcc-technical-qc TQC lines); the fix is
the render or export setting, then re-measure.

## ACES and OCIO concepts
- **ACES** is "an industry standard for managing color … throughout the lifecycle" with input, look and output
  transforms `[VP; S-P3-color-03 (docs index)]` `[VP; S-PR2-43]`. Encodings: **ACES2065-1** scene-referred linear AP0,
  for interchange and archive; **ACEScg** linear AP1, for CG and compositing; **ACEScct** quasi-log AP1, for grading
  (ACEScc legacy; ACESproxy ephemeral transport) `[VP; S-P3-color-03]`. AMF records which transforms were applied
  `[VP; S-PR2-43]`. ACES 2.0 changed output transforms; 1.3 remains widely supported — record the version
  `[VP; S-PR2-43]`.
- **OCIO** configs define a show's colour behaviour: colour spaces, **roles** (abstract names such as scene_linear),
  **looks** (creative transforms such as a per-shot neutral grade or a DI look), **displays and views**. The tools
  know only what the config defines `[VP; S-P3-color-01]` (v1-era concept page).
- FilmCrewCodex does not require ACES. It requires that the pipeline is *declared* and that every transform is named,
  versioned and applied in a known order `[AR]`. ACES/OCIO is the default vocabulary because it separates input,
  look and output cleanly.

## CDL exchange
The ASC CDL carries a primary grade as ten numbers: slope, offset, power per channel and one saturation; per channel
`out = (in × slope + offset) ^ power` `[VP; S-P3-color-02]`. It travels in ALE and CMX EDL `[VP; S-P3-color-02]` and in
sidecar `.cc/.cdl` files; VFX pulls carry the CDL/LUT as reference, never a baked pre-grade, and only reversible CDL
operations `[VP; S-GAP-11]`. On set the CDL is applied before the output transform `[VP; S-PR2-01]`. A CDL means
nothing without the space it was applied in and the output transform it was viewed through — record both
`[VP; S-P3-color-02 ("must be managed very carefully … identical at origination and subsequent viewing")]`.

## Normalising generated and rendered media
Technical normalisation makes every clip of a scene start from the same neutral, legal, matched baseline; it is
**not** the look. Steps per clip (or per source class when uniform):
1. Identify encoding and tag (UNKNOWN rule). Note bit depth, chroma subsampling, compression.
2. Input transform for the class, or "display-referred: normalise only".
3. Levels and range: legal black/white for the working encoding; no clipping introduced.
4. Neutral balance against the scene's declared source (the lighting plan's motivated source colour, CK-34), not
   against grey-for-its-own-sake: a candle-lit room is warm by intent.
5. Exposure to the scene reference (the hero shot, see `look-and-matching.md`).
6. Record the per-clip correction (CDL-style numbers where possible) so it is reversible and auditable.
Keep the look out of this layer. "One LUT per project" for everything conflates technical normalisation with the
look (`14` §4, review of the instrument's colour-grading skill) `[PK]`; it also makes every scene the same colour (CK-35 [AI]).

## Bit depth, latitude and banding
8-bit display-referred sources have little latitude: heavy exposure pushes or saturation changes show banding,
noise and clipping `[HY; 02B R-C5-05]`. Consequences:
- Decide the look's extremes upstream: lighting plan and generation spec (fcc-cinematography,
  fcc-generation-planning) should land the image near the look, so the grade refines rather than rescues.
- Grade-range limits are a project calibration measured on the source class (see `grade-routing.md`), not a fixed
  number of stops.
- Resolution steps (upscaling for finishing) belong in a resolution ledger; grade before or after is a tested
  pipeline choice, recorded `[P1:EXP OS-06]` `[PK]`.

## Monitoring and review conditions
Grade and approve on a calibrated reference display under standard conditions; Netflix's SDR reference is BT.1886
gamma 2.4 at 100 cd/m²; HDR P3-D65 PQ ≥ 1000 cd/m², calibrated to P3-D65 `[VP; S-GAP-09]`. Approvals on an uncalibrated
laptop are recorded as such (they decide taste, not values). Review the grade **in motion** at full frame rate, in
sequence: per-frame fixes judged on stills flickered in motion `[P1:EXP OS-14]` (CK-36.M1).

## Output and deliverables
Output transforms per deliverable, from the same graded master; SDR trims after an HDR grade where both are delivered
(grade HDR first, then analysis and a trim pass) `[VP; S-GAP-09]`. Deliverable colour tags and legal levels are checked
by fcc-technical-qc against the spec; fcc-color fixes what fails.

## Capabilities and gaps
The capability vocabulary has no grading or colour-measurement capability. Apply grades through the instrument's
edit/render binding (`edit.render` with a registered LUT/CDL/grade asset) or a human operator; register LUTs and CDLs
with `asset.register`; check tags and levels with `qc.technical`; screen flicker with `qc.frames`. Colour statistics
(CK-36.D1) without a bound tool → `MISSING color measurement`, substitute a human scope reading recorded as manual
evidence, and write an integration requirement (fcc-capabilities). Never type in a measurement nobody took.
