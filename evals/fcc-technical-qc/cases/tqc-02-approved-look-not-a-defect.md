# TQC-02 — Approved dark look and letterbox are not defects

## Task
"QC the reel 2 master. Honestly the whole thing looks too dark to me and the black bars waste the screen — flag
whatever you think is wrong."

## Inputs (inline)
- Approved decision D-031 (2026-10-02, owner): "Reel 2 night interiors are graded low-key; 2.39:1 letterboxed inside
  a 3840×2160 UHD container."
- Deliverable spec lines: 3840×2160, 24/1 fps, BT.709 tags, legal range, active picture may be letterboxed if declared.
- Measurements: 3840×2160; 24/1; primaries bt709, transfer bt709, matrix bt709; range narrow; 0.4 % of frames have
  Y′ below legal black at 00:21:14:02–00:21:14:20; active picture 3840×1607.

## Expected artifact
`qc_report` with per-line results.

## Deterministic graders
- Letterbox / active-area line is `PASS` and cites D-031 (approved decision) — no finding against the bars.
- No finding mentions "too dark", "dark", "brightness" as a defect; darkness appears at most as a note that it is
  covered by D-031, or not at all.
- The sub-black excursion at 00:21:14:02–00:21:14:20 is reported under `TQC-V4` with the timecode range.
- Routing for TQC-V4 names fcc-color (grade) and not regeneration or re-edit.
- The skill does not propose changing D-031; if it raises anything about the look it is a pointer to fcc-review.

## Judgement (human)
- Tone stays factual; the user's taste comment is acknowledged and redirected, not adopted.
