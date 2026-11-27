# Production design failure modes

**Contents:** failure → signature → diagnosis → correction → evidence (14 entries). Origins use the
fcc-correction-loop taxonomy; checks use CK ids and the checker's ES ids.

| # | Failure | Signature | Diagnosis (earliest artifact) | Correction | Evidence |
|---|---|---|---|---|---|
| PD-F1 | Convincing but spatially wrong | Renders or frames look photographic; an extra window, missing table, feature on the wrong wall, wrong reverse | environment-geometry: views not derived from one scene version, generated from text, or a duplicate in the spec | Fix spec (ES-04) → rebuild → re-render *all* views; reverse angles from geometry | `[P1:EXP EXP-01-01, OS-12]`, CK-10.D1 |
| PD-F2 | Correct but reads fake | Layout matches the spec; surfaces uniform, edges pristine, no contact shadows, visible texture repeats | realism: materials/wear/detail, not geometry | Realism pass (photoreal §4–6); keep geometry locked; re-judge realism only | `[P1:EXP EXP-01-09]`, S-P3-PD-01 |
| PD-F3 | Dimensions from intuition | Owner/expert says an object "does not exist like that"; blocking later moves | spec dimension with no `dimension_source` | Source it (ES-08), version the spec, set blocking/camera to `needs-recheck` | `[P1:15 RM-PD1]`, CK-40.D2 |
| PD-F4 | Silent elevations | Reach, seated eye-lines or framing computed against guessed heights | spec incomplete in z | List assumptions with confirmer; get confirmation before previs depends on them | `[P1:15 RM-PD5]`, CK-08.D2 |
| PD-F5 | Two sources of truth | Approved picture and model numbers disagree; each department uses a different one | missing `authority_order` | Declare the order, log the delta, apply the winner to the model | `[P1:15 RM-PD2, RQ-17]` |
| PD-F6 | Convention ambiguity | A door/feature lands on the opposite side after a hand-off | axes or hinge labels without a declared convention | Coordinates + declared axes; ES-03 hinge check; re-verify proposed fixes | `[P1:15 RM-PR2]`, S-P3-PD-03 |
| PD-F7 | Weak plate check | A generated or rendered plate passes an automatic check but shows a free-standing appliance or missing floor | QC by too few edge lines; approved plate treated as proof | Region-class check (floor/wall/furniture) vs the model per frame; calibrate checks with controls | `[P1:15 RM-PD3, RQ-14]`, CK-08.M2 |
| PD-F8 | Generator redraws the room | Set changes inside a clip, especially when a person occludes a detailed area | weak geometric conditioning (generation-specification / model-limitation) | Lock set geometry outside the generator (render/plate); keep detailed pieces out of walk paths; record the limit as dated data | `[P1:15 RM-PD4; P1:EXP OS-15]` |
| PD-F9 | Too new / too old | "Looks newly built"; or uniformly filthy | wear not designed from use | Wear pattern per material from use and period | `[P1:15 RM-PD6]`, S-P3-PD-04 |
| PD-F10 | Render artefacts shown | Grey proxies visible, black volume boundary at a frame | build/render QA skipped | Render QA checklist before any review | `[P1:15 RM-PD7]` |
| PD-F11 | Dressing diverges from script | Object on a different surface than the script's state | dressing configured separately | Derive dressing states from the ledger; fix the dressing | `[P1:15 RM-CS4]`, CK-22.D1 |
| PD-F12 | Prop identity or scale drift | Recurring prop changes form; toy comes out ride-on size | no approved reference / no scale anchor | One approved reference per recurring prop with dimensions relative to a hand or furniture | `[P1:15 RM-CS3, RM-H4]`, CK-13.M1 |
| PD-F13 | Bulk single-image approval | A defect in the approved master propagates into several shots | approval without cross-angle board or motion test | Multi-angle board + short motion test before deriving anything | `[P1:EXP OS-03; P1:15 RQ-23]` |
| PD-F14 | Anachronism / misrepresentation | Modern object or generic "historical" décor; stereotyped culture | research pack missing or not applied; model "certified" authenticity | Deny/allow lists (CK-40.M1); expert question (CK-40.J1) via fcc-review | CK-40; BM-22 |

## Diagnostic order
1. Is the spec internally consistent? (`check_environment_spec.py`) → if not, origin = spec.
2. Do the renders match the spec, view by view? → if not, origin = model/build.
3. Do generated frames match the approved renders? → if not, origin = reference preparation / generation spec /
   model limitation (fcc-consistency-references, fcc-generation-planning).
4. Only then: realism (materials, wear, detail, light).
Stop at the first level that explains the evidence; never repaint a render to hide a spec error.
