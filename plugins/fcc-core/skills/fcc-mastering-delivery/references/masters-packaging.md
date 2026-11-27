# Deliverables schedules, masters and packaging

**Contents:** Deliverables schedule · Master types · Mezzanine and build rules · IMF concepts · DCP concepts ·
Broadcast and streaming files · Colour and HDR · Checks (MDL-S, MDL-V) · Evidence

Values here are **T3**: standards with versions, dated 2026-11-25. The recipient's document always wins; re-verify
before each delivery.

## Deliverables schedule
A deliverables schedule is the contract between production and recipient: every item the recipient expects, its
spec, due date and acceptance route. Turning it into a checklist is spec-to-checklist compilation, the most
automatable part of the job `[AI; 02B R-C7-01]`. Rules:
- One row per deliverable and version (language, territory, edit, HDR/SDR, textless).
- Each row cites the spec document by **source, version and date** (`MDL-S1`); a row without them is UNKNOWN.
- Spec compliance is binary; anything ambiguous gets clarified in writing with the recipient `[PK; 02B R-C7-01]`.
- The mastering operator is the technical gatekeeper who may block a non-compliant package; the recipient accepts or
  rejects `[PK; 02B R-C7-01]`. Here the owner sends; this skill prepares.

Typical items (select by recipient): picture masters (graded, textless), mezzanine or package (IMF IMP, DCP, broadcast
MXF, streaming file), printmaster, stems (dialogue, music, effects), fully filled M&E, AD mix and script, captions/SDH,
subtitles per language, dubbed mixes, metadata, artwork, music cue sheet, QC reports, provenance and AI-use disclosure
package, archive package `[PK; 02B C7 defaults]` `[VP; S-PR2-01]`.

## Master types
| Master | What | Why keep it | Source |
|---|---|---|---|
| NAM (non-graded archival master) | Conformed picture, ungraded | Re-grade and re-version later | `[VP; S-PR2-01]` (2017, historic basis) |
| GAM (graded archival master) | Graded, in the working colour space | Re-derive display masters | `[VP; S-PR2-01]` |
| VDM (video display master) | Graded for a display target (SDR BT.709/BT.1886; HDR PQ) | Source of deliverables | `[VP; S-PR2-01, S-GAP-09]` |
| Textless | Picture without burned-in titles/subtitles (or textless sections at the tail) | Localization, trailers | `[PK; 02B C7 defaults]` |

## Mezzanine and build rules (`MDL-V2`)
- Build from an uncompressed master or the grading timeline, never from a compressed intermediate `[VP; S-PR2-01,
  S-GAP-10]`. One distributor names 16-bit TIFF for HDR and DPX for SDR as acceptable uncompressed mezzanines
  `[VP; S-GAP-10]`.
- Generated shots enter the master as their accepted versions by hash, after technical normalisation into the managed
  pipeline (fcc-color). A compressed generator output is a source, not a mezzanine; do not re-encode it more than the
  pipeline requires `[AI]`.
- Frame rate is an exact rational per deliverable (24/1, 24000/1001, 25/1) `[PK]`; a conversion is its own process
  with QC, never a re-label.

## IMF concepts (SMPTE ST 2067)
- Component-based mastering: one set of track files and many versions expressed as Composition Playlists (CPL), with
  Output Profile Lists (OPL); plug-ins for immersive audio (IAB) and timed text `[VP; S-PR2-44]`.
- One distributor's profile: App 2E per ST 2067-21:2016/2020/2023, IAB per ST 2067-201; **supplemental IMPs** for
  redeliveries; long-play; 1 s of black at head and tail; non-subtitled picture `[VP; S-GAP-10]`.
- App 5 (ACES) serves archival masters `[VP; S-PR2-44]`.
- Validate packages before delivery with a reference validator (e.g. the open-source Photon) `[VP; S-PR2-10]`; a
  validator checks structure, not picture quality.

## DCP concepts (theatrical)
- A DCP is the set of files sent to a cinema; it may not contain a complete film. A Composition Playlist (CPL) orders
  the track files; a Packing List lists the files; MXF track files carry one essence each (picture, sound, subtitle,
  caption) `[VP; S-P3-mdl-03]`.
- **OV** (original version: complete composition) vs **VF** (version file: partial composition that uses an OV's track
  files, e.g. a subtitle or alternate language) `[VP; S-P3-mdl-03]`.
- **Interop** (early implementation) vs **SMPTE DCP** (standardised) `[VP; S-P3-mdl-03]`; standards ST 428-1:2019
  (DCDM), ST 429-2 (2009, Am1 2018) packaging, ST 430-1:2017 (KDM) `[PK; S-PR2-45 (snippet)]`.
- Encrypted DCPs need a KDM per target device `[VP; S-P3-mdl-03]`; key delivery is a distribution decision (owner).
- Naming follows the ISDCF Digital Cinema Naming Convention, a living document; some distributors require it for CPL
  names `[VP-s; S-P3-mdl-04]`.
- Theatrical audio calibration (SMPTE RP 200, X-curve) was not researched `[OQ]`.

## Broadcast and streaming files
- UK broadcast: AMWA AS-11 UK DPP MXF with DPP QC `[PK; S-PR2-49 (snippet)]`.
- Streaming: the platform's own spec; file or IMF. Online video platforms without an inspected spec → UNKNOWN; obtain
  the current document.

## Colour and HDR (fcc-color builds; this skill packages)
BT.709-6 SDR, BT.2020-2, BT.2100-3 PQ/HLG `[VP; S-PR2-42]`; SDR reference BT.1886 gamma 2.4 at 100 cd/m²; HDR grade
first, then Dolby Vision analysis and SDR trim; DV metadata 4.0 accepted, 2.9 supported (one distributor)
`[VP; S-GAP-09]`. Tags in the file must equal the pipeline's declaration.

## Checks
| Id | Check | Class |
|---|---|---|
| MDL-S1 | Each deliverable cites spec source, version and date | D |
| MDL-S2 | Required deliverable not dropped without an owner waiver record | D |
| MDL-V1 | Frame rate exact rational; resolution, colour encoding per spec line | D |
| MDL-V2 | Built from the uncompressed master/grading timeline (lineage in the registry) | D |
| MDL-V3 | One master or CPL per version; textless and supplemental packages listed | D |

## Evidence
Role and pipeline `[PK; 02B R-C7-01, C7 defaults]`; standards and distributor specs as cited; DCP terms
`[VP; S-P3-mdl-03]`.
