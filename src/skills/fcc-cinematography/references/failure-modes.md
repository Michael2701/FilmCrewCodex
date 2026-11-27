# Cinematography failure modes

**Contents:** table of failures (signature → diagnosis → correction → evidence) · routing notes

Each row: what you see, how to find the cause, the smallest correction on the earliest defective artifact, evidence.
Findings use the fcc-findings line format; origin names come from fcc-correction-loop.

| # | Failure | Signature | Diagnosis | Correction (earliest artifact) | Evidence |
|---|---|---|---|---|---|
| C-01 | Camera cannot see the required content | Required face behind a table, wall, door leaf or another body; ~20–30 such plans per early package | Camera chosen per room, not per content; no line-of-sight test | Write the camera_requirement first; re-solve (camera.solve); if none passes, apply the stop condition (insert, split, move prop) | `[P1:15 RM-C1, RM-B5]`; CK-11.D2 |
| C-02 | Size label contradicts geometry | Plan says MS; 35 mm at 4 m frames a full figure | Size named, not computed | Compute F2 at the subject depth; fix by distance or lens (F3) per perspective intent | `[P1:15 RM-C2]`; CK-12.D1 |
| C-03 | Unmotivated high angle on a low subject | Adult-height camera looks down on a kneeling man or a child; only the crown in frame | Eye level not tied to *whose* eyes in *which* pose | Pedestal to the pose's canon eye height, or state the motivation | `[P1:15 RM-C4, RM-H3]`; CK-13.D1 |
| C-04 | Variety as motivation | Odd height/lens "to differ from the neighbour" | Solver or designer optimised difference | Remove; every non-default choice states a story reason | `[P1:15 RM-C6; P1:EXP EXP-05-05]`; CK-12.D3 |
| C-05 | Framing checked at one instant | Head leaves top of frame at 2.6 s; a prop covers a face mid-shot | Framing verified at start or end only, props ignored | Verify at key moments throughout and through moves; props are occluders | `[P1:15 RM-C5]`; CK-15.D3 |
| C-06 | Fix on the wrong axis | An approved pan "fixes" a vertical crop; the defect persists | Fix chosen by name of the move, not the defect's axis | Vertical → tilt or height; horizontal → pan or track; re-check the approved fix over time before recording | `[P1:EXP OS-22, EXP-04-08]`; RQ-33 |
| C-07 | Perspective claim by focal length | "85 mm to compress the room" with the camera at the same distance as the 35 mm | Perspective attributed to the lens | State the distance; move the camera for perspective (F4) | `[VP; S-GAP-27]`; CK-14.D3 |
| C-08 | FOV without dimension / sensor fit | "FOV 40°" with no dimension; previs and spec disagree | Unlabelled optics; instrument default fit | Record sensor w/h, fit and FOV dimension; recompute F1 | `[P1:EXP EXP-04-07]`; CK-14.D1 |
| C-09 | Near-lens eyeline | Off-screen partner almost behind the camera; generated actor looks into the lens | Gaze target too close to the lens axis | Move camera off the eyeline or move the target; flag angle before generation | `[P1:15 RM-C3]`; CK-18.D2 |
| C-10 | Geography lost | Run of long-lens singles on a blank wall at a first meeting | Lens chosen for face size only | Re-establish, or choose a distance/lens that keeps background cues; check on the animatic | `[P1:15 RM-C7]`; CK-10.E1 |
| C-11 | Principals read as one shape | Two people 0.09 of the frame apart; mother and son "on one vertical" | Separation not checked through the lens | Lateral camera move or mark shift with directing | `[P1:15 RM-B4]`; CK-09.D3 |
| C-12 | Light from nowhere / wrong practicals | Rim light in a single-window room; wrong burner lit; unscripted flame | No lighting plan or practical states per shot | Lighting plan with sources and per-shot states; derive generation wording from it | `[P1:15 RM-CS5, RM-O3]`; CK-34.D1 |
| C-13 | Grade problem sent to regeneration | Colour/exposure difference between shot and reverse regenerated | Wrong tool for the defect | Route to fcc-color; review fixes in motion | `[P1:15 RM-M4; P1:EXP OS-14]`; CK-36.D2 |
| C-14 | Provider limit written as craft rule | "Partial figures are forbidden" applied to all framing | Tool limitation encoded as cinema | Keep it in the dated capability card with its scope; craft allows partial figures | `[P1:15 RM-PR5]` |
| C-15 | Shots solved one by one | Set-ups 3° apart cut as jumps; screen sides swap across a cut | No cut-level design | Design and verify with neighbours (CK-17, CK-20 heuristics); animatic review | `[P1:15 RM-ED1, RM-E2]` |
| C-16 | Re-deciding an approved decision | Reviewer "improves" an approved lens or height | Convention treated as law | Approved decision wins; report a departure as information, or F1 only on an objective consequence | fcc-authority R-A3 |

**Routing.** Camera defects are corrected here (camera_requirement → camera_spec → lighting plan). Blocking defects
(the actor is in the wrong place for any camera) go to fcc-directing with fcc-previs-spatial measurements; set defects
to fcc-production-design; height or proxy errors to the canon owner via change request (reserved if canon must change).
