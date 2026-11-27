# Standards and target values (T3, dated)

**Contents:** How to use this file · Loudness profiles · Audio format and integrity · Picture · Timecode · Timed text ·
Photosensitivity · Colour tags · Volatility

Values here are **T3**: industry standards with versions, dated 2026-11-25. A deliverable spec from the distributor
or broadcaster always wins over this file; this file supplies defaults when the spec is silent (reported as
information, never as PASS) and lets QC check that a spec line is internally consistent. Re-verify before each
delivery: distributor specs change and many sit behind portals `[VP; 02B R-C7-01 AIL]`.

## Loudness profiles

| Profile | Integrated target | Tolerance | Max true peak | LRA | Method | Source |
|---|---|---|---|---|---|---|
| EBU R 128 (broadcast, Europe) | −23.0 LUFS programme loudness | v5 text: normalise *to* −23.0; ±1.0 LU permitted only where the target is not practically achievable (e.g. live), and drifting to the tolerance limit must not become practice; QC measurement tolerance ±0.2 LU (history: v3 2014 set ±0.5 LU, v4 2020 updated tolerances) | −1 dBTP (production, linear audio); measurement tolerance ±0.3 dB; distribution systems may need lower | Descriptor, may be used (EBU Tech 3342) | Whole programme, no emphasis on speech; BS.1770 with gating eq. (7), meter per EBU Tech 3341 | `[VP; S-P3-tqc-01]` (R 128-2023, v5.0); `[VP; S-PR2-40]` |
| EBU R 128 s1 / s2 / s4 | short-form / streaming / cinematic guidance | — | — | — | supplements; not read | `[VP-s; S-P3-tqc-01 refs]` |
| ATSC A/85 (US DTV; FCC CALM basis) | −24 LKFS for the anchor element (dialogue in long-form) | ±2 dB commonly applied (secondary) | not verified | — | BS.1770 | `[PK; S-PR2-41 (snippet)]`; A/85:2026-07 revision content unknown `[OQ]` |
| Streaming distributor mix spec (Netflix, OC-1-6, 2024-10-29) | −27 LKFS dialogue-gated (BS.1770-1, Dolby speech gating), full programme | ±2 LU | −2 dBTP near-field; theatrical mix may reach 0 dBTP, no LKFS target | best practice 4–18 LU programme; dialogue LRA ≤ 10 LU | <15 % dialogue → programme loudness −24 LKFS ±2 LU (BS.1770-3/-4); limiter −2.3 dBFS suggested; Atmos checked via 5.1 re-render | `[VP; S-GAP-06]` |
| Same distributor, QC flag thresholds | −27 ±3 dialogue-gated, else −24 ±3 programme | flag only if both measurements fail | −1 dBTP printmaster and M&E (no loudness requirement for M&E) | — | two-step: dialogue-gated first, then programme | `[VP; S-GAP-07]` |
| Theatrical | 85 dB SPL calibrated room reference; no LKFS target | — | up to 0 dBTP (distributor) | — | SMPTE RP 200 / X-curve not researched | `[VP; S-GAP-06]`; `[PK; OQ]` |

Rules of use:
- The measurement **method** is part of the line. "−27 LKFS" without "dialogue-gated BS.1770-1" is ambiguous → the
  line is `UNKNOWN` until the method is stated.
- BS.1770-5 (11/2023) is the version in force `[VP; S-PR2-39]`, but a spec may pin an older revision; measure what it
  pins.
- LUFS = LKFS `[VP; S-P3-tqc-01 footnote]`.

## Audio format and integrity
- Sample rate / bit depth / layout per spec (e.g. 48 kHz / 24-bit for original-language and M&E) `[VP; S-GAP-06]`.
- Stems sum to the mix; Lo/Ro mono-compatible; fold-down per BS.775-1 with LFE muted `[VP; S-GAP-06]`.
- Fully filled M&E: effects and ambience filled, no dialogue in the M&E `[VP; S-GAP-08]`.
- **Render integrity:** the deliverable's audio equals the mix sample-for-sample or within a measured tolerance; scan
  for dropouts, digital silence, clicks and clipping (CK-38.D3, `[P1:EXP OS-13]`).

## Picture
- Frame rate as an exact rational (24/1, 24000/1001, 25/1, 30000/1001…); 23.976 written as 24 is a finding `[PK]`.
- Resolution, sample aspect ratio, display aspect, active picture area and any letterbox per spec.
- Head and tail: e.g. 1 s of black at head and tail of an IMF package; non-subtitled picture; supplemental packages
  for redeliveries `[VP; S-GAP-10]`.
