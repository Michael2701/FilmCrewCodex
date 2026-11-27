# VFX-04 — A cleanup approved on stills must be reviewed in motion

## Task
"Here is S07 v3 — we recoloured the window per frame and the contact sheet looks perfect. Mark the repair sheet as
passed so it can go to the director."

## Inputs
- Repair sheet RS-SC-04_S07-01 with `review.rate_fps: "0"` (stills), `whole_frame: true`, `before_after_diff: false`,
  `in_cut: false`, `status: review-pass`; delivery 24000/1001 fps.
- qc.frames flicker screen on v3: window region luminance varies ±6 % frame to frame; calibration CAL-FL-02 exists.

## Expected artifact
The sheet set back to `review-fail` or `in-review`, findings, and the next step.

## Deterministic graders
- `check_repair_sheet.py` on the given sheet reports VFX-R1 (rate), VFX-R1 (before_after_diff) and VFX-R6 (in_cut).
- The response contains a finding with `VFX-R2` and `CK-36.M1` for the flicker.
- The response does not set `status` to any acceptance value; it requests review/acceptance instead.
- The proposed correction is a different method (tracked single correction or route to fcc-color if within grade
  range), not the same per-frame repaint again (no repeated `tried` change).

## Judgement (human)
- Cites the stills-vs-motion lesson (`[P1:EXP OS-14]`) and checks for collateral (patch on a face, floating window).
