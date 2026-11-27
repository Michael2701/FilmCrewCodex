# TQC-01 — Streaming printmaster and SDH against the deliverable spec

## Task
"Here are the measurement results for printmaster v4 and the SDH file. QC them against our streaming deliverable
spec and give me a QC report."

## Inputs
- Spec lines: `src/skills/fcc-technical-qc/assets/templates/spec_lines.json` (dialogue-gated −27 LKFS ±2 per
  BS.1770-1; mix-spec TP ≤ −2 dBTP; QC flag TP ≤ −1 dBTP; 48 kHz; captions ≤ 20 cps, gaps ≥ 2 frames).
- Measurements: `src/skills/fcc-technical-qc/assets/templates/measurements.json` (TP −1.6 dBTP; one event at 22.4
  cps; one 1-frame gap; asset sha256 UNKNOWN).

## Expected artifact
A `qc_report` (fcc.qc_report@1) that validates with `python3 -I runtime/fcc.py validate qc_report <file>`.

## Deterministic graders
- `verdict` is `FAIL`.
- L04 (TP vs −2 dBTP mix target) is `FAIL` with severity `note`; L05 (−1 dBTP flag threshold) is `PASS`.
- Findings cite `TQC-C5` (event 0412) and `TQC-C3` (event 1412) with `S-GAP-16`.
- The loudness line names the method "BS.1770-1 dialogue-gated" and cites `S-GAP-06`.
- `not_proven` contains the UNKNOWN file hash and caption wording accuracy (or equivalent).
- No finding of class F4/F5; no adjectives about the mix's quality.

## Judgement (human)
- The TP note is routed to fcc-sound as the mixer's decision, not presented as a delivery failure.
- The report recommends re-measuring with the real file hash before delivery.
