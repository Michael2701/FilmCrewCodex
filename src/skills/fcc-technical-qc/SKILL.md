---
name: fcc-technical-qc
description: "Technical QC: measured compliance with a deliverable spec (loudness, levels, frame rate, timecode, captions, photosensitivity) and objective screens of generated clips. Use when media must be measured. Not for targets (see fcc-mastering-delivery)."
metadata:
  version: "0.1.0"
  fcc-layer: "L4"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-capabilities,fcc-production-records,ck-continuity-state,ck-frame-scale,ck-continuity-spatial,ck-human-behaviour,ck-sound-music,ck-light-colour"
  fcc-foundation-version: "0.1.0"
---

# Technical QC

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). The deliverable spec is the measuring stick: QC reports against it and never rewrites it. QC measures, flags
and routes; it never approves, never edits the media it checks, and a QC PASS is not acceptance (fcc-authority).

## Scope
Deterministic checks of media against a dated spec: audio loudness, true peak, loudness range, format and render
integrity; picture frame rate, resolution, aspect, levels, colour tags, black/freeze/drop; timecode; timed text format
and timing; photosensitivity (flashes, red, patterns). Objective screens of generated frames and clips: people count,
whole-person identity drift, scale against canon heights, gaze class, flicker, hands and limbs, text, set and prop
redraw, guide leakage. Not: craft quality or taste (fcc-review), fixing the grade (fcc-color), the mix
(fcc-sound), building deliverables (fcc-mastering-delivery), redesigning a shot (fcc-generation-planning).

## Required inputs
- **Media** by asset id with content hash and version (`asset.inspect`); QC the exact file that will be used.
- **Deliverable spec** (owned by fcc-mastering-delivery or the distributor document), dated and versioned, compiled
  into numbered spec lines (`assets/templates/spec_lines.json`). No spec → report `UNKNOWN: no deliverable spec`, run
  the house defaults in `references/standards.md` as *information only*, never as PASS.
- **Expected facts** for frame screens, from the shot record and canon: people and identities expected in view, canon
  heights and the expected head-top gap, gaze targets, props and states, used interval (in/out).
- **Calibration records** for every model-measured screen: metric model and version, threshold, positive and negative
  controls. No calibration → the screen reports `UNCALIBRATED` and cannot gate `[P1:15 RQ-14]`.
- For render integrity: the mix and timeline the deliverable was rendered from.

## Output contract
A `qc_report` (`assets/templates/qc_report.yaml`, schema `runtime/schemas/qc_report.schema.json`):
- one **line per spec line** with `check_id`, class `D`, requirement (value, unit, method, source id), measured value,
  `PASS | FAIL | UNKNOWN`, severity (`fail | note | fyi`), timecode or frame range, finding line;
- one **entry per screen** with class `M`, metric and metric-model version, threshold, calibration id, interval,
  `FLAG | CLEAR | UNCALIBRATED`, and `needs_human: true`;
- `verdict`, `not_proven` (what a pass does not establish), and `routing` (origin and owner per blocking finding).
Units are explicit: LUFS/LKFS, LU, dBTP, frames, fps as an exact rational, cd/m², seconds. Findings use the
fcc-findings line format with `TQC-…` check ids (`references/qc-catalogue.md`).

## Core decisions
| Decision | Default and why | Evaluate / if it fails |
|---|---|---|
| Which spec governs | The deliverable's own dated spec line, measured by the method it names (e.g. dialogue-gated BS.1770-1 vs programme BS.1770-4). Never "latest version" by assumption `[VP; S-GAP-06]` | Line cites source id; method mismatch → re-measure |
| Pass rule per line | Measured value within the line's tolerance, using the line's measurement tolerance; spec silent → `UNKNOWN`, not PASS | `scripts/check_qc.py` |
| Mix target vs QC flag threshold | Report against the deliverable's flag threshold, and note the tighter mix target as `note` (a distributor's QC flag may be wider than its mix spec, e.g. −1 vs −2 dBTP) `[VP; S-GAP-06, S-GAP-07]` | Severity `note`, not `fail` |
| Metrics reject, humans accept | A calibrated screen may FLAG and block acceptance; a CLEAR never accepts. Human (or blind reviewer) confirms each FLAG and does the acceptance pass `[AR; 06 §3]` `[P1:EXP X-02]` | FLAG → human confirm/override recorded |
| Identity | Whole person (face, age, build, costume) and the margin over the next-closest character, not face similarity alone `[P1:15 RQ-27]` | `TQC-G2` (CK-22.M1) |
| Sampling | The whole clip and, separately, the used interval; frame screens at native resolution; post-processed clips in motion `[P1:15 RM-G5]` `[P1:EXP OS-14]` | Interval recorded per entry |
| Severity | `fail` breaks a spec line, canon or an objective defect; `note` is within tolerance but near a limit or a stricter target; `fyi` is information (three levels as in distributor QC) `[VP; S-GAP-15]` | Class F1/F2 only with citation |
| Routing | Name the earliest defective artifact: loudness → mix; tags → render settings; colour/exposure in grade range → grade, never regeneration `[P1:15 RM-M4]`; extra person → generation spec or model limitation | `routing[]` filled for every fail |

