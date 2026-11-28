# Sources

**Contents:** New sources read this session · Research sources used · Production evidence · Labels and gaps

All standards are T3: each value in this skill carries version and date. Re-verify before each delivery.

## New sources read this session (Phase 3)
| Id | Source | URL | Accessed | Status | Used for |
|---|---|---|---|---|---|
| S-P3-mdl-01 | 47 CFR §79.1 (closed captioning of video programming), via Cornell LII | https://www.law.cornell.edu/cfr/text/47/79.1 | 2026-11-25 | INSPECTED ((j)(2), (k)(1), (a) definitions) | four caption quality dimensions: accuracy, synchronicity, completeness, placement; offline captioning presumed for prerecorded programmes; best-practice categories. Upgrades the FCC part of S-PR2-48 from SNIPPET |
| S-P3-mdl-02 | DCMP, *Description Key*: "How to Describe" | https://dcmp.org/learn/descriptionkey/617 | 2026-11-25 | INSPECTED (How to Describe page; index page summaries) | objective description, present tense, pauses, not over essential audio, time-limited description, on-screen text and subtitled speech, tone. No version/date shown (guidelines originated 2006) |
| S-P3-mdl-03 | Cinepedia, *Packaging Basics / terminology* | https://cinepedia.com/?p=763 | 2026-11-25 | INSPECTED | DCP, composition, CPL, packing list, MXF track files, reels, OV vs VF, Interop vs SMPTE, KDM, TDL. No page date (© 2016–2026) |
| S-P3-mdl-04 | ISDCF Digital Cinema Naming Convention (registry pages) | https://isdcf.com/dcnc/ | 2026-11-25 | SNIPPET (direct fetch redirected; search results only) | the convention is a living document; some distributors require it for CPL names; field order not verified |
Attempted, not accessible: eCFR (bot redirect, replaced by LII); AES TD1008 PDF (HTTP 403; AES77-2023 is paywalled).

## Research sources used (ids resolve in `research/04_SOURCE_CATALOG.md`)
| Claim | Source | Label |
|---|---|---|
| BS.1770-5 (11/2023) in force | S-PR2-39 | VP (index page) |
| EBU R 128 v5.0 (2023-11-21): −23 LUFS, −1 dBTP | S-PR2-40; detail S-P3-tqc-01 (read by fcc-technical-qc this phase) | VP |
| ATSC A/85:2013 −24 LKFS anchor; A/85:2026-07 revision | S-PR2-41 | PK (snippet) |
| Streaming mix spec OC-1-6 (2024-10-29): −27 LKFS dialogue-gated BS.1770-1; < 15 % dialogue → −24 programme; −2 dBTP; LRA; layouts; stems | S-GAP-06 | VP |
| QC flag thresholds −1 dBTP / ±3 LU; two-step measurement (change log 2021-02-02 → 2024-04-30) | S-GAP-07 | VP |
| Fully filled M&E; immersive M&E + 5.1 re-render | S-GAP-08 | VP |
| HDR/SDR mastering, BT.1886 reference, DV 4.0/2.9 | S-GAP-09 | VP |
| IMF App 2E, IAB, uncompressed mezzanine, supplemental IMPs, 1 s black, non-subtitled picture | S-GAP-10 | VP |
| VFX archival assets | S-GAP-13 | VP |
| Data management 3-2-1, hashes, ASC MHL | S-GAP-03; S-PR2-32 | VP |
| Three QC severity levels; distributor's final say | S-GAP-15 | VP |
| Timed-text rules | S-GAP-16 | VP |
| IMSC 1.2 (2020-08-04) | S-PR2-47 | VP |
| CTA-608-E / 708-E | S-PR2-48 | PK (snippet) |
| BBC subtitle guidelines | S-PR2-53 | PK (snippet) |
| AS-11 UK DPP | S-PR2-49 | PK (snippet) |
| SMPTE ST 2067 overview; App 5 ACES | S-PR2-44 | VP (overview) |
| Photon validator | S-PR2-10 | VP |
| DCP standards ST 428/429/430 | S-PR2-45 | PK (snippet) |
| BT.709-6 / BT.2020-2 / BT.2100-3 | S-PR2-42 | VP |
| NAM/GAM/VDM; archive categories; build from uncompressed | S-PR2-01 (2017 v2.1, historic basis) | VP |
| AD conventions; AD stems without programme audio | S-PR2-07 | PK (snippet) |
| Dubbing workflow | S-PR2-56 | PK (snippet) |
| PSE BT.1702-3 | S-P3-tqc-02 (fcc-technical-qc) | VP |
| C2PA 2.5 (Oct 2026), TTML/WebVTT embedding; ingredients | S-GAP-25, S-AN-43 | VP |
| Performer consent for digital alteration | S-AN-54 | VP |
| Mastering, QC, localization, accessibility, archive roles | 02B R-C7-01…06 | PK / AR |
| Generation record, reproducibility, provenance, consent scope | `research/06` §1.22–1.24, §4, §7 | AR / AI |

## Production evidence (single production)
`[P1:15 RM-S3, RM-S4, RM-M2, RQ-02, RQ-16, RQ-18, RQ-21, RQ-24, RQ-30, RQ-34]`; `[P1:EXP OS-02, OS-13, X-01, X-17,
EXP-11-08]`; benchmarks BM-24, BM-31. The reference production delivered English only and never reached distribution; localization and
packaging rest on research sources, not on that production.

## Labels and gaps
- Distributor AD style guide not found (S-PR2-07 SNIPPET); DCMP is the verified AD basis.
- ATSC A/85 values and the 2026 revision unverified `[OQ]`; theatrical calibration (RP 200, X-curve) not researched.
- Online-video and festival loudness specs not inspected: UNKNOWN until the recipient supplies them.
- DCP and ST 2067 texts paywalled: version facts `[VP]`, technical detail `[PK]`.
- No capability names exist for packaging (IMF/DCP build) or package validation (`runtime/capabilities.json` v0.1.0);
  the skill reports `MISSING`.
