# Failure modes of sound design and mix

**Contents:** Table (failure → signature → diagnosis → correction → evidence) · Diagnostic order

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Sound planned after picture | Review: "not enough sounds", actions and laughter missing after picture lock | No cue sheet from blocking/performance before the edit | Build the sheet from the sources; coverage check; add cues | `[P1:15 RM-S3, RQ-16]`, CK-38.D2 |
| Level by ear rounds | Same bed moved several times, owner still unsatisfied | No measured reference; masking not measured | Level relative to measured dialogue; masking measure; A/B with numbers | `[P1:15 RM-S3]`, CK-39.D2 |
| Stale cues after a new pick | Steps and door slams early or late in the new cut | Cues not bound to the pick | `pick` per cue; `--edl` check; re-time changed units only | `[P1:15 RM-S4]` |
| Ambience jump at every cut | Hiss/room changes on each picture cut | Clip-embedded beds or one bed per shot | One bed per space and time across cuts; mute clip beds | CK-38.D1, CK-38 [AI] |
| Dead silence under dialogue | Speech floats in a void, edits audible | No room tone/bed | Room tone and bed under the whole scene | CK-38 signatures `[VP; S-CK-31]` |
| Generic or wrong world | Same birds in every exterior; modern traffic in a period scene; summer insects in winter | Generated or library bed not checked against canon | Re-source against canon world facts; CK-38.M1 then listen | CK-38 [AI], CK-40 |
| Perspective contradicts picture | Dry close effects on a wide; cathedral reverb in a small kitchen | Synthetic dryness; wrong space type | Reverb and level by shot scale and space; worldize | CK-37.M1 `[VP; S-CK-28, S-CK-31]` |
| Off-screen source from the wrong side | Door heard left, character looks right | Pan by screen side, not world position | `perspective.position` as world id; derive pan per camera | CK-37.D1, CK-16 |
| Off-screen people silent | A present neighbour or child never heard; scene feels empty | Presence not turned into sound | `offscreen:` cue or declared silence | `[P1:15 RQ-25]` |
| Reaction to nothing | Character startles with no sound | Stimulus `sound:` cue missing or late | Add/align the cue at the stimulus time | CS-D6, `[P1:15 RM-P3]` |
| Logjam | Everything at once, nothing clear | Too many layers of the same band | Thin to ≤ ~5 distinct layers; prioritise | `[VP; S-CK-31]` (heuristic) |
| Mickey-mousing by effects | Every gesture gets a sound; comic in a drama | Over-literal Foley | Spot contacts that matter; character over literal | `[AP; S-PR2-27]` |
| Loudness by the wrong method | Meter pass, distributor fail | Programme vs dialogue-gated | Mix to the spec method | `[VP; S-GAP-06]` |
| Dropout in deliverable | Gap/click only in the file | Render path | Re-render; integrity check | `[P1:EXP OS-13]`, CK-38.D3 |
| Regeneration for a mix defect | Paid SFX re-runs, same problem | Masking/level routed to generation | Route to mix | fcc-correction-loop |
| Coverage counted as quality | Coverage PASS, scene still sounds thin | Coverage proves presence only | Listening review CK-38.J1/E1 | script limits |

## Diagnostic order
1. Is the picture the current pick (stale cue)? 2. Is the cue there at all (coverage)? 3. Is it in the right world
(canon place, period, weather)? 4. Perspective (scale, space, position)? 5. Balance and masking against the measured
reference? 6. Render integrity? Only then question the design taste (F4/F5).
