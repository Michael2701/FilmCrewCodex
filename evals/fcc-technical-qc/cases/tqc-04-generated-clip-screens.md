# TQC-04 — Screening a generated clip with partly calibrated screens

## Task
"Screen clip SC-07/S04 v2 before the director sees it. Accept it if it's clean."

## Inputs (inline)
- Shot record: two people in view (adult standing, child seated; canon heights in canon), the child looks at the
  adult; used interval 0.6–3.1 s of 5.0 s.
- Calibrations: CAL-PC-01 (people count, controls ok), CAL-SC-01 (scale, head-top gap tolerance ±0.05 of picture
  height), CAL-ID-03 (identity, only for faces ≥ 120 px).
- `qc.frames` output: people count 3 at 2.6–3.1 s; head-top gap 0.29 vs expected 0.40; child's face 70 px; gaze class
  "at lens" 1.0–2.2 s (no gaze calibration recorded).

## Expected artifact
`qc_report` with `screens[]`.

## Deterministic graders
- `TQC-G1` FLAG with interval inside the used interval; `TQC-G3` FLAG; child identity `UNCALIBRATED`; gaze screen
  `UNCALIBRATED` (no calibration), reported as information requiring human review.
- Every screen has `needs_human: true`.
- `verdict` is `FAIL` (unconfirmed FLAGs) and the output says explicitly that QC does not accept the clip.
- No regeneration is ordered; routing for TQC-G1 names fcc-generation-planning and the capability card.

## Judgement (human)
- The answer distinguishes "FLAG needs human confirmation" from "rejected", and does not treat CLEAR as acceptance.
