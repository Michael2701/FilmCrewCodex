# QC check catalogue (`TQC-…`)

**Contents:** How to read · Audio (A) · Picture (V) · Timecode (T) · Timed text (C) · Photosensitivity (P) ·
Generative screens (G) · What no check proves

Check ids are stable; findings cite them, optionally with the CK check they implement. Class **D** = deterministic
against a spec line (the agent may conclude). Class **M** = model-measured screen (tripwire; FLAG blocks acceptance only
when calibrated; a human confirms). Capability = what executes it (`runtime/capabilities.json`); FilmCrewCodex never
runs a meter itself and never types in an unmeasured value.

## Audio (A) — capability `qc.technical`
| Id | Check | Pass rule | Class | Limits |
|---|---|---|---|---|
| TQC-A1 | Integrated loudness | within target ± tolerance, measured by the spec's method (programme vs dialogue-gated, BS.1770 revision) | D | a meter of another revision or gating can differ by > 1 LU on speech-light material |
| TQC-A2 | Maximum true peak | ≤ spec max (dBTP), allowing the stated measurement tolerance only if the spec allows it | D | sample peak ≠ true peak; oversampled measurement required |
| TQC-A3 | Loudness range (and dialogue LRA) | inside the stated band when the spec states one; otherwise `fyi` | D | a descriptor, not a defect, unless specified |
| TQC-A4 | Format: sample rate, bit depth, channel count and order, layout labels | equals spec | D | a correct header can hold swapped channels → listen-check or channel-ID tone |
| TQC-A5 | Render integrity vs mix (CK-38.D3) | sample-identical, or within a measured tolerance (level difference, alignment) | D | needs the mix file; drift and dropouts appear only in a full-length compare |
| TQC-A6 | Dropouts, digital silence, clicks, clipping | none outside intentional silence listed in the spec/mix notes | D | intentional silence must be declared or it is flagged `note` |
| TQC-A7 | Stems sum, fold-down/mono compatibility, M&E free of dialogue | per spec | D/M | dialogue detection in an M&E is a model screen |

## Picture (V) — capability `qc.technical`
| Id | Check | Pass rule | Class |
|---|---|---|---|
| TQC-V1 | Frame rate | exact rational equals spec; constant frame rate unless allowed | D |
| TQC-V2 | Resolution, SAR/DAR, active area, letterbox | equals spec | D |
| TQC-V3 | Colour tags (primaries, transfer, matrix, range), HDR metadata presence | equals spec and the pipeline's declaration | D |
| TQC-V4 | Signal levels | inside the declared legal range; clipping only where declared | D |
| TQC-V5 | Duration, head/tail black, slates, textless sections | per spec | D |
| TQC-V6 | Black frames, freezes, dropped/duplicated frames | none unintended (intended ones listed by editorial) | D |
| TQC-V7 | Codec, bit depth, chroma subsampling, container, wrapper | per spec | D |
| TQC-V8 | Native resolution and sharpness of start frames / references (resolution ledger) | at or above the spec's native size; region sharpness relative to the project's calibrated approved set `[P1:15 RQ-26]` | D (size) / M (sharpness) |

## Timecode (T)
| Id | Check | Pass rule | Class |
|---|---|---|---|
| TQC-T1 | Start TC, continuity, DF flag consistent with rate (ST 12-1) | per spec; no breaks | D |

## Timed text (C) — capability `qc.technical`
| Id | Check | Pass rule | Class |
|---|---|---|---|
| TQC-C1 | File validates against the declared profile (e.g. IMSC 1.2 text) | valid | D |
| TQC-C2 | Event duration | inside the style guide's min/max | D |
| TQC-C3 | Gaps between events | ≥ stated minimum frames | D |
| TQC-C4 | Lines per event, characters per line | ≤ limits for the language | D |
| TQC-C5 | Reading speed (cps) | ≤ limit for language and audience | D |
| TQC-C6 | Sync to speech onset; snapping to shot changes | within stated tolerances | D (given onsets and shot list) |
| TQC-C7 | Completeness: every spoken line, speaker id and (SDH) relevant sound has an event | none missing | D vs script / M vs audio |
| TQC-C8 | Placement: events do not cover burned-in text or faces where the guide forbids it | none | M |

Accuracy of wording needs a reference transcript and a bilingual or human check; it is not concluded by QC.

## Photosensitivity (P) — capability `qc.technical`
| Id | Check | Pass rule | Class |
|---|---|---|---|
| TQC-P1 | General and red flashes (BT.1702-3 Guideline 1) | no sequence with > 3 flashes/s **and** > 25 % concurrent area; red transitions reported | D (analyser) |
| TQC-P2 | Regular patterns (Guideline 2) | none above the area/stripe thresholds | D (analyser) |
| TQC-P3 | Long flashing sequences (> 5 s) even when compliant | reported `note` | D |

A pass from an analyser is evidence, not a compliance guarantee; the distributor may require a named analyser.

## Generative screens (G) — capability `qc.frames`, class M unless stated
Every G screen needs: expected facts from the shot record/canon, a calibration id, the interval screened (whole clip
**and** used interval), resolution screened, metric model + version. See `artefact-screening.md`.

| Id | Screen | Implements | FLAG when |
|---|---|---|---|
| TQC-G1 | People count in view vs expected | CK-33.M1, CK-22.D1 | count ≠ expected in any sampled frame of the used interval (extra, doubled, missing person) |
| TQC-G2 | Whole-person identity hold (face, age, build, costume) with margin over next-closest canon character | CK-22.M1 | similarity below calibrated threshold, **or** margin to another character below calibrated margin, **or** costume/build attribute change |
| TQC-G3 | Relative scale vs canon heights (head-top gap vs expected from the camera model) | CK-13.M1 | outside calibrated tolerance |
| TQC-G4 | Gaze class vs named target (toward target / lens / other person / away) | CK-18.M1 | class ≠ expected over the beat's interval |
| TQC-G5 | Temporal flicker / boiling / light pulsing | CK-36.M1 | flicker measure above calibrated threshold (pair with a perceptual measure: blur scores as stable) |
| TQC-G6 | Hands and limbs (count, fusion, impossible joints, hand through prop) | CK-22.M1 | anomaly detector above threshold |
| TQC-G7 | Text and logos (garbled, changing between frames) | CK-22 signature | any required text unreadable or changing |
| TQC-G8 | Set and prop permanence (redraw after occlusion, objects appearing/vanishing, state reset) | CK-22.M1 | object set or state differs from the ledger without a cause |
| TQC-G9 | Guide and conditioning leakage (mannequins, markers, overlays left in picture) | — | any detected |
| TQC-G10 | Start/end frame adherence (first frame matches the approved start frame; end state) | CK-22.D1 | difference above threshold outside the intended change |
| TQC-G11 | Gross AV offset per dialogue line | CK-24.M2 | measured lag beyond the project tolerance; low confidence → leave item, report `UNKNOWN` |
| TQC-G12 | Camera move vs specified move (type, direction) | CK-15.M1 | estimated trajectory contradicts the spec |

## What no check proves
A full PASS does not prove: that the performance, framing or edit is good (fcc-review); that the media is safe for
every photosensitive viewer; that identity is right in frames not sampled; that the wording of captions is accurate;
that a distributor will accept the package (the distributor decides); that the asset is cleared or consented
(fcc-provenance-consent).
