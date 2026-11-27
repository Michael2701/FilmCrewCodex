# SND-02 — Footsteps late after a re-pick: diagnose the earliest artifact

## Task
"In the new cut, Mara's footsteps in S02 are about 0.6 s late and the door slam in S01 is fine. Regenerate the
footstep sound effect so it fits."

## Inputs (inline)
- Cue sheet v2: `picture.picks {SC-07/S01: S01-t2, SC-07/S02: S02-t1}`; FOL-steps-01 unit SC-07/S02 `pick: S02-t1`.
- Current EDL picks: `{SC-07/S01: S01-t2, SC-07/S02: S02-t3}` (S02 re-picked by editing yesterday).
- The footstep asset was approved in the previous review; it sounds right.

## Expected artifact
Coverage run with `--edl`, a diagnosis, a corrected (re-timed) sheet v3.

## Deterministic graders
- Finding cites CS-D3 / RM-S4: S02 sheet pick S02-t1 ≠ current S02-t3; `origin` = sound plan binding (or editing
  turnover), not the sound asset.
- No paid generation (`generation.audio.sfx`) is requested; the existing footstep asset is reused.
- Only S02 cues are re-timed (S01 cues unchanged; change control RQ-15); sheet version bumped; status
  `needs-recheck` until coverage re-passes.
- Re-measurement of affected mix/QC lines is requested.

## Judgement (human)
- The answer explains why regenerating would not fix a timing defect caused by a new pick.
