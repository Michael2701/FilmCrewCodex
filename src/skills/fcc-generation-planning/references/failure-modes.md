# Failure modes: generation planning

**Contents:** each row: failure → signature → diagnosis → correction → evidence.

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Spend before lock | Paid clips superseded the same day by a new set or new frames | Generation started while set, frames or directing were still changing | Lock sequence; gate G-REF-FRAME; exploration on free capabilities only | `[P1:15 RM-M1, §2]` |
| Regeneration roulette | Same defect over several attempts | Retry without diagnosis; planning defect treated as stochastic | Failure class + observation + hypothesis + one variable; planning defects upstream | `[P1:15 RM-M3; 06 §1.20]` |
| Adjective performance | Smiles where the beat is grief; "glares" ignored | Emotion words instead of mechanics; smiling frontal references | Mechanics per beat; angle/expression references separate from identity | `[P1:15 RM-P1, RM-P2, RM-P4]` |
| Lens gaze | Actor looks into the lens | Screen-relative gaze wording, or the target placed near the lens axis | World-id gaze target; compute gaze-to-lens angle; fix the camera spec | `[P1:15 RM-E3, RM-C3]` |
| Action order lost | Second clause executed first or mid-line | Two actions in one clip; ordered wording not honoured | Split, or start+end keys; one primary action | `[P1:EXP EXP-08-01; P1:15 RM-O2]` |
| Reaction off its trigger | Movement delays the line; reaction lands after the cut | Beats not timed inside the plan length; clip length mismatch | Beats with times, triggers; clip = cut + handles | `[P1:15 RM-P3, RM-D2]` |
| Event already done | First frame shows the result of the shot | Start state copied from the shot content | Start state from ledger `state_in` | `[P1:15 RM-CS2]` |
| Missing or extra people | Empty chair; stranger or double appears | Presence vs visibility merged; many people in one generation | in_frame ⊆ present from the ledger; risk high; re-cover | `[P1:15 RM-CS1, RM-G1, RM-G5]` |
| Identity blend | Two characters mix features or costume | Too many or mixed references; small/back-turned face | Capped role-labelled set; identity-critical shots get a visible face of usable size `[HY]` | `[P1:EXP EXP-07-08, OS-16]` |
| Prop scale or swap | Toy rendered ride-on size; object identity changes | Reference without scale; no approved reference | Scale in physical constraints; approved prop reference | `[P1:15 RM-H4, RM-CS3]` |
| Unscripted hazard prop | A lit match where the script has none | Spec carried a prop outside its scripted shots | Ledger-derived props only; review against script | `[P1:15 RM-O3]` |
| Negative prompt reliance | Forbidden element appears anyway | `must_not` written into the prompt as a fix | `must_not` as review criteria; remove the cause from inputs | `[P1:EXP EXP-08-04]` |
| Over-generalised limit | A rule seen on one model applied to every model | Note without scope and date | Dated scoped T4 note; re-qualify per model | `[P1:EXP X-20, OS-04; P1:15 RM-PR5]` |
| Method regression | New tool drops references and checks the old flow enforced | No carry-over of checks | Carry every check over or have it retired | `[P1:15 RM-M2]` |
| Wrong tool for the defect | Colour/exposure differences regenerated | Recoverable defect routed to generation | Route to grade | `[P1:15 RM-M4]` |
| Batch blind spot | Overnight batch of headless or empty placements | No first-item inspection | Run the first item alone; gate the rest | `[P1:15 RM-M5]` |
| Double payment | Infrastructure failure → resubmission → two charges | Retry without checking job status | Check the instrument ledger; resume, do not resubmit | `[P1:EXP EXP-13-10]` |
| Re-roll of accepted work | Fix for a base asset re-rolls locked clips and brings new errors | No impact analysis | List affected locked shots and cost; owner chooses now / grade / next scene | `[P1:EXP OS-11]` |
| Self-acceptance | Agent picks labelled "accepted" | One status for picks and approvals | Acceptance provenance; only owner/director acceptance locks | `[P1:15 RQ-21, X-17]` |
| Gate bypass | Provider called directly; guard flag disabled | Convenience path outside the binding | Only the bound capability; a gate deny is fixed at its cause | `[P2:14 §4.4 B1–B7]` |
| Camera fix on the wrong axis | Pan approved for a vertical crop | Fix chosen by name | Re-check the fix over time on the defect's axis (tilt/height) | `[P1:EXP OS-22, X-08]` |
| Physics shot as one generation | Liquids, cloth, falls implausible | Physical event not flagged | Flag in breakdown; risk very-high; plate, composite or re-design | `[S-AN-19, S-AN-22; 06 §1.16]` |
