# Integration planning

**Contents:** Principle · Pipeline preconditions · The integration targets (VFX-I1…I8) · Order of work · Generated
sources · Evidence

## Principle
An element is integrated when nothing tells the viewer it was made separately: it shares the plate's light, lens,
grain, blacks, motion and depth `[AP; 02B R-C6-04]`. The compositor's job is to "match the photographic reality of the
plate" `[AP; 02B R-C6-04]`; the shared VFX quality criteria are integration (light, grain/noise, lens characteristics,
motion blur), continuity across shots, no artefacts and the technical spec `[AP; PK; 02B C6 defaults]`. Every target
below is planned before the work and checked after it, in motion.

## Pipeline preconditions
- **Managed colour pipeline.** Composite in a declared working space (scene-linear for maths), with the plate's
  encoding known; fcc-color owns the pipeline `[AP; 06 §1.18]` `[VP; S-PR2-43]`. "Working in display-referred space" is a
  named compositor error `[PK; 02B R-C6-04]`.
- **Premultiplication.** Colour-correct an element unpremultiplied, then premultiply before the merge; merge
  operations expect premultiplied input. Getting it wrong shows as fringes and dark or bright edges
  `[VP; S-P3-vfx-02]`.
- **Deliver ungraded.** VFX finals go to the grade ungraded; any pre-grade travels as a CDL sidecar, not baked in
  (one distributor: 16-bit EXR, ACES or camera-linear; log EXRs not accepted) `[VP; S-GAP-11, S-GAP-13]`. A baked grade
  breaks the colourist's match and the archive.
- **Resolution ledger.** Native size of every element and every scale step; no element upscaled silently
  `[P1:15 RQ-26]`.

## The integration targets
| Id | Target | What to match | How to check | Typical failure |
|---|---|---|---|---|
| VFX-I1 | Edges | Edge softness equal to plate focus and motion at that depth; no matte line, halo or chatter | Full-res, full-rate review of the boundary; difference matte at edges | Halos, edge chatter, boiling mattes `[PK; 02B R-C6-04, R-C6-06]` |
| VFX-I2 | Grain / noise | Grain size, amount and character per channel; generated noise pattern | Match per R, G, B channel; a test sheet should make sampled and synthetic grain indistinguishable; grain is usually one of the final steps `[VP; S-P3-vfx-01]` | Clean element on a grainy plate; noise frozen while the plate's moves |
| VFX-I3 | Black level and contrast | Deepest blacks, haze lift and highlight roll-off of the element vs the plate region at equal depth | Waveform/code values on matched regions | Element blacks deeper than the plate's `[PK; 02B R-C6-04]` |
| VFX-I4 | Light match | Key direction, softness, colour temperature, intensity; cast shadows and contact shadows; reflections | Shadow-direction against the scene's declared sources (CK-34.M1, CK-23.M1) | Floating objects; light from no source |
| VFX-I5 | Perspective and lens | Camera height, distance, focal length and sensor fit; vanishing points; distortion; chromatic aberration | Compare with the camera spec; vanishing points and relative sizes of known objects (CK-14.D3, CK-14.M1) | Scale wrong against furniture; mismatched distortion `[P1:EXP OS-01]` |
| VFX-I6 | Motion blur | Blur length consistent with the plate's shutter and the element's screen motion | Step through frames; compare blur on plate and element moving at similar speed | Crisp element in a blurred move |
| VFX-I7 | Depth cues | Depth of field, atmosphere/haze, occlusion order, parallax with camera movement | DoF against stated aperture and distance (CK-14.D5); parallax across the move | Sharp element in a soft background; sliding (no parallax) |
| VFX-I8 | Temporal stability | No flicker, swim, pop or seam in time; stable match through the whole interval | Motion review at full rate plus a flicker measure (CK-36.M1) | Per-frame fixes that pulse `[P1:EXP OS-14]` |

A target that does not apply (no camera move → no parallax) is written `n/a` with the reason, never left blank.

## Order of work (default)
Plate prep (stabilise, degrain if the tool needs a clean plate) → element colour and black-level match (unpremultiplied)
→ lens (distortion, aberration, defocus) → motion blur → merge (premultiplied) → light interaction (shadows,
reflections, wrap) → atmosphere → regrain to match the plate → whole-frame review in motion. Reorder with a reason; the
grain-last rule follows from grain being one of the final integration steps `[VP; S-P3-vfx-01]`.

## Generated sources
- Generated elements arrive as compressed, display-referred 8-bit pixels without alpha or passes; heavy pushes band
  `[AI; 06 §1.18]` `[HY; 02B R-C5-05 AIL]`. Plan headroom: generate the element at the light and exposure it needs
  rather than pushing it in comp.
- Generated noise is not film grain; match the plate's character, not "add grain" `[PK]`.
- Each generative edit pass can soften and shift the frame (a plate paste failed because the edit shifted the frame by
  15–19 px) `[P1:EXP OS-11]`. Register elements geometrically before merging and measure sharpness per pass
  `[P1:EXP OS-06]`.
- A composite of generated material is a *composed* asset: record every ingredient and the IPTC digital source type
  `compositeWithTrainedAlgorithmicMedia` for provenance `[VP; S-AN-43, S-AN-46]` (fcc-provenance-consent).

## Evidence
Compositor role, QC and errors `[PK; 02B R-C6-04, S-PR2-72 (IDENTIFIED)]`; grain `[VP; S-P3-vfx-01]`; premultiplication
`[VP; S-P3-vfx-02]`; deliverable formats `[VP; S-GAP-11, S-GAP-13]`; AI adaptation `06` §1.18 `[AI]`. Brinkmann's
compositing text and the VES Handbook were not read; targets I1–I8 are professional synthesis `[PK]` anchored where
cited.
