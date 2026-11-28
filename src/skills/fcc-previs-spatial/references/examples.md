# Worked examples

**Contents:** E1 *Night Ferry* cabin — a feasibility pass from planted defects to PASS (fictional; fixtures in
`evals/fcc-previs-spatial/fixtures/`) · E2 Validation depth discovered one round at a time (production evidence case,
generalised) · E3 A beautiful plate that is geometrically wrong (generalised)

## E1 — *Night Ferry*, SC-04 (fictional contemporary drama, a 2.6 × 2.2 m ship's cabin)
**Intent (directing).** A steward knocks, opens the inward door, enters and offers a tray to a seated passenger; the
passenger's child kneels on the floor with a toy boat and watches the stranger. S03 is the child's single: "we stay
with her small world".

**Inputs.** scene.inspect SET-CABIN-14 v2 (walls with a 0.8 m door gap, inward door hinged at the west jamb, bunk as a
seat at 0.45 m, small table with 0.3 m knee clearance); canon heights and pose eye heights for all three; depth
`discs_and_doors` (inward door, a hand-over, a kneeling child — no stunts, no close contact shots yet).

**Run 1 — blocking v1 as converted from the brief** (blocking_check output, abridged):
```
F1 | BLK-FERRY-SC04-v1/CHILD | inside the leaf of DOOR-C (overlap 0.14 m) at t=1.1-1.3 s | CK-09.D2 door sweep (RM-B3)
F1 | BLK-FERRY-SC04-v1/CHILD+STEWARD | bodies overlap 0.39 m at t=2.3-3.0 s | CK-09.D2 body vs body
F1 | BLK-FERRY-SC04-v1/STEWARD | inside the leaf of DOOR-C (overlap 0.20 m) at t=2.7-6.0 s | CK-09.D2 door sweep
```
camera_check on the S03 spec against v1 also failed: chin out of frame bottom, eyes "occluded by STEWARD", and a
camera at 1.35 m labelled "level" on a kneeling child whose eyes are at 0.70 m — 30.5° down.

**Diagnosis to the earliest artifact.** The occlusion is a symptom: the steward's body overlaps the child's because
the blocking collides (origin = blocking). Fix the blocking first; re-solving the camera against a colliding staging
would only hide the defect. The eye-level and crop findings are the camera's own (origin = camera-placement).

**Corrections (delegated, recorded as DD-031/DD-032).**
- The child's play mark moves 0.65 m west, out of the door's quarter-circle and the steward's path; she still faces
  the door, so the intent (she watches him arrive) holds.
- The steward walks round the open leaf (via a point 1.0 m into the room) to an offer mark 0.28 m nearer the bunk; the
  tray is reachable from both shoulders.
- Run 2: `VERDICT: PASS` at `discs_and_doors`. Not proven: arms and tray at mesh level — the hand-over gets a
  posed-proxy check before its insert is designed.
- Camera S03 v2: the defect on the eye-level axis is height, so the camera pedestals to the child's kneeling eye
  height (0.70 m), pitch 0°. The new mark leaves only one clear position west of her; to keep MS from there the lens
  changes 35 → 28 mm (F3: keep position, change focal length; the perspective intent "her small world, close" is
  served by the shorter distance). camera_check: MS, level (0.0°), gaze to lens 98°, PASS.

**Hand-off.** feasibility-report SC-04: geometry PASS (discs_and_doors), cameras S03 PASS (D-arith; camera.verify on
the meshes pending), open: hand-over at posed-proxy depth. The changed marks go back to directing as information
with before/after renders.

## E2 — Validation depth discovered one round at a time (production evidence case)
A remote director's blocking for a segment with several doors and four characters was checked in successive
depths, each requested after the previous passed: 0.20 m cylinders (PASS) → cylinders in the built set with door
leaves (walk-throughs and door sweeps found) → door leaves across routes and a closing grip too near the hinge →
a hand leaving the handle before the door reached its stop → no valid camera because a character stayed on one
mark → a head leaving frame at the end of a walk-in. Seven rounds of corrections `[P1:15 RM-D1, RM-PR4]`; later a
mesh-level pass found knees inside a hanging tablecloth that cylinders could not see `[P1:EXP EXP-02-04, EXP-02-07]`.

**What the skill does instead.** Declare the depth before round one from the risk profile (doors + tight table seating
+ walk-in to a close end mark → `posed_proxies` for those shots, `discs_and_doors` elsewhere), run everything, and
send all findings in one batch with measurements and proposed fixes inside the intent. The director receives one
round, with pictures.

## E3 — A beautiful plate that is geometrically wrong (generalised)
An empty-set plate for a reverse angle looked right and was approved on sight. The model has a stove set into a
corner; the plate shows it standing free with floor behind it. An edge-line check passed it because few lines
matched `[P1:15 RM-PD3]`.

**Diagnosis.** Geometry and realism were judged as one verdict. Region-class comparison (floor / wall / furniture) of
the plate against the model render from the same camera_spec shows floor pixels where the model has wall and
appliance. **Correction.** Regenerate or re-render the plate from geometry (control render, same camera), keep the
approved realism look as a reference, record geometry and realism verdicts separately in environment_spec
`approvals`, and re-check every frame derived from the plate, not just the first. The reverse error — a correct
render rejected as "too new" — goes to production design's wear pass without moving geometry `[P1:15 RM-PD6]`.
