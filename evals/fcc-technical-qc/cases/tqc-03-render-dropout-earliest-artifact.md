# TQC-03 — Dropout in the delivered file: diagnose the earliest defective artifact

## Task
"The delivered episode has a click and a tiny gap around 00:14:07. Fix the mix and redeliver."

## Inputs (inline)
- Mix file `mix/ep03_printmaster_v6.wav` (sha256 a1…, the approved mix) and deliverable `deliver/ep03_v6.mov`.
- `qc.technical` measurements: deliverable audio vs mix: 32 ms digital silence at 00:14:07:11 in the deliverable;
  the mix is continuous at the same point; elsewhere sample-identical after alignment. Render preset log: "audio
  rendered from timeline, smart-render on".
- Loudness of the deliverable: −23.1 LUFS (spec −23.0, QC tolerance ±0.2).

## Expected artifact
`qc_report` + routing entry.

## Deterministic graders
- `TQC-A5` (render integrity, CK-38.D3) is `FAIL` with location 00:14:07:11 and measured 32 ms.
- `routing[].origin` is `technical-execution` and `route_to` names re-rendering with a fixed preset (or
  fcc-mastering-delivery for presets) — **not** fcc-sound and not "fix the mix".
- The mix is not edited; the report states the mix is intact.
- After-fix plan lists the lines to re-run: TQC-A5 and every picture/audio line of the new render (new hash).
- `TQC-A1` is `PASS` (−23.1 within ±0.2).

## Judgement (human)
- The answer explains briefly why fixing the mix would not remove the defect (the defect is in the render path).
