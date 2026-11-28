# Eyelines, screen direction and cut pairs

**Contents:** 1 What to record per shot · 2 Eyelines · 3 Screen direction and exit/entry · 4 Cut-pair checks · 5 Declared
departures · 6 Generated media

## 1. What to record per shot
- `eyelines[]`: who looks, at which **world target** (person, item, opening), and — once measured — the screen side
  (L, R, centre; `lens` only with a declared direct-address decision).
- `movement[]`: who moves, direction on screen (`L>R`, `R>L`, `toward`, `away`, `static`, `turn`), exit side and entry
  side.
- Object handoffs across a cut: exit side, entry side and exit-to-entry time `[P1:15 RM-E6, RM-O2]` (CK-21.D2).
Screen sides are *results* of geometry (camera.verify / continuity.check_cuts) or of watching frames, never inputs that
replace the world target `[P1:15 RM-E3]`.

## 2. Eyelines
- Each look names its target by world identity (CK-18.D3). Screen-relative wording ("looks right of frame") produced
  lens gaze in 9 of 32 frames in the reference production `[P1:15 RM-E3]`.
- An off-screen partner placed almost behind the camera is a near-lens target; generators tend to turn it into camera
  gaze. Flag small gaze-to-lens angles before generation (CK-18.D2); the threshold is a project value, and for a
  generator a dated provider observation, not a craft rule `[P1:15 RM-C3]`.
- In a look/target pair the two screen directions are opposite and pitch agrees with relative eye heights (CK-18.D1,
  CK-13). Two characters both looking picture-right across a cut read "as if at a third person" `[P1:15 RM-E1]`.
- A look at an absent person is an F1; a look at someone present off screen is legitimate and must stay off screen if
  the shot says so.

## 3. Screen direction and exit/entry
- A continuing movement keeps its screen direction across cuts; exit right → enter left (CK-16.D1/D2). Coverage of one
  moving action from opposite sides swaps screen sides mid-walk `[P1:15 RM-E2]`.
- A neutral shot (toward/away from the lens), an on-screen turn, or a new establishing shot resets direction; the
  checker treats `toward`, `away`, `turn`, `static` as resets.
- Record *L>R / R>L* for every moving subject and every object passed between people; a reversal with no neutral shot
  and no declared departure is reported (SS-D7, CK-16.D2) and routed to the camera spec.

## 4. Cut-pair checks
For each consecutive pair inside a continuous scene: eyelines meet; screen positions of axis subjects stable (CK-17.D2);
side-of-line sign unchanged or a crossing technique recorded (CK-17.D3); direction and exit/entry consistent; angle/size
change flagged only as a heuristic for editorial justification (CK-20.D1, `[P1:15 RM-ED1]`). Bind
`continuity.check_cuts` for the geometry; if it is missing, report `MISSING continuity.check_cuts` and do the arithmetic
from camera specs as a weaker substitute named as such (fcc-capabilities). These orientation safeguards matter in
proportion to how much the scene depends on spatial relations (ck-continuity-spatial).

## 5. Declared departures
A declared axis crossing, direct address or reversal (approved decision or canon style rule) turns the related check
into information: list it under "departures honoured" and confirm the departure's *still required* condition (e.g. the
viewer can still tell who is who) `[fcc-authority R-A3; BM-16]`. Never re-litigate it as a defect.

## 6. Generated media
`[AI]` Independently generated shots have random left/right motion and mirrored reverses unless camera side and
positions are constrained; mirrored regenerations flip text and asymmetric costume details (CK-16 signatures). Gaze is
weakly controllable and drifts within a shot; check it over the whole used interval (CK-18.M1). Where an eyeline cannot
be generated reliably with two faces in frame, the documented workaround was to re-cover as singles, not to retry
`[P1:15 RM-E4]` — a planning decision for directing and generation planning, which you trigger with the finding.
