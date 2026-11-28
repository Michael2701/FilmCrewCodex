# Sources

**Contents:** New sources this session · Research sources used · Production evidence · Labels and gaps

## New sources read this session (Phase 3)
| Id | Source | URL | Accessed | Status | Used for |
|---|---|---|---|---|---|
| S-P3-dv-01 | ITU-R BT.1359-1 (1998), *Relative timing of sound and vision for broadcasting* | https://www.itu.int/dms_pubrec/itu-r/rec/bt/R-REC-BT.1359-1-199811-I!!PDF-E.pdf | 2026-11-25 | INSPECTED (considering g, recommends 1–5, notes) | detectability about +45 / −125 ms, acceptability about +90 / −185 ms (positive = sound advanced); overall tolerance +90 / −185 ms; producer control zone +25 / −100 ms; subjective tests on television material |

## Research sources used (ids resolve in `research/04_SOURCE_CATALOG.md`)
| Claim | Source | Label |
|---|---|---|
| LSE-D / LSE-C metrics, real-video reference levels, sync vs visual quality trade-off | S-AN-02 | VP |
| Metrics depend on cropping; low correlation with human ratings; lifeless synced mouth still fails | S-AN-04, S-AN-05, S-AN-06 | HY (snippet) / VP for the "lifeless" framing via S-AN-04 |
| Speaker-verification embeddings (ECAPA-class) | S-AN-07 | VP (model); AI (use as gate) |
| Zero-shot cloning from seconds; reference environment preserved | S-AN-08 | VP |
| ADR routine: lines marked, re-performed to picture, fitted | S-AN-40 | VP (tertiary) |
| Digital alteration beyond exemptions needs consent | S-AN-54 | VP (law-firm summary) |
| Voice publicity rights, NO FAKES bill, dub consent in union terms | S-AN-63, S-AN-64, S-AN-65 | HY (snippet) |
| Dialogue editor and ADR roles, methods | S-PR2-27, S-PR2-26, S-PR2-18; S-PR2-73 (IDENTIFIED) | VP / PK |
| Identity vs performance, routes, perspective, verification by stage | `research/06` §1.3, §1.5, §1.6 | AP / AI |

## Production evidence (the reference production, generic wording)
| Requirement | Evidence |
|---|---|
| Provider voice discarded; takes laid on generated lips; per-line lag by transcript and envelope | `[P1:15 RM-S1]`, `[P1:EXP EXP-11-08]` |
| Per-line alignment; low confidence leaves items in place | `[P1:15 RM-S2, RQ-15, RM-ED5]` |
| Timing from takes; durations ≥ line + reaction; handles | `[P1:15 RQ-10, RM-ED4]` |
| Preserve voices and language; replacement matches text and timing | `[P1:EXP EXP-11-06]` |
| Check onset, pauses, closure, identity, continuity, seams, flicker | `[P1:EXP EXP-11-07]` |
| Lip-repair pass rejected (soft mouth/teeth; eye detail 42.5 → 29.6) | `[P1:EXP EXP-11-02, EXP-11-03]` |
| Mouth composite approved, retired, banned (newest wins) | `[P1:EXP EXP-11-04, X-01]` |
| Metric vs eye: best score was the rejected variant | `[P1:EXP X-02]` |
| Audio-driven generation verified once (one speaker) | `[P1:EXP EXP-11-09]` |
| Method proof scope; capabilities dated and rechecked | `[P1:EXP OS-09, EXP-11-10]`, `[P1:15 RQ-28]` |
| Calibrated checks; whole-person identity | `[P1:15 RQ-14, RQ-27]` |
| Stretching speech forbidden (project policy, not a craft rule) | `[P1:15 §8]` |

## Labels and gaps
- No dialogue-editing textbook read (Purcell IDENTIFIED). CAS/MPSE sources partly snippet.
- Lip-sync numbers come from one 5 s close-up and one verified audio-driven attempt; they are evidence of a decision
  history, not general statistics.
- No validated automatic metric for vocal acting exists `[OQ; 06 §1.3]`.
- Applying BT.1359 thresholds to generated faces is `[HY]`.
