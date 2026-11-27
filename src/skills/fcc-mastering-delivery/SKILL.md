---
name: fcc-mastering-delivery
description: "Mastering and delivery: deliverables schedules, masters, IMF/DCP, stems, delivery loudness targets, captions/SDH, audio description, localization, archive. Use when preparing what leaves the production. Not for measuring QC (see fcc-technical-qc)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-capabilities,fcc-production-records,ck-sound-music"
  fcc-foundation-version: "0.1.0"
---

# Mastering and delivery

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). The recipient's dated deliverables spec governs every value; this skill compiles it and never rewrites it.
Never edit canon, approvals or owner records; write a change request. Inside a valid delegation, build and package;
publication, release, distribution choices, waivers and disclosure wording are reserved to the owner (fcc-authority).

## Scope
Deliverables schedules per recipient; masters (ungraded, graded, display, textless), mezzanine, IMF and DCP concepts
and broadcast/streaming files; audio deliverables (printmaster, stems, M&E) and loudness targets per platform; captions,
SDH, subtitles and timed text; audio description; localization needs (subtitles, dubbing, voice consent scope);
accessibility; archive packages; QC hand-off. Not: measuring compliance (fcc-technical-qc), the mix (fcc-sound), the
grade and HDR trims (fcc-color), consent and AI-use disclosure decisions (fcc-provenance-consent), the cut and
conform (fcc-editing), shot repair (fcc-vfx-supervision).

## Required inputs
- **Recipient spec(s)**: distributor, broadcaster, platform or festival documents with version and date. Missing →
  `UNKNOWN: no deliverable spec`; prepare from `references/audio-loudness.md` house defaults marked *information
  only*, list the gap, ask for the document. Never guess a platform value.
- **Locked picture** (EDL/timeline with asset hashes), **accepted mix** and stems, **approved look** (graded masters).
- **Locked dialogue** (screenplay or as-recorded transcript) for captions, subtitles and AD timing.
- **Consent and provenance records** (fcc-provenance-consent) for every likeness or voice, including dub and AD voices.
- **Project canon policies** (e.g. banned visual re-sync), language list, territories.

## Output contract
- **Deliverables checklist** (`assets/templates/deliverables_checklist.yaml`, schema `fcc.deliverables_checklist@1`):
  per deliverable — spec source + version + date, format, video spec, audio and loudness spec (target, unit,
  tolerance, method, standard + version, true-peak max), timed text, language, consent refs, QC report id + verdict +
  hash, status. Publication block fixed to `reserved-owner`.
- **Archive manifest** (`assets/templates/archive_manifest.yaml`, schema `fcc.archive_manifest@1`): every item by
  category, path, sha256 and version; storage copies, media types, off-site, hash algorithm.
- **Spec lines** handed to fcc-technical-qc (its `spec_lines.json` format).
Validate both with `scripts/check_delivery.py`. Units: LUFS/LKFS, LU, dBTP, Hz, bits, pixels, fps as an exact
rational, seconds, characters per line, characters per second. Every standard value carries its version and date (T3).

## Core decisions
| Decision | Default and why | Evaluate / if it fails |
|---|---|---|
| Which spec governs | The recipient's own dated document, per deliverable; conflicting versions → newest dated (R-A1); ambiguity → written question to the recipient `[PK; 02B R-C7-01]` | `MDL-S1`; no spec → UNKNOWN |
| Loudness target | Take target, method and standard revision from the spec line; a streaming spec may pin dialogue-gated BS.1770-1 although BS.1770-5 is in force `[VP; S-GAP-06, S-PR2-39]` | `MDL-A1`; method missing → UNKNOWN |
| Mix target vs QC flag | Build to the stricter mix target (e.g. −2 dBTP near-field), not the wider QC flag (−1 dBTP) `[VP; S-GAP-06, S-GAP-07]` | `MDL-A2` |
| Master source | Build packages from the uncompressed master or grading timeline, never from a compressed file `[VP; S-PR2-01, S-GAP-10]` | `MDL-V2` |
| Versions | One master per version (territory, edit, textless, HDR/SDR); supplemental packages for redeliveries `[VP; S-GAP-10]` | `MDL-V3` |
| Timed text | Text from the locked dialogue; format and profile per spec (IMSC 1.2 when unspecified); per-language style rules `[VP; S-PR2-47, S-GAP-16]` | `MDL-T1`; QC measures |
| Accessibility scope | SDH and AD when the recipient or regulation requires them; AD describes, never interprets `[VP; S-P3-mdl-02]`; caption quality = accuracy, synchronicity, completeness, placement `[VP; S-P3-mdl-01]` | `MDL-X1` |
| Localization | Dubs need a fully filled M&E and voice consent covering language and use; visual re-sync only if project policy allows `[VP; S-GAP-08]` `[AR; 06 §4]` `[P1:EXP X-01]` | `MDL-L1`; no consent → stop that deliverable |
| Archive | Keep what lets the film be re-versioned and re-proven: ungraded and graded masters, stems and M&E, projects, timed text, generation records, provenance and consent records, QC reports `[VP; S-PR2-01, S-GAP-13]` `[AI; 06 §1.22–1.24]` | `MDL-R1…R3` |
| QC and acceptance | Every deliverable goes to fcc-technical-qc by hash; QC PASS is not acceptance; delivery and publication are the owner's `[P1:15 RQ-21]` | `MDL-Q1`, `MDL-P1` |

