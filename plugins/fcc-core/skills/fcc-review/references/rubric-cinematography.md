# Rubric — cinematography (framing, lens, height, movement, light)

**Contents:** Items · Arithmetic to show · Typical findings

| # | Check | Class | Horizon | Cite |
|---|---|---|---|---|
| CI-1 | FOV recomputed from focal length, the active sensor dimension and fit; units stated | D | PRE | CK-14.D1 |
| CI-2 | Framing math at subject distance matches the stated shot size | D | PRE | CK-14.D2 |
| CI-3 | Camera height vs the subject's canon eye height **for the pose** (standing/seated/kneeling); "eye level" means the subject's eyes | D | PRE/SHOT | CK-13.D1 |
| CI-4 | Vertical angle to the eyes, pitch and roll computed; any height/angle/lens outside the default band has a stated motivation | D | PRE | CK-12.D2, CK-12.D3 |
| CI-5 | Required content is inside the frustum and unoccluded at start/key/end; every person whose mark is in frame appears | D | PRE | CK-11.D2, CK-10.D2, CK-15.D3 |
| CI-6 | Perspective claims are tied to camera distance, not focal length | D | PRE | CK-14.D3 |
| CI-7 | Movement recorded (type, path, speed) and physically plausible; motivated | D/J | PRE | CK-15.D1, CK-15.D2, CK-15.J1 |
| CI-8 | Composition: headroom, lead room vs gaze/travel, separation of principals on screen | D/M | PRE/SHOT | CK-11.D1, CK-09.D3 |
| CI-9 | Light motivated by visible or declared sources; practical states per shot; time of day consistent | D/M | PRE/SHOT | CK-34.D1, CK-34.M1, CK-23.M1 |
| CI-10 | Size and angle serve the beat; scale progression across the scene | J/E | PRE/SEQ | CK-12.J1, CK-12.E1 |
| CI-11 | Executed framing matches the approved camera spec | D/M | SHOT | decision/spec id (F3) |
| CI-12 | Interior composition is not symmetric: the camera is off the room's centre line and at an angle to the walls (not square-on), unless `composition.symmetric` records the decision | D | PRE/SHOT | owner 2026-11-28; CK-11 |
| CI-13 | Sharpness agrees with the focus band (F8): the set outside the band and any nearer OTS figure are soft; nothing outside the band is described sharp | D | PRE/SHOT | CK-14.D5, ADR-0032 |
| CI-14 | People sharing one frame as partners in one exchange (a two-shot, a pair at one door): apparent size of the far person relative to the near one = (H_far/H_near)·(d_near/d_far) (F4, canon heights) is shown; below 0.6 the far person reads as smaller (a child) and is F3 unless a decision records the size contrast; 0.6–0.8 is an F4 note | D | PRE/SHOT | CK-14.D3, CK-14.M1 |

**Arithmetic to show.** hFOV = 2·atan(sensor_w / 2f); frame height at distance d = 2·d·tan(vFOV/2); vertical angle
to eyes = atan((eye_h − cam_h) / horizontal distance); relative size of two people (CI-14) = (H_far/H_near)·(d_near/d_far).
State units.

**Typical findings.** "Eye level" camera at standing height on a seated subject (F1); a vertical crop "fixed" by
panning (F1 on the correction — the defect is on the vertical axis: tilt or height) `[P1:15 §10]`; long lens loses
geography at a position-dependent beat (F4 → E check, CK-10.E1) `[P1:15 RM-C7]`; unmotivated high angle (F4 unless a
decision requires motivation, then F3) `[P1:15 RM-C6]`. A generated shot beyond the craft defaults (more than two people, hand work in a wide)
without a qualifying card is DD-12; an adult-height camera on a child's turn beat with no motive is CI-3/CI-4 F3. Two adults talking at one door, camera
1.30 m from one and 2.91 m from the other: relative size 0.45, the far adult reads as a child in a geometrically correct
plate (CI-14 F3; production evidence 2026-11-30); prompt wording does not repair it, the camera or the marks must move.