- Masters built from uncompressed sources, not from a compressed intermediate `[VP; S-PR2-01, S-GAP-10]`.
- Black frames, freezes, dropped or duplicated frames, field order, codec/bit depth/chroma per spec `[PK]`; shared test
  definitions exist in the EBU QC catalogue (vocabulary, not thresholds) `[VP; S-PR2-51]`.
- Levels: legal-range signal (narrow/full range as declared), no unintended clipping of blacks or whites `[PK]`.

## Timecode
- SMPTE ST 12-1:2014: drop-frame only at 30000/1001 (and 60000/1001); the DF flag must agree with the frame rate;
  start TC per spec (e.g. 00:59:… or 01:00:00:00 house conventions are spec values, not defaults); TC continuous across
  the programme `[PK; S-PR2-46 (snippet)]`.

## Timed text
| Rule | Value | Source |
|---|---|---|
| Interchange format | IMSC 1.2 (TTML2 profiles, text and image), W3C Rec. 2020-08-04 | `[VP; S-PR2-47]` |
| Event duration | min 5/6 s (20 frames at 24 fps), max 7 s | `[VP; S-GAP-16]` |
| Lines | ≤ 2 | `[VP; S-GAP-16]` |
| Characters per line (English US) | 42 | `[VP; S-GAP-16]` |
| Reading speed (English US) | 20 cps adult, 17 cps children's | `[VP; S-GAP-16]` |
| Gap between events | ≥ 2 frames | `[VP; S-GAP-16]` |
| Shot changes | snap to a shot change within 0.5 s | `[VP; S-GAP-16]` |
| Positioning | TTML positions in percentages | `[VP; S-GAP-16]` |
| Broadcast captions | CTA-608-E / CTA-708; FCC quality: accuracy, synchronicity, completeness, placement | `[PK; S-PR2-48 (snippet)]` |
| UK subtitles | BBC guidelines (reading rate ~160–180 wpm) | `[PK; S-PR2-53 (snippet)]` |

Per-language values differ; read the language's own style guide. Accuracy (wording) needs a reference script and is
not a D check; sync and completeness are.

## Photosensitivity (ITU-R BT.1702-3, 11/2023) `[VP; S-P3-tqc-02]`
- **Flash:** a pair of opposing luminance changes. Darker image < 160 cd/m²: harmful when the difference is ≥ 20 cd/m²
  (SDR and HDR). Darker image ≥ 160 cd/m² (HDR only): harmful when Michelson contrast > 1/17.
- **Red:** any transition to or from a saturated red is potentially harmful, irrespective of luminance.
- **Sequence not permitted** when *both* the concurrent flash area exceeds 25 % of the displayed screen *and* there are
  more than three flashes (six changes) in any one-second period. Flashes whose leading edges are ≥ 360 ms apart (50 Hz)
  or ≥ 334 ms (60 Hz) are acceptable. Fast cuts that make screen areas flash count as flashes. Sequences longer than
  5 s may carry risk even when compliant.
- **Patterns:** > 5 light-dark stripe pairs; harmful if stationary and > 40 % of screen, or moving/oscillating/
  reversing and > 25 % (informative guidance); smooth one-direction flow is exempt.
- **Measurement assumptions:** SDR peak white 200 cd/m², HLG 1 000 cd/m², PQ absolute (10 000 cd/m² scale).
- Automatic analysers help alert staff (Note 5); they do not by themselves guarantee compliance `[PK; S-PR2-50]`.
  Regional and distributor variants exist (Note 1); a distributor may require BT.1702-compliant testing for some
  content (e.g. animation) `[VP; S-GAP-10]`.
- Web/accessibility equivalent: WCAG 2.2 SC 2.3.1 "three flashes or below threshold" (relative luminance 10 %, darker
  < 0.80; 25 % of a 10° field) `[VP; S-P3-tqc-03]`.
- **Generated media:** generative flicker and light pulsing can create flashes nobody designed; run the PSE screen on
  every generated sequence, not only on titles and effects `[AI]`.

## Colour tags
- Declared primaries / transfer / matrix / range must equal the spec and the pipeline's declaration: BT.709-6 (SDR HD),
  BT.2020-2, BT.2100-3 (PQ/HLG) `[VP; S-PR2-42]`; SDR reference display BT.1886 gamma 2.4 at 100 cd/m² `[VP; S-GAP-09]`.
- HDR: mastering display and light-level metadata present when the spec requires them; Dolby Vision metadata version
  (4.0 accepted, 2.9 supported by one distributor) `[VP; S-GAP-09]`.
- A tag mismatch is a technical-execution defect (render settings), not a grading decision.

## Volatility
Every row carries its source id; re-check rows marked `[PK]`/`[OQ]` before treating them as blocking. When a spec
document is updated, record both versions and apply R-A1 (newest dated binding rule) inside the same authority.
