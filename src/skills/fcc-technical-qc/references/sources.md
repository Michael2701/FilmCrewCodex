# Sources

**Contents:** New sources read this session · Research sources used · Production evidence · Labels and gaps

## New sources read this session (Phase 3)
| Id | Source | URL | Accessed | Status | Used for |
|---|---|---|---|---|---|
| S-P3-tqc-01 | EBU R 128-2023 (v5.0, Nov 2023), *Loudness normalisation and permitted maximum level of audio signals* | https://tech.ebu.ch/docs/r/r128.pdf | 2026-11-25 | INSPECTED (full text, recommends g–v and history) | −23.0 LUFS target; ±1.0 LU only where not practically achievable; ±0.2 LU QC measurement tolerance; −1 dBTP max true peak in production, ±0.3 dB tolerance; LRA per Tech 3342; meter per BS.1770 eq. (7) + Tech 3341; supplements s1–s4; LUFS = LKFS. Upgrades the −1 dBTP value from `[PK]` (S-PR2-40) to `[VP]` |
| S-P3-tqc-02 | ITU-R BT.1702-3 (11/2023), *Guidance for the reduction of photosensitive epileptic seizures caused by television* | https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1702-3-202311-I!!PDF-E.pdf | 2026-11-25 | INSPECTED (Annex 1 Guidelines 1–2, Notes 1–6, Attachment 1, Annex 2 headings) | flash definition (20 cd/m² below 160 cd/m²; Michelson 1/17 above, HDR); saturated red; > 3 flashes/s and > 25 % area; 360/334 ms spacing; > 5 s caution; pattern thresholds 40 %/25 %; display assumptions 200 / 1 000 cd/m²; analysers "help alert" (Note 5); regional variants (Note 1). Upgrades S-PR2-50's BT.1702 part from SNIPPET |
| S-P3-tqc-03 | W3C, *Understanding SC 2.3.1: Three Flashes or Below Threshold* (WCAG 2.2) | https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html | 2026-11-25 | INSPECTED | web/accessibility flash thresholds (relative luminance 10 %, darker < 0.80, 0.006 sr ≈ 25 % of 10° field, red ratio ≥ 0.8) |

Attempted, not accessible: ATSC A/85:2026-07 PDF (HTTP 403), A/85:2013 PDF (404). A/85 stays `[PK; S-PR2-41]`.

## Research sources used (ids resolve in `research/04_SOURCE_CATALOG.md`)
| Claim | Source | Label |
|---|---|---|
| BS.1770-5 in force; earlier revisions superseded | S-PR2-39 | VP (index page) |
| EBU R 128 v5.0 publication facts | S-PR2-40 | VP |
| ATSC A/85 −24 LKFS anchor; FCC CALM basis | S-PR2-41 | PK (snippet) |
| BT.709-6 / BT.2020-2 / BT.2100-3 | S-PR2-42 | VP |
| SMPTE ST 12-1:2014 timecode, drop-frame | S-PR2-46 | PK (snippet) |
| IMSC 1.2 | S-PR2-47 | VP |
| CTA-608/708; FCC caption quality | S-PR2-48 | PK (snippet) |
| Ofcom PSE guidance; automated testing not a guarantee | S-PR2-50 | PK (snippet) |
| EBU QC test catalogue | S-PR2-51 | VP |
| BBC subtitle guidelines | S-PR2-53 | PK (snippet) |
| Distributor mix spec −27 LKFS dialogue-gated BS.1770-1, −2 dBTP, LRA, <15 % dialogue rule, 48 kHz/24-bit, stems, Lo/Ro | S-GAP-06 | VP |
| Distributor QC flag thresholds −1 dBTP, ±3 LU, two-step measurement | S-GAP-07 | VP |
| Fully filled M&E | S-GAP-08 | VP |
| BT.1886 SDR reference; DV versions | S-GAP-09 | VP |
| IMF: 1 s black head/tail, from uncompressed; PSE testing required for some content | S-GAP-10 | VP |
| Four QC types, three severity levels, fix notes, final say by the distributor | S-GAP-15 | VP |
| Timed-text rules (duration, lines, cpl, cps, gaps, shot changes, % positions) | S-GAP-16 | VP |
| QC operator role: report-don't-fix, severities, TC-stamped issues | 02B R-C7-02; S-PR2-54 | PK (snippet) |
| Metrics catalogue; metrics reject, humans accept; calibrate per project | `research/06` §3 | AR (policy), VP (metric papers S-AN-01, S-AN-13, S-AN-18) |
| Flow warping error must be paired with a perceptual measure | S-AN-18 | VP |
| Real-vs-generated detectors generalise poorly; not provenance | S-AN-29 | VP |
| Generative artefact classes and repair ladder | `research/06` §1.15, §1.19, §1.20 | AI / HY |

## Production evidence (ROOMS, single project)
`[P1:15 RM-G1, RM-G5, RM-G6, RM-H1, RM-E3, RM-E4, RM-PD3, RM-M2, RM-M4, RM-PR1, RM-PR5, RM-S1, RM-S2, RM-ED5]`;
requirements `[P1:15 RQ-03, RQ-11, RQ-13, RQ-14, RQ-15, RQ-18, RQ-21, RQ-25, RQ-26, RQ-27, RQ-30]`;
experience matrix `[P1:EXP OS-07, OS-13, OS-14, OS-15, OS-16, X-02, EXP-13-09]`; benchmarks BM-24, BM-25, BM-31
(`research/13` §3).

## Labels and gaps
- ATSC A/85 tolerance and true-peak values are not verified; the 2026 revision's changes are unknown `[OQ]`.
- Ofcom's own guidance page remained inaccessible; BT.1702-3 is the verified basis.
- Theatrical calibration (SMPTE RP 200, X-curve) not researched `[OQ]`.
- Sampling density for generative screens ("every 6 frames") is a hypothesis `[HY]`; calibrate per project.