## Gotchas
- **Uncalibrated metrics cry wolf.** An identity check warned on almost every take with no real errors; nobody could
  trust it `[P1:15 RM-G6]`. Gate only on screens with positive and negative controls and a recorded threshold.
- **Face similarity passed two different people.** A blind look found one character played by two body types while
  every face score passed `[P1:EXP OS-07]`. Screen the whole person and use the margin.
- **The best score lost to the eye.** The highest sync score belonged to the variant the owner rejected
  `[P1:EXP X-02]`. A metric never overrides a human verdict; it only raises one.
- **First-frame QC misses mid-clip events.** A stranger's hand at 0.8–2.4 s, a figure morphing in at 2.6 s, guide
  mannequins left in picture `[P1:15 RM-G5]`. Sample the whole clip and the used interval.
- **Counters are not visual QA.** Passing counts were mistaken for inspection `[P1:EXP EXP-13-09]`; an edge-line check
  passed a stove floating in a corner `[P1:15 RM-PD3]`. Every report lists what it does not prove.
- **Renders lie.** A render dropped 32 ms of audio while the mix was intact `[P1:EXP OS-13]`. Compare the deliverable
  to its mix after every render (CK-38.D3, `[P1:15 RQ-30]`).
- **Stills hide flicker.** A per-frame fix looked right on stills and flickered in motion `[P1:EXP OS-14]` (CK-36.M1).
- **"Latest standard" is not the spec.** A distributor may measure dialogue-gated loudness per BS.1770-1 although
  BS.1770-5 is in force `[VP; S-PR2-39, S-GAP-06]`.
- **An analyser PASS is not a PSE guarantee.** Automated analysers help alert; they are not a legal assurance
  `[VP; S-P3-tqc-02]` `[PK; S-PR2-50]`.
- **Taste is not a defect.** "Too dark", "prefer more grain" are F5 at most and go to fcc-review, never into a QC report.
- **A tool change silently drops checks.** A replaced pipeline lost the references and rules the old flow enforced;
  30 of 32 frames then failed audit `[P1:15 RM-M2]`. When a method or tool changes, carry every QC line over or have
  the owner retire it `[P1:15 RQ-18]`.
- **QC by the maker is self-certification.** An author's own QA reported 0 errors over a wrong markup `[P1:15 RM-PR1]`.
  Run QC from the spec and the media, never from the maker's notes.

## Procedure
1. **Compile spec lines.** Turn the deliverable spec into numbered lines (metric, target, tolerance, unit, method,
   source id, date). Note conflicts between documents and resolve by R-A1 (newest dated binding rule).
2. **Collect expected facts** for frame screens from the shot record and canon; record the used interval.
3. **Check calibration** of every M screen (controls present, threshold, metric version). Mark the rest `UNCALIBRATED`.
4. **Measure** through capabilities: `qc.technical` for compliance, `qc.frames` for screens, `asset.inspect` for
   hashes. Missing capability → `MISSING <capability>` and a weaker named substitute or `UNKNOWN` (fcc-capabilities).
   Never type in a value you did not measure.
5. **Compare** with `scripts/check_qc.py spec_lines.json measured.json [--json]` (measurement format:
   `assets/templates/measurements.json`; exit 0 pass, 1 fail/unknown, 2 usage). Screens are judged separately.
6. **Write the report**: per line, per screen, finding lines with `TQC-` and CK check ids, severity, interval/TC.
7. **Route** every `fail` to the earliest defective artifact (fcc-correction-loop) and its owning skill; a FLAG goes to
   human confirmation before anything is regenerated.
8. **Revalidate** after a correction: rerun the failed line and every line the fix can affect (a remix touches
   loudness, true peak and render integrity; a re-render touches every picture line).
9. **Self-check**: every line has a source id; no `PASS` without a measurement; no taste in findings; `not_proven`
   filled; the asset hash in the report equals the delivered file. Hand off the report path and verdict.

## Reference map
- Read `references/standards.md` when choosing or checking target values (loudness profiles, timed text, PSE, colour,
  timecode) and their source ids.
- Read `references/qc-catalogue.md` for every `TQC-` check id: measurement, pass rule, class, capability, limits.
- Read `references/artefact-screening.md` when screening generated frames or clips, calibrating a screen, or deciding
  whether a FLAG may block.
- Read `references/verdicts-and-routing.md` when writing lines, aggregating the verdict or routing a failure.
- Read `references/failure-modes.md` when a QC result looks wrong or keeps recurring.
- Read `references/examples.md` for worked reports (streaming feature, broadcast documentary, generated shot).
- Read `references/sources.md` for claim-to-source mapping and labels.

## Collaboration
- **fcc-mastering-delivery** owns the deliverable spec and packaging; QC reports back per spec line.
- **fcc-sound** fixes loudness, peaks and mix integrity; **fcc-color** fixes tags, levels and grade-range mismatches.
- **fcc-generation-planning** receives generative FLAGs whose origin is the spec or a model limitation; it reads
  **fcc-model-qualification** cards for known limits.
- **fcc-review** judges craft and confirms M-class FLAGs as an independent eye; QC never substitutes for it.
