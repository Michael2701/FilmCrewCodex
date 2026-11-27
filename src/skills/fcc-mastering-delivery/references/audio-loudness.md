# Audio deliverables and loudness targets (T3, dated)

**Contents:** Audio deliverables · Loudness table per platform · How to write a loudness line · Integrity ·
Checks (MDL-A) · Evidence

Dated 2026-11-25. Each value carries its source id and the standard revision. A recipient document overrides this
table; when no document exists, values here are *information only* and every line is UNKNOWN until the recipient
confirms.

## Audio deliverables
| Item | What | Rules | Source |
|---|---|---|---|
| Printmaster | Final mix per format (theatrical, near-field 5.1/2.0, immersive) | Layout per spec; Lo/Ro preferred and mono-compatible; fold-down per BS.775-1 with LFE muted | `[VP; S-GAP-06]` |
| Stems (DME) | Dialogue, music, effects | Stems sum to the printmaster (null test) | `[VP; S-GAP-06]` `[AR; 02B R-C3-07 Ver]` |
| M&E | Music and effects without dialogue | **Fully filled**: ambiences and Foley fill where dialogue carried them; levels mirror the final mix; immersive M&E plus a 5.1 re-render; dialogue beds carry no language | `[VP; S-GAP-08]` |
| AD mix / AD stem | Description narration mixed with programme, or the narration alone | AD stems delivered without programme audio; AD fits dialogue gaps | `[PK; S-PR2-07 (snippet)]` |
| Dubbed mixes | Language versions mixed against the M&E | M&E must be fully filled first | `[PK; S-PR2-56 (snippet)]` |
| Format | Sample rate and bit depth per spec (e.g. 48 kHz / 24-bit) | | `[VP; S-GAP-06]` |

## Loudness table per platform
| Platform / standard | Version (date) | Target | Tolerance | Max true peak | Method | Source |
|---|---|---|---|---|---|---|
| Measurement algorithm ITU-R BS.1770 | **BS.1770-5 (11/2023)** in force; earlier revisions superseded | — | — | true-peak meter defined | K-weighted, gated | `[VP; S-PR2-39]` |
| EBU R 128 (European broadcast) | **v5.0 (2023-11-21)**; v4.0 Aug 2020 | −23.0 LUFS programme | ±1.0 LU only where the target is not practically achievable (e.g. live); QC measurement tolerance ±0.2 LU | −1 dBTP (production) | whole programme, BS.1770 with EBU Tech 3341 meter; LRA per Tech 3342 | `[VP; S-PR2-40]`; detail `[VP; S-P3-tqc-01]` |
| ATSC A/85 (US DTV; FCC CALM basis) | **A/85:2013** (FCC-incorporated); A/85:2026-07 revision (2026-07-08), content not read | −24 LKFS, dialogue anchor | not verified | not verified | BS.1770 | `[PK; S-PR2-41 (snippet)]` |
| Streaming distributor mix spec (Netflix) | **OC-1-6 (2024-10-29)** | −27 LKFS dialogue-gated | ±2 LU | **−2 dBTP** near-field programme (limiter suggestion −2.3 dBFS TP) | **BS.1770-1 dialogue-gated** (speech gating); titles with < 15 % dialogue: programme −24 LKFS ±2 LU per BS.1770-3/-4; LRA best practice 4–18 LU programme, dialogue ≤ 10 LU | `[VP; S-GAP-06]` |
| Same distributor, QC flag thresholds | change log 2021-02-02 → 2024-04-30 | −27 ±3 dialogue-gated, else −24 ±3 | ±3 LU | −1 dBTP printmaster and M&E (no loudness requirement for M&E) | two-step: dialogue-gated (BS.1770-1) first, then programme (BS.1770-4/-3/-2); flag only if both fail | `[VP; S-GAP-07]` |
| Same distributor, theatrical mix | OC-1-6 | no LKFS target | — | up to 0 dBTP | — | `[VP; S-GAP-06]` |
| Other streaming / online video / festival | not inspected | UNKNOWN | UNKNOWN | UNKNOWN | obtain the current document | gap |
| Audio-only streaming (AES TD1008 / AES77-2023) | identified, not read | — | — | — | — | gap |

Rules of use: build to the **mix target**; the QC flag is the recipient's tolerance, not a target (`MDL-A2`). LUFS =
LKFS. Never convert between platforms by rule of thumb; each deliverable gets its own measured mix or a documented,
measured normalisation.

## How to write a loudness line
```
audio.loudness: {target: -27, unit: LKFS, tolerance_lu: 2, method: "dialogue-gated", standard: "ITU-R BS.1770",
                 standard_version: "BS.1770-1", true_peak_max_dbtp: -2, lra_lu: "4-18 (best practice)",
                 source: S-GAP-06, spec_version: "OC-1-6 (2024-10-29)"}
```
A line without method or standard version is UNKNOWN (`MDL-A1`); fcc-technical-qc measures by the named method.

## Integrity
- After every render, compare the delivered audio with the mix: sample-identical or within a measured tolerance;
  dropouts and silence are failures `[P1:EXP OS-13]` (CK-38.D3, `[P1:15 RQ-30]`, BM-31).
- Sound cues are bound to picture versions; a picture change after mix invalidates dependent cues and the AD script
  timing `[P1:15 RM-S4, RQ-16]`.
- Level judgements need a reference (measured target, masking check), not successive impressions `[P1:15 RM-S3]`.

## Checks
| Id | Check | Class |
|---|---|---|
| MDL-A1 | Every loudness line has target, unit, tolerance, method, standard + version, true-peak max, source | D |
| MDL-A2 | Mix target is the build target; QC flag threshold recorded separately | D |
| MDL-A3 | Stems sum to the printmaster; M&E fully filled and dialogue-free (QC measures) | D/M |
| MDL-A4 | Render integrity per render (QC TQC-A5) | D |

## Evidence
Re-recording mixer and loudness `[VP; 02B R-C3-07, S-GAP-06, S-GAP-07]`; standards table `[VP; S-PR2-39, S-PR2-40]`,
`[PK; S-PR2-41]`; R 128 detail read by fcc-technical-qc this phase (S-P3-tqc-01, listed in
`docs/implementation/SOURCES_P3.md`).
