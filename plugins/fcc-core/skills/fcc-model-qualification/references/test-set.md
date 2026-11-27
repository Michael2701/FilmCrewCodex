# The fixed qualification set

**Contents:** How the set works · Core tests (always, when the operation is used) · Staging and gaze tests ·
Frame and camera adherence · Physics classes · Dialogue, text, hands · Choosing a subset · Scoring classes

## How the set works
- A test = **one capability × one fixture set × one operation** (`06` §7 vocabulary: `video.from-key`,
  `video.between-keys`, `video.ref`, `still.ref`, `av.lipsync`, …). The same test run on another operation is another
  test.
- Fixtures are project-native and hashed (approved identity/wardrobe kits, locked previs start/end frames, canon
  heights, set references). Re-qualification reuses them unchanged so results compare across versions.
- Every test states its **setup** (operation, duration, shot size, people, camera, references by role), the **expected
  facts** (from a shot record written for the test), the **measure**, the **class** (D/M/J) and the **pass criterion**.
- Specifications are written to the project's generation-spec standard (fcc-generation-planning): observable
  mechanics, named world gaze targets, one primary action, positive instructions. A test run on a defective spec is
  `invalid`, not `fail`.

## Core tests (always, when the operation is used)
| Id | Capability | Setup (minimum) | Measure (class) | Pass criterion |
|---|---|---|---|---|
| QT-IDH | Identity hold over time | one character, start frame with a visible face at the production's typical face size, 5 s, modest action | whole-person identity vs kit per sampled frame + margin to next-closest canon character (M, `qc.frames` TQC-G2, calibrated) + blind look (J) | margin stays above calibration in the used interval; blind reviewer finds no person change |
| QT-IDH-SMF | Identity at small or back-turned faces | same, face below typical size or turning from back to camera | as above | as above; expect `UNCALIBRATED` M → J decides `[P1:EXP OS-16]` |
| QT-WDH | Wardrobe and prop hold | costume with distinguishing details (buttons, print, jewellery), hand prop | attribute comparison (M) + J | no attribute change; hand prop keeps shape |
| QT-SCL | Relative scale between characters | two characters of different canon heights (e.g. child and adult), standing and seated | head-top gap vs computed expectation (M, TQC-G3; D expectation CK-13.D2) | within the calibrated tolerance across the clip `[P1:15 RM-H1]` |
| QT-OCC | Set and object permanence under occlusion | person crosses a detailed set piece (window, shelf) | region and object comparison vs start frame (M, TQC-G8) + J | no redraw of the occluded set piece; objects keep count and state `[P1:EXP OS-15]` |

## Staging and gaze tests
| Id | Capability | Setup | Measure | Pass criterion |
|---|---|---|---|---|
| QT-MCS-2P / -3P / -4P | Multi-character staging | 2, 3, 4 people on marks from previs start frame; one speaks, others listen | people count (D-ish via TQC-G1), identity per person (M), position vs marks (M) | correct count every sampled frame, no swaps or doubles `[P1:15 RM-G1]` |
| QT-PRT | Partial figures (intended) | an intentionally cropped secondary person (shoulder, hands) at frame edge | crop held vs becomes full head/body (J + M) | partial figure stays partial `[P1:15 RM-O5]`; scope: *intended* partial secondary figures only `[P1:15 RM-PR5]` |
| QT-OSG | Off-screen gaze | one face on screen looks at a named off-screen target; a variant with two faces in picture | gaze class vs expected (M, TQC-G4) + J | gaze holds toward the off-screen target `[P1:15 RM-E4]` |
| QT-ORD | Action order and timing | two ordered actions with a trigger (a line, a sound) inside a fixed duration | event times vs the beat timeline (D from annotation, J) | order kept; event within the beat window `[P1:EXP EXP-08-01]` |
| QT-NEAR | Subject close to camera | subject placed at the production's nearest planned distance | measured subject distance/scale vs start frame (M) | not pushed back / camera not pushed in `[P1:15 RM-G4]` |

## Frame and camera adherence
| Id | Capability | Setup | Measure | Pass criterion |
|---|---|---|---|---|
| QT-SEF | Start and end frame adherence | locked previs start frame (+ end frame where the operation takes one) | first-frame difference; end-state match (M, TQC-G10) + J | first frame equals the start frame; end state reached at the end, not mid-clip |
| QT-CAM-<move> | Camera move adherence | one per planned move class: locked-off, pan, tilt, push-in, track, handheld | estimated trajectory vs spec (M, TQC-G12; CK-15.M1) + J | move type and direction match; locked-off stays locked |
| QT-RES | Resolution and detail chain | start frame at native production size | output sharpness vs start frame at native size (M) | no loss beyond calibrated tolerance `[P1:EXP OS-06]` |

## Physics classes (one test per class the shot list contains) `[VP; S-AN-19, S-AN-20, S-AN-22]`
`QT-PHY-POUR` liquids · `QT-PHY-CONTACT` hand–object contact and grasp · `QT-PHY-HANDOFF` object passed between
people · `QT-PHY-FALL` falling / dropped object · `QT-PHY-CLOTH` cloth and hair · `QT-PHY-DOOR` doors and hinged objects
· `QT-PHY-FLAME` fire, smoke, steam · `QT-PHY-GLASS` breakage. Measure: J against real reference footage, VLM-based
screens as tripwires only. Pass: plausible weight, contact and cause/effect with no appearing or vanishing matter.
Novel or out-of-distribution interactions are expected to fail more often; a fail here routes shot design toward VFX,
plates or cut-around coverage, not toward "never show pouring".

## Dialogue, text, hands
| Id | Capability | Setup | Measure | Pass criterion |
|---|---|---|---|---|
| QT-LIP | Lip/voice (only if the project uses generated or driven lips) | the project's recorded line, one speaker, the production's dialogue shot size; variant with two speakers | per-line lag and transcript match (M, CK-24.M2) + J at the shot size | lag within the project tolerance; no dropped words; mouth artefacts absent (J decides) `[P1:15 RM-S1, RM-S2]`. Check the project's policy first: a project may ban mouth composites or generated voices `[P1:EXP X-01]` |
| QT-TXT | Text and signage | required readable text in frame (sign, letter, screen) | text constant and readable (M, TQC-G7) + J | no garbling or change between frames |
| QT-HND | Hands | hands in action at medium/close size (grasp, gesture, counting fingers) | anomaly screen (M, TQC-G6) + frame-by-frame J | no extra/fused fingers, no hand through prop |

## Choosing a subset
1. List shot classes in the coming plan (people per frame, partial figures, off-screen looks, moves, physical events,
   dialogue, text, hands).
2. Always run QT-IDH and QT-SEF for each operation used; add the tests each shot class needs.
3. Rank by schedule risk: a capability that, if missing, forces re-coverage of many shots goes first.
4. Drop tests whose answer would not change a decision. The owner can add tests; the skill does not pad the set.

## Scoring classes (fcc-findings)
- **D**: counts and timings from measurement or annotated frames against the test's shot record.
- **M**: `qc.frames` screens with calibration; uncalibrated → information only.
- **J**: a blind reviewer (frames + one line of intent, no plan rationale) or the owner. A blind reviewer given only
  frames and intent found every major defect the owner named `[P1:EXP OS-08]`.
- A test's `result`: `pass` (all n pass), `partial` (some pass, or passes with a stated defect), `fail`, `not-run`
  (fixture/budget missing), `invalid` (spec, fixture or tool defect; does not count against the model).
