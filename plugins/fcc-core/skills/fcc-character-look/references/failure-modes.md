# Character look failure modes

**Contents:** failure → signature → diagnosis → correction → evidence (13 entries). Origins follow the
fcc-correction-loop taxonomy; LS ids are `scripts/check_look_sheet.py` checks.

| # | Failure | Signature | Diagnosis (earliest artifact) | Correction | Evidence |
|---|---|---|---|---|---|
| CL-F1 | Face passes, person does not | Same face score, different build, age or clothes | identity QC reduced to the face | Whole-person review (age, build, costume, face, margin to nearest other) | `[P1:EXP OS-07; P1:15 RQ-27]` |
| CL-F2 | Wardrobe leaks between characters | One character wears another's headscarf or coat | too many / unlabelled references in one request (reference-preparation) | Cap and role-label refs; distinct cues per character | `[P1:EXP EXP-07-08]` |
| CL-F3 | Passport posture | Characters stand frontal and stiff in every frame | identity portrait used as pose/costume ref | Separate identity, costume and pose references | `[P1:15 RM-P4]` |
| CL-F4 | Look reset between shots | Dirt, wetness, food stains vanish; costume colour shifts after regeneration | state not specified per shot, or variant reference missing | State in ledger + variant reference (LS-04) | `[CK-22 AI signatures]` |
| CL-F5 | Injury regression | Bruise yellowing in an earlier story day than the fresh bruise | look sheet stage wrong (continuity) or wrong variant used (reference-preparation) | LS-02; fix whichever artifact is wrong, not both | CK-22.D1 |
| CL-F6 | Damage before its event | Start frame shows the torn sleeve the shot is about | start state described as content | Before-state in the shot record; event in the spec | `[P1:15 RM-CS2]` |
| CL-F7 | Invariant dropped | Glasses or scar missing in some shots | invariant absent from look or reference | LS-05 (F2); restore; a departure is reserved | RQ-27 |
| CL-F8 | Jewellery/side flips | Ring changes hand; watch appears and disappears | detail not a ledger item; no detail reference | Detail reference with side; ledger item | `[CK-22]` |
| CL-F9 | Identity lost in wides/back views | Figure reads as another character | face too small; look cues not distinctive | Strengthen silhouette/colour cues; visible face in start frame where identity matters | `[P1:EXP OS-16 (HY)]` |
| CL-F10 | Scale error blamed on the generator | Head-top gap off by a few centimetres | heels/hat/hair volume not in the expectation | Add `height_delta_m`; recompute CK-13.D2 expectation | CK-13.D2 `[AI]` |
| CL-F11 | Recolour flicker | Garment recolour fine on stills, flickers in motion | post fix reviewed on stills | Review in motion; small shifts to grade | `[P1:EXP OS-14; CK-36.D2]` |
| CL-F12 | Late look note re-rolls accepted shots | New errors appear in previously accepted shots | regeneration used as an edit | Impact list + cost; owner chooses now / grade / next scene | `[P1:EXP OS-11]` |
| CL-F13 | Generic period / culture | "Historical" costume mixing eras; stereotyped dress | research bible missing; model judged authenticity | Research bible; LS-08; CK-40.J1 to a human expert | CK-40 |

## Diagnostic order
1. Run `check_look_sheet.py`: is the sheet itself consistent? If not, origin = sheet.
2. Does the shot's generation spec name the right look id and state? If not, origin = generation specification.
3. Did the reference set contain the right whole-person/state variant, only approved, few and role-labelled? If not,
   origin = reference preparation.
4. Correct, complete inputs and repeated drift → model limitation → change method or escalate (fcc-correction-loop).
Never edit the look sheet to match a wrong frame.