## Gotchas
- **Renders drop what the mix has.** A render lost 32 ms of audio while the mix was intact `[P1:EXP OS-13]`. Every
  render goes back to QC against the mix (CK-38.D3, `[P1:15 RQ-30]`).
- **"Latest standard" is not the spec.** Measure and label with the revision the spec names `[VP; S-GAP-06]`.
- **The QC flag is not the mix target.** A distributor's −1 dBTP flag is deliberately wider than its −2 dBTP mix
  spec `[VP; S-GAP-07]`.
- **A target without a method is ambiguous.** "−24" means different things dialogue-gated and programme-gated.
- **Specs move.** Distributor pages change and sit behind portals `[VP; 02B R-C7-01 AIL]`; record version, date and
  access date per line and re-check before each delivery.
- **Levels judged by ear drift.** A background bed went −34 → −40 → −45 dBFS over three owner rounds without a
  reference `[P1:15 RM-S3]`. Deliver to measured targets.
- **Archiving only the display master** loses the ability to regrade and re-version `[PK; 02B R-C7-06]`; for generated
  films, losing generation records loses the provenance trail `[AI; 06 §1.24]`.
- **A tool change silently drops checks.** Carry every checklist line across a new packaging tool or have the owner
  retire it `[P1:15 RQ-18, RM-M2]`.
- **Voice consent has a language scope.** A dub in a cloned voice is a new use `[AR; 06 §4]`; a project may also ban
  visual re-sync of mouths `[P1:EXP X-01]`.
- **"Accepted" needs a name.** Agent picks were once reported as accepted clips `[P1:EXP OS-02, X-17]`. Only the owner
  delivers, waives or publishes.
- **M&E with dialogue in it** breaks every dub `[VP; S-GAP-08]`.

## Procedure
1. **Compile the schedule**: one checklist row per deliverable from each recipient document (source id, version, date).
   Resolve conflicts by R-A1; list ambiguities as written questions.
2. **Plan masters and versions** (`references/masters-packaging.md`): source master per version, textless, HDR/SDR,
   head/tail, packaging (IMF, DCP, file).
3. **Plan audio** (`references/audio-loudness.md`): layouts, printmaster, stems, M&E, AD mix; loudness lines with
   method and standard revision. Hand the targets to fcc-sound before the final mix, not after.
4. **Plan timed text, accessibility and localization** (`references/timed-text-access-localization.md`): captions/SDH,
   subtitles per language, AD script; consent refs for every voice; policy check for visual re-sync.
5. **Build** through capabilities: `edit.render` for masters and files, `audio.mix` renders by fcc-sound,
   `asset.register` for every output with lineage. Packaging or validation tools not bound → `MISSING <capability>`,
   named manual step (fcc-capabilities).
6. **Hand to QC**: compile spec lines for fcc-technical-qc per deliverable, by hash; record report id and verdict.
7. **Correct**: route each QC fail to its earliest artifact (mix → fcc-sound; tags, rate, size → render preset;
   captions → timed-text author; picture → fcc-color/fcc-vfx-supervision), re-render, re-QC every line the fix touches.
8. **Archive manifest** (`references/archive.md`), hashed; storage copies recorded.
9. **Self-check**: `python3 -I ${CLAUDE_SKILL_DIR}/scripts/check_delivery.py <checklist> [<manifest>]` exits 0; every value has its
   source and version; no deliverable marked delivered without an owner record. Hand off: request owner acceptance and
   the publication decision with the checklist, QC reports and the provenance package; publish nothing.

## Reference map
- Read `references/masters-packaging.md` for deliverables schedules, master types, mezzanine, IMF and DCP concepts.
- Read `references/audio-loudness.md` for audio deliverables and the dated loudness table per platform.
- Read `references/timed-text-access-localization.md` for captions/SDH, subtitles, AD, localization and consent scope.
- Read `references/archive.md` when building the archive package and manifest.
- Read `references/failure-modes.md` when a delivery is rejected or a QC fail keeps returning.
- Read `references/examples.md` for worked checklists (festival short, broadcast documentary, streaming feature).
- Read `references/sources.md` for claim-to-source mapping, versions and gaps.

## Collaboration
- **fcc-technical-qc** measures every deliverable against the spec lines compiled here and reports per line.
- **fcc-sound** owns the mix, stems, M&E and AD mix to the loudness lines; **fcc-color** owns graded masters, HDR/SDR
  trims and colour tags; **fcc-editing** owns conform and the locked EDL.
- **fcc-provenance-consent** owns consent coverage, the provenance package and AI-use disclosure; this skill lists them
  as deliverables and archive items. **fcc-vfx-supervision** fixes picture defects found in mastering.
