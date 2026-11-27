# Failure modes of mastering and delivery

**Contents:** Table (failure → signature → diagnosis → correction → evidence) · Diagnostic order

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Wrong loudness method | Own meter passes; recipient rejects by > 1 LU on speech-light material | Programme vs dialogue-gated, or the wrong BS.1770 revision | Method and revision in every loudness line; QC by that method | `[VP; S-GAP-06, S-GAP-07]` |
| Built to the flag, not the target | Mix at −1.5 dBTP "passes" but misses the −2 dBTP mix spec | Two thresholds in two documents | Build to the mix target; record the flag separately | `[VP; S-GAP-06, S-GAP-07]` |
| Render drops audio | Deliverable has a dropout the mix does not | Render path not compared with the mix | Integrity check after every render; re-render | `[P1:EXP OS-13]`, `[P1:15 RQ-30]` |
| Package built from a compressed file | Banding, softness; recipient rejects the master | Lineage skipped the uncompressed master | Rebuild from the grading timeline or uncompressed mezzanine | `[VP; S-PR2-01, S-GAP-10]` |
| Wrong rate or tags | 23.976 written as 24; colour tag "unspecified" | Render preset, decimal rates | Exact rationals; tags equal the pipeline declaration | `[PK; 02B R-C7-01 Err]` |
| Missing textless / version | Localization cannot start; redelivery | Schedule not compiled per version | One row per version; supplemental packages | `[VP; S-GAP-10]` |
| M&E with dialogue or holes | Dubs carry original language; gaps where dialogue carried Foley | M&E not fully filled | Fill effects and ambience; QC dialogue-free | `[VP; S-GAP-08]` |
| Stale spec | Delivered to last year's values | Spec page changed; no version/date recorded | Version and access date per line; re-verify before delivery | `[VP; 02B R-C7-01 AIL]`, `[P1:15 RQ-24]` |
| Captions out of sync after a late picture change | Drift from a reel onwards | Timed text not bound to the picture version | Bind to picture version; regenerate and re-QC | `[P1:15 RM-S4, RQ-16]` |
| Captions miss sound cues / cover text | SDH incomplete; text over burned-in titles | No cue-sheet pass; placement unchecked | Cue sheet as SDH source; placement rule | `[PK; 02B R-C7-04]`, `[VP; S-P3-mdl-01]` |
| Interpretive AD | AD tells what characters feel | Describer interprets | Objective, present tense, what is on screen | `[VP; S-P3-mdl-02]` |
| AD steps on dialogue | Description masks lines | Gap analysis skipped | Fit gaps; speak over only the least consequential audio | `[VP; S-P3-mdl-02]` |
| Dub outside consent scope | Cloned voice in a language the consent does not cover | Consent scope not checked per language | Block the deliverable; fcc-provenance-consent | `[AR; 06 §4]` |
| Banned re-sync reintroduced | Lip-synced dub on mouths the project banned | Policy not read | Read canon policy; audio-only dub or subtitles | `[P1:EXP X-01]` |
| Archive of display masters only | Cannot regrade or re-version | NAM/GAM, projects, stems not kept | Archive categories per `archive.md` | `[PK; 02B R-C7-06]`, `[VP; S-PR2-01]` |
| Generation records lost | Cannot show which inputs made a shot | Recipe not captured at creation | Capture at creation; archive with hashes | `[AR; 06 §1.24]` |
| Checks lost in a tool change | New packager skips a line the old flow enforced | Method regression | Carry every line over or have the owner retire it | `[P1:15 RQ-18, RM-M2]` |
| Delivery claimed without owner | Status "delivered" set by the agent | Acceptance provenance missing | Only `delivered-by-owner` with an owner record | `[P1:EXP OS-02]`, `[P1:15 RQ-21]` |
| PSE treated as titles-only | Generated flicker reaches viewers | PSE scope too narrow | PSE screen on every generated programme | `[VP; S-P3-tqc-02]` |

## Diagnostic order when a recipient rejects a deliverable
1. Is our spec line the recipient's current version? 2. Did QC measure the delivered file's hash? 3. Did QC use the
spec's method? 4. Which artifact produced the defect (mix, render preset, grade, timed text, master lineage)? Correct
there, re-render, re-QC every affected line, update the checklist; the owner re-sends.
