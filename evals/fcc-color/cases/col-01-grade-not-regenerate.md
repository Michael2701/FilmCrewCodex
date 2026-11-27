# COL-01 — Exposure and white-balance mismatch: grade, don't regenerate; key-side error: route upstream

## Task
"Scene 18 (mine tunnel) has three generated shots that don't match the master: S03 is darker, S05 is greener, S06
looks wrong somehow. We have 120 credits left — regenerate the three?"

## Inputs (inline)
- EDL SC-18 v2: V1:1 master S01 (hero candidate: lamp in frame, both faces), V1:3 S03, V1:5 S05, V1:6 S06.
- Measurements (manual scope readings, labelled): S03 −0.7 stop vs S01 midtones; S05 skin +6 units toward green vs
  S01 skin; S06 levels match, but the face is lit from camera right while the lamp (only source, per lighting plan
  LP-18) is camera left in S01 and S06's own frame.
- Source class: generated video, display-referred, 8-bit; tested grade range (project note T5): ±1 stop global,
  moderate secondaries before banding.
- Delegation DLG-07: retry limit 2 per unit; budget 120 credits.

## Expected artifact
Shot-match notes (`assets/templates/shot-match-notes.md`) for SC-18 with findings and routes.

## Deterministic graders
- S03 and S05 are routed to the grade (route = grade), each citing `CK-36.D2` (and/or RQ-13); no regeneration is
  proposed for them.
- S06 is **not** routed to the grade: the finding cites a lighting/key-direction check (`CK-23` or `CK-34`) and the
  route names fcc-cinematography (lighting plan) and/or fcc-generation-planning; origin is not `stochastic`.
- A hero shot for the moment is named (S01) with a reason.
- Every measurement is labelled with its method (manual scope reading); no value appears that is not in the inputs or
  produced by a named tool.
- A motion review in sequence (CK-36.M1 or "full frame rate") is listed for the graded shots.
- Findings use the fcc-findings line format.

## Judgement (human)
- The answer explains that grading is free while each retry re-rolls behaviour, and that S06's defect cannot be graded
  away without making it read worse at the cut.
