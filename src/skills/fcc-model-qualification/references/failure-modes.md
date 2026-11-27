# Failure modes of model qualification

**Contents:** Table (failure → signature → diagnosis → correction → evidence) · When production contradicts a card

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Limitation promoted to craft rule | Plans or skills contain "never X", "always full body", "keep static" without model and date | T4 observation written as T1 | Rewrite as a scoped, dated card limitation; remove the rule from plans; owner records any creative compromise | `[P1:15 RM-PR5]`, `[P1:EXP X-20]`, `06` §6 rule 2 |
| Over-scoped proof | "Lip-sync works" after one pass with one speaker | Proof scope not stated | Verdict `qualified-with-limits` with n, speakers, size, length | `[P1:EXP OS-09]`, `[P1:15 RQ-28]` |
| Rate from single attempts | "100 % identity hold" from 1 run | n = 1 reported as a rate | Report counts ("1 of 1"), confidence `observed_once` | `[P1:EXP OS-21]` |
| Technique adopted without A/B | Conditioning trick in every spec; defect mix unchanged or worse | No controlled comparison | Same fixtures, one variable, blind scoring; drop the trick if it does not help | `[P1:15 RM-G2]` |
| Spec defect blamed on model | Card says "gaze not controllable"; spec used screen-relative gaze words | Test run on a defective spec | Mark test `invalid`; correct spec (named world target); re-run | `[P1:15 RM-E3]`, fcc-correction-loop |
| Model blamed after one spec fix | Limitation recorded although the second, corrected spec was never run | Stopped too early | Model-limitation requires the requirement unmet twice with a correct, complete spec | fcc-correction-loop stop condition 3 |
| Uncalibrated scoring | Every run "fails identity", or every run passes while a blind look disagrees | Metric without controls / no margin | Controls and margin; J decides until calibrated | `[P1:15 RM-G6]`, `[P1:EXP OS-07]` |
| Metric overrules the eye | Card ranks operations by metric score against the owner's choice | Metric treated as quality | Metrics reject; owner/blind J accepts | `[P1:EXP X-02]` |
| Generic fixtures | Card says qualified; first production shots fail | Tests used stock prompts, not the project's faces, sets, heights | Re-run with project fixtures; card states fixtures by hash | `[AI]` (camera test ancestor `[PK]`) |
| Silent model change | Same version string, results drift | Hosted update | Sentinel re-run; card `notes: suspect` until done | `06` §1.22 `[HY]` |
| Test turned into selection | Several attempts per test, only the best kept | Retries inside a test | Every attempt counted; re-runs are new test ids | fcc-production-economics |
| Paid test outside the gate | Spend not in gate ledger; no authorization id on the card | "Only a test" | Stop; all paid runs via the bound capability; report the breach to the owner | fcc-authority R-A4, `[P1:EXP EXP-12-04]` |
| Qualification spend hidden | Production cost per shot looks low; finished-minute cost does not reconcile | Calibration not booked as its own unit | Book `QUAL/<card-id>`; include in cost per finished minute | `[P1:EXP EXP-13-11]` |
| Batch of broken runs | Many paid runs fail identically (missing reference, wrong frame size) | No first-item inspection | Run the first item alone; gate the rest on it | `[P1:15 RM-M5]` |
| Stale card used | Shot design cites a card past `expires` | No expiry check | Treat as `untested`; sentinel re-run | `06` §6 rule 5 |

## When production contradicts a card
1. Check the production spec first: was it correct and complete for the capability? (If not, the card stands; fix the
   spec.)
2. Check scope: is the shot inside the card's scope (people, size, duration, operation, version)?
3. If both hold, the contradiction is a **new failure class** trigger: run the targeted test, then supersede the card
   or retract the limitation. Production continues with unaffected units meanwhile.
