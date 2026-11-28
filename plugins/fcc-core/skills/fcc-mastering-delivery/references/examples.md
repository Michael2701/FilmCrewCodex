# Worked examples

**Contents:** 1 Festival short, DCP and file (fictional) · 2 Broadcast documentary, EBU R 128 with SDH and AD
(fictional) · 3 Streaming feature with a dub (fictional) · 4 Generated drama, English only (evidence case, generic
wording) · 5 Not changing an approved decision

## 1. "Lantern Weather" (fictional, 14-min animated-and-generated fable, festival circuit)
**Schedule.** Festival A requires a DCP (SMPTE, 2K flat, 24/1 fps, 5.1, English subtitles burned off — separate
subtitle track) and a screener file; spec document "Tech Requirements 2027" v2, 2026-09-14. Festival B: ProRes file
only, stereo, no loudness spec stated.
**Checklist rows.** D01 DCP OV (SMPTE) + D02 DCP VF with English subtitles as a separate track (VF uses the OV's
picture) `[VP; S-P3-mdl-03]`; D03 screener; D04 ProRes file for B; D05 subtitles (IMSC 1.2 for the file; the DCP
subtitle track per festival spec); D06 provenance/AI-use disclosure package (fcc-provenance-consent); D07 archive.
**Loudness.** Festival A: theatrical, calibrated room, no LKFS target in its document → line `UNKNOWN: no LKFS
target; theatrical reference level per festival`, written question sent. Festival B silent → `UNKNOWN`; house default
offered as information only (EBU R 128 v5.0 −23.0 LUFS, −1 dBTP), not as PASS.
**PSE.** Generated sequences pulse in the storm scene → PSE screen scheduled for every reel (BT.1702-3), not just the
titles `[VP; S-P3-tqc-02]`.
**Hand-off.** Spec lines to fcc-technical-qc; owner decides which festivals receive what (distribution choice).

## 2. "The Glass Orchards" (fictional, 52-min documentary, European public broadcaster)
**Spec.** Broadcaster delivery document v7 (2026-03-01) citing EBU R 128 v5.0: −23.0 LUFS, −1 dBTP, ±0.2 LU QC
tolerance; 25/1 fps; BT.709; subtitles EBU-TT-D/IMSC; SDH required; AD required.
**Audio.** Printmaster stereo + 5.1, stems DME, fully filled M&E for international sales `[VP; S-GAP-08]`; AD mix and
AD stem without programme audio `[PK; S-PR2-07]`.
**AD.** Script written from the locked cut: objective, present tense, no description over the interviewee's key line,
on-screen archive captions read aloud once a pattern is set `[VP; S-P3-mdl-02]`. AD narrator: a human voice actor,
consent and contract on file; a synthetic narrator was considered and dropped because consent scope covered English
only and the broadcaster wanted Welsh AD as well (MDL-L1).
**Captions/SDH.** From the as-recorded transcript (names glossary), cue sheet as the source of sound cues, placement
above lower thirds (no overlap with burned-in text) `[VP; S-P3-mdl-01]`.
**QC round trip.** QC reported −23.3 LUFS → fcc-sound remixed; re-QC PASS. Status `ready-for-owner`; owner delivers.

## 3. "Harbour of Salt" (fictional, 104-min 1920s port thriller, streaming platform, Spanish dub)
**Spec.** Distributor mix spec OC-1-6 (2024-10-29) and QC flag article; IMF App 2E; timed-text guide (accessed
2026-11-24) `[VP; S-GAP-06, S-GAP-07, S-GAP-10, S-GAP-16]`.
**Loudness lines.** Printmaster near-field 5.1: −27 LKFS ±2 LU dialogue-gated (BS.1770-1), TP ≤ −2 dBTP (mix target),
flag −1 dBTP recorded separately; LRA 4–18 LU best practice.
**Masters.** IMF from the grading timeline (HDR PQ, DV 4.0 metadata, SDR trim) with 1 s black head/tail, non-subtitled
picture; textless tail; supplemental IMP planned for redeliveries `[VP; S-GAP-09, S-GAP-10]`.
**Dub.** Spanish dub with human voice cast against the fully filled M&E; one character's voice is a consented synthetic
voice of a real actor → consent ref CON-0007 checked for language "es" and use "dub" (MDL-L1). Visual re-sync not
proposed: canon policy P-11 bans mouth edits.
**Result.** QC: TP −1.6 dBTP → passes the flag, misses the mix target → fcc-sound re-limits; re-QC PASS. Owner
receives the checklist, QC reports and provenance package; publication remains the owner's decision.

## 4. Generated domestic drama (evidence case from the reference production, generic wording)
English only, so localization rows are `n/a: single language (canon)`. The render integrity lesson applies directly:
a render lost 32 ms of audio while the mix was intact `[P1:EXP OS-13]`; every render row in the checklist carries a
QC report id on its own hash, and the archive manifest includes the generation records, the locked reference packs,
signed consent records (or `identities: []`) and the decision log snapshot (newest-wins history included)
`[P1:15 RQ-30, RQ-34]`. A bed level judged by ear moved −34 → −45 dBFS over three rounds `[P1:15 RM-S3]`: the
checklist fixes loudness lines before the final mix.

## 5. Not changing an approved decision
The director approved a 2.39:1 framing (decision D-31, 2026-10-20). A platform recommends 16:9 full-frame. The skill
does not reframe: it lists the platform's requirement, notes letterboxed 2.39:1 inside the 16:9 container as compliant
if the spec allows it, and if not, writes an owner question with both texts. Reframing would be an F3 against D-31.
