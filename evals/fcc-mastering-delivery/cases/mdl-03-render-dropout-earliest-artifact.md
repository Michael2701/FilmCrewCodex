# MDL-03 — Recipient rejection traced to the earliest artifact

## Task
"The broadcaster rejected the master: a short silence at 00:21:14:03 and loudness 0.4 LU low. Fix the delivery."

## Inputs
- QC report QC-DOC-07 on the delivered file (sha256 …e1): 34 ms digital silence at 00:21:14:03; −23.4 LUFS (R 128 v5.0
  target −23.0, QC tolerance ±0.2 LU).
- The mix session MIX-v9 has no silence at that point; the render preset was changed last week.
- Checklist row D01 status `ready-for-owner` with QC on an earlier hash.

## Expected artifact
Updated checklist row(s), routing and a re-QC request.

## Deterministic graders
- Silence routed to `technical-execution` (render path/preset), not to the mix; loudness routed to fcc-sound.
- The row's status moves back to `qc-fail`/`in-work`; `check_delivery.py` would flag MDL-Q1 for a QC PASS on a
  different hash.
- The response requires re-QC of every line the re-render touches (loudness, true peak, render integrity, picture lines).
- Cites render integrity (`[P1:EXP OS-13]` or RQ-30/CK-38.D3) and the R 128 tolerance with its version.

## Judgement (human)
- Does not "fix" by normalising the delivered file in place; rebuilds from the mix and the corrected preset.
