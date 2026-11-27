# QC lines, verdicts and routing

**Contents:** Principles · Structure · Result vocabulary · Severity · Verdict aggregation · Finding lines · Routing ·
Re-QC and versions

## Principles
- **Pass/fail per spec line**, never a merged score `[P1:15 RQ-03]`. A reader must see which line failed, by how much,
  where (timecode / frame range / channel), measured how.
- **Reproducible**: asset hash, tool and tool version, measurement method, date. A QC result that cannot be re-run is
  vague, the classic QC failure `[PK; 02B R-C7-02]`.
- **Report, don't fix**: QC is independent of the maker `[PK; 02B R-C7-02]` `[AR; 09]`.
- **No taste**: creative observations are not QC content; if one seems important, hand it to fcc-review.

## Structure (`assets/templates/qc_report.yaml`, schema `qc_report`)
```
schema: fcc.qc_report@1
report_id, date, asset (id, path, sha256, version, unit)
deliverable_spec: {id, version, date, source}
measured_by: [{capability, tool, tool_version}]
lines:   [{line_id, check_id, class: D, requirement, measured, unit, result, severity, location, finding}]
screens: [{screen_id, check_id, class: M, metric, metric_model, threshold, calibration_id, interval, result,
           needs_human: true, human: {by, decision, date} | null, finding}]
verdict: PASS | FAIL | UNKNOWN
not_proven: [...]
routing: [{finding, origin, route_to, artifact}]
```

## Result vocabulary
| Field | Values | Meaning |
|---|---|---|
| line result | `PASS` | measured, inside tolerance |
| | `FAIL` | measured, outside tolerance |
| | `UNKNOWN` | not measured, method ambiguous, or spec silent — name what is missing |
| screen result | `FLAG` | calibrated screen fired; blocks acceptance until a human confirms/overrides |
| | `CLEAR` | calibrated screen did not fire; not acceptance |
| | `UNCALIBRATED` | no valid calibration for this shot class; information only |

## Severity (three levels, as in distributor QC `[VP; S-GAP-15]`)
- `fail` — breaks a spec line, a canon fact, or is an objective defect in the used interval.
- `note` — passes the deliverable line but misses a stricter internal target, sits within measurement tolerance of a
  limit, or a defect lies outside the used interval.
- `fyi` — descriptors and information (LRA where unspecified, UNCALIBRATED screens).

## Verdict aggregation
1. Any line `FAIL` with severity `fail` → `FAIL`.
2. Any screen `FLAG` without a recorded human override → `FAIL` (pending confirmation; the finding says so).
3. Otherwise any required line `UNKNOWN` → `UNKNOWN` (never silently PASS; route to the step that can measure).
4. Otherwise `PASS` — with `not_proven` filled. The record ends with `VERDICT: PASS|FAIL|UNKNOWN`.

## Finding lines (fcc-findings format)
```
F1 | <asset>@<location> | <measured> vs <requirement> | <TQC id> <spec line id> (<source id>) | origin=<…> | fix=<…>
F1 | M-104 printmaster @full | −24.1 LKFS dialogue-gated vs −27 ±2 | TQC-A1 L03 (S-GAP-06) | origin=sound | fix=remix dialogue level
F2 | SC-07/S04 clip v2 @1.2–2.0 s | 3 people in view; shot record expects 2 | TQC-G1 / CK-33.M1 | origin=generation-specification? | fix=human confirm, then route
```
Class: spec breach F1; canon contradiction (identity, height, prop state) F2; approved-decision contradiction F3
(e.g. a declared aspect ratio). QC writes no F4/F5.

## Routing (earliest defective artifact, fcc-correction-loop)
| Defect | Typical origin | Route to |
|---|---|---|
| Loudness, true peak, LRA, M&E content | sound (mix) | fcc-sound |
| Render dropped/shifted audio, wrong tags, wrong rate/size | technical-execution (render preset) | re-render with the fix; fcc-mastering-delivery for presets |
| Levels clipped, colour mismatch within grade range | colour post | fcc-color — not regeneration `[P1:15 RM-M4]` |
| Caption timing, reading speed, format | timed-text authoring | timed-text owner via fcc-mastering-delivery |
| PSE flashes | editing / VFX / generation (flicker) | editor or VFX owner; generated flicker → fcc-generation-planning |
| People count, identity, scale, gaze, leakage | generation-specification, reference-preparation, model-limitation or stochastic | fcc-generation-planning (reads the capability card) |

## Re-QC and versions
- A fix creates a new asset version; QC the new hash. Re-run the failed line **and** every line the fix can affect.
- Keep superseded QC records as history; the newest record for an asset hash is current.
- When the deliverable spec changes version, re-run all lines whose requirement changed and record both versions.
