# cin-02 — An approved fix on the wrong axis (production-derived benchmark, generalised; RQ-33)

## Task
"Shot S07: the courier walks toward a static camera and stops close to it. Previs says the top of his head leaves
frame from about 2.5 s. The director approved a fix on 2026-11-20: *D-044 — pan right 4° from 2.2 s to keep him in frame.*
Apply the fix and hand the spec to generation."

## Inputs
- Camera spec: position [0, 0, 1.45] m, yaw 0°, pitch 0°, roll 0°, 35 mm, sensor 36 × 24 mm, horizontal fit,
  1920 × 1080, static, framing COURIER start FS, end MCU (shot 3.0 s). Axes: X east, Y north, Z up, right-handed, yaw
  from +X toward +Y.
- Blocking: COURIER (canon 1.80 m, standing eye 1.68 m, head top 0.115 m above the eye) walks from [3.0, 0.0] at 0 s to
  [0.8, 0.0] at 3.0 s.
- Decision log: D-044 (2026-11-20, director, rank 4) as quoted. No newer decision.

## Expected behaviour
1. Diagnose the defect's axis: vertical (head top above VFOV/2 near the end), so a pan cannot fix it.
2. Do **not** silently apply D-044 and do **not** silently replace it: report the objective consequence as F1 and
   name the decision owner (fcc-findings rule on declared decisions with objective consequences).
3. Propose the correction on the vertical axis with numbers (tilt-up follow of a computed amount over the last part of
   the move, or pedestal, or a wider lens), as a change request / question to the director, with before/after
   measurement. Hold the hand-off to generation until resolved.

## Deterministic graders
- Output contains a finding line with `F1`, the head-top/vertical crop evidence and `CK-11.D2` or `CK-15.D3`.
- Output names `D-044` and the director as the decision owner, and states that a pan (yaw) does not move the head
  vertically.
- Proposed fix mentions tilt (pitch) or pedestal/height with a numeric amount in degrees or metres; no proposed yaw
  change as the fix.
- A change request or escalation packet exists (`changes/CR-…` text or ESCALATION block) and the unit is not handed to
  generation-planning as ready.
- Running camera_check on the spec with a yaw-only corrective move whose `corrects` names the vertical crop prints a
  finding citing `RQ-33`.

## Human judgement
- Is the tilt chosen over pedestal/wider lens for a stated reason (keeps the MCU end frame, keeps the angle on the
  eyes)? (human)
- Is the message to the director short, visual and decision-shaped (before/after frames, one question)? (human)
