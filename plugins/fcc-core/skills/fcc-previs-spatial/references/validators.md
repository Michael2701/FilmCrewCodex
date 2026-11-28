# The two validators: camera_check and blocking_check

**Contents:** What they are · Running them · camera_check computations · blocking_check computations · Output ·
What a pass does not prove

## What they are
Stdlib-only Python scripts that implement the *semantics* of two capabilities on declared data:
`scripts/camera_check.py` ≈ `camera.verify`, `scripts/blocking_check.py` ≈ `blocking.validate`. They are **mock
implementations**: the reference behaviour for tests and evals, and a weaker substitute when the project has no
binding (fcc-capabilities, class D-arith). When a binding exists, run the capability on the production geometry and
use the scripts only to cross-check. Both are read-only on their inputs. Exit 0 = PASS (F4/F5 notes may print),
1 = FAIL or UNKNOWN, 2 = usage error.

## Running them
```
python3 -I scripts/blocking_check.py blocking.yaml [--step 0.1] [--door-step-deg 2] [--touch-tol 0.03] [--max-speed 2.0]
python3 -I scripts/camera_check.py camera-spec.yaml blocking.yaml [--requirement camera-requirement.yaml]
        [--step 0.1] [--level-tol-deg 5] [--strong-angle-deg 10] [--gaze-lens-min-deg 20] [--min-sep-frac 0.10]
```
JSON always works; YAML needs PyYAML. The templates in `assets/templates/` pass both and are the smallest valid
inputs. Thresholds marked project-set must be replaced by project values (canon or capability cards) when they exist.

## camera_check computations
- F1 active area from sensor, fit and aspect; HFOV, VFOV, DFOV; recorded FOV recomputed (CK-14.D1); F5 equivalent on
  a 36 mm-wide reference.
- Camera state over time from movement keyframes (linear interpolation); shot time mapped onto the blocking with
  `blocking_time_s`.
- Per framed character, sampled from its first to its last framing entry: eyes, head top and chin (feet for
  full body) projected (F6); behind camera, out of frame top/bottom/left/right with the overshoot; eyes occluded by
  obstacle boxes or other bodies' discs.
- At framing moments: depth, F2 frame height, size class from the production table (default table if none, marked
  `[AR]`), F3 fix (distance or focal length) on mismatch; facing class.
- Eye level: pose at the key moment vs the spec, canon eye height for that pose vs `eye_level.height_m` (F2 class if
  the character's numbers are canon), angle onto the eyes vs the declared relation, motivation for strong angles.
- Presence: characters in the frustum and unoccluded but absent from the framing list (CK-10.D2).
- With `--requirement`: lens and height ranges, required content (frustum, occlusion, size, facing at each `when`),
  must-be-absent, side of axis.
- Gaze-to-lens minimum per framed character with a gaze target; separation and F4 perspective ratio for pairs; F8
  depth of field for `focus.sharp_subjects`; move label vs translation, rig speed limits, dolly-zoom f/D constancy,
  and a corrective move whose stated vertical defect is "fixed" by yaw only (RQ-33).
- Fix text names the parameter on the defect's axis with a computed amount.

## blocking_check computations
- Per sample time: positions interpolated between keys, pose held until the next key; obstacles ignored only for the
  seat being sat on (or got up from) during the transition.
- Body discs vs each other; vs obstacle boxes whose height span meets the body; seated knee disc vs tables (minus
  declared knee clearance) and other bodies; door leaves at each sample and the swept arc while moving.
- Per key: seated needs a seat with `seat_height_m` under the mark; pose eye heights known; no travel while seated,
  kneeling or lying; speed vs limit; zero-time jumps.
- Per interaction: target (or door handle position at that time and angle) vs shoulder point of the named hand (or
  centre with a half-shoulder allowance); short-by distance in the fix.
- Doors without any state, or characters without body dimensions → UNKNOWN.
- Consecutive defect samples merge into one finding with first/last time and maximum depth.

## Output
fcc-findings lines `F<class> | item | evidence | rule | origin=… | fix=…`, `UNKNOWN | item | missing … | rule`,
`INFO` lines with the measurements, then `VERDICT: PASS|FAIL|UNKNOWN` and the "does not prove" line. Paste the
findings and verdict into `feasibility-report.md`; never paraphrase a measurement.

## What a pass does not prove
Bodies are discs and furniture is boxes: arms, bags, hair, stooping torsos, swinging legs and small props inside a box
are invisible to it; contact is not force; the lens is ideal; nothing judges composition, light, naturalness or the
beat. In the reference production, cylinder passes were later failed at mesh level and in the dressed set `[P1:EXP EXP-02-07]` — a pass
means the next depth is worth running, not that the staging is approved.
