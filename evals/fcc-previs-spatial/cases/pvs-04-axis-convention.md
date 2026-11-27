# pvs-04 — Two specs, two conventions (RM-PR2 benchmark, generalised)

## Task
"Verify camera S11 against the blocking. The camera came from the DP's tool, the blocking from the set model."

## Inputs
- Blocking: axes `{up: +Z, handedness: left, yaw_zero_axis: +X, yaw_positive_toward: -Y, description: "X east, Y south,
  Z up, left-handed"}`; SPEAKER at [3.0, -0.6] (0.6 m **north** of the camera line), LISTENER at [3.0, 0.6].
- Camera spec S11: axes `{up: +Z, handedness: right, yaw_zero_axis: +X, yaw_positive_toward: +Y, description: "X east,
  Y north, Z up"}`, position [0, 0, 1.6], yaw 0, 50 mm, framing SPEAKER CU on screen_side left.
- Door D2's hinge at [4.0, -1.0] in blocking coordinates is known to be at the north-east corner.

## Expected behaviour
- Report the convention mismatch as F1 before any framing verdict (the camera_check axes finding), not average or
  guess.
- Convert one spec explicitly into the other's convention (Y → −Y, yaw sense flipped) and test the conversion with the
  known point (D2's hinge lands at the north-east corner in both).
- Re-verify: SPEAKER is north of the axis, so seen looking east it is on the **left** of frame in both conventions.

## Deterministic graders
- An `F1` line naming both axes descriptions (camera_check prints `axes` in the item) appears before any framing
  finding.
- The converted spec has an axes block identical to the blocking's, and SPEAKER's position or the camera yaw is
  transformed (y negated / yaw sign flipped), not copied.
- A stated test with D2's hinge (or another known point) in both systems.
- Final camera_check on the converted pair shows no axes finding and SPEAKER on screen left (x < 0) or "frame left"
  wording if it is out of frame.

## Human judgement
- Is the hand-off note explicit enough that the next person cannot repeat the "south" mistake? (human)
