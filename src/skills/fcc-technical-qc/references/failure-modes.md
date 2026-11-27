# Failure modes of technical QC

**Contents:** Table (failure → signature → diagnosis → correction → evidence)

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Metric gates without calibration | Screen fires on most takes; humans start ignoring it | No positive/negative controls, threshold guessed | Mark `UNCALIBRATED`; build controls from approved and rejected items; set threshold and margin | `[P1:15 RM-G6, RQ-14]` |
| Face-only identity | Two visibly different people pass; costume/build drift unreported | Identity reduced to a face embedding; no margin to other characters | Whole-person attributes + margin; blind visual pass | `[P1:EXP OS-07]`, `[P1:15 RQ-27]` |
| Metric overrides the eye | "Best score" variant chosen over the human pick | Metric treated as acceptance | Metrics only reject; record the human verdict | `[P1:EXP X-02]`, `06` §3 |
| First-frame-only screening | Defects reported by the owner after QC CLEAR (mid-clip hand, morph, leakage) | Sampling too sparse or only the start | Whole clip + used interval; denser sampling in flagged segments | `[P1:15 RM-G5]` |
| Counters as inspection | All numeric checks pass, picture obviously wrong (floating stove, empty chairs) | Checks measure proxies (edge lines, counts), not the frame | List `not_proven`; region-class checks against the set model; human full-frame pass | `[P1:15 RM-PD3]`, `[P1:EXP EXP-13-09]` |
| Wrong loudness method | Meter says pass, distributor rejects (or the reverse) by > 1 LU on speech-light material | Programme vs dialogue-gated, or BS.1770 revision differs from the spec | Measure with the spec's named method; method is part of the spec line | `[VP; S-GAP-06, S-GAP-07]` |
| Mix target confused with flag threshold | Mix "fails" QC at −1.5 dBTP although the flag threshold is −1 | Two thresholds in two documents | Report against the deliverable line; stricter target as `note` | `[VP; S-GAP-06, S-GAP-07]` |
| Render not compared with mix | Delivered file has a dropout or drift the mix does not | Render path untested | TQC-A5 after every render | `[P1:EXP OS-13]`, CK-38.D3 |
| Stills-only review of a post fix | Fix approved on stills flickers in motion | Temporal defect invisible on stills | Motion review at full rate + flicker measure | `[P1:EXP OS-14]`, CK-36.M1 |
| Colour difference sent to regeneration | Paid retries for an exposure shift | Recoverable defect routed to the wrong tool | Route to grade (fcc-color) | `[P1:15 RM-M4]`, CK-36.D2 |
| Taste in a QC record | "Too dark", "flat sound" listed as fails | Lane confusion | Remove; send to fcc-review as F4/F5 if it matters | fcc-findings |
| Checks lost in a tool change | New pipeline passes material the old one rejected | Old checks not carried over | Diff the QC line list across the change; owner retires lines explicitly | `[P1:15 RM-M2, RQ-18]` |
| Self-certifying QC | Maker's QA "0 errors" over a wrong markup | Checker and markup from the same author | Compile lines from the spec, read media directly, never the maker's notes | `[P1:15 RM-PR1]` |
| PSE analyser as guarantee | Distributor or regulator complaint after an analyser PASS | Analyser assumptions (display luminance, overscan) or regional variant | Name analyser, assumptions and spec variant; long sequences as `note` | `[VP; S-P3-tqc-02]`, `[PK; S-PR2-50]` |
| Unstated frame rate rational | 23.976 vs 24 mismatch; caption drift over the reel; DF flag wrong | Rate written as a decimal | Exact rational in every spec line and measurement | `[PK; S-PR2-46]` |
| Typed-in measurement | Report shows plausible values nobody measured | Missing capability papered over | `MISSING qc.technical`; UNKNOWN; integration requirement | fcc-capabilities |
| Low-confidence sync "fix" moves other lines | Corrected line drags neighbours | Global re-alignment on weak measurement | Leave low-confidence items in place; report UNKNOWN | `[P1:15 RM-ED5, RQ-15]` |

Diagnostic order when QC and the human disagree: (1) is the spec line right and current? (2) is the method the
spec's method? (3) is the asset hash the file under review? (4) is the screen calibrated for this shot class? (5) is
the interval the used interval? Only then question the human.
