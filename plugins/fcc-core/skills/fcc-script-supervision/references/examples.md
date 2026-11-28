# Worked examples

**Contents:** A Period mystery, night train (fictional, not the reference production) · B Generated domestic dialogue scene (the reference production as an
evidence case, generic wording) · C Correction routed to the earliest artifact

## A. Period mystery, night train (fictional production)
*1950s railway mystery, 6 scenes on two story days, studio-built sleeper compartment plus generated exteriors.*

**Breakdown.** SC-21 and SC-22 are both "N2" (night of day 2): SC-21 ends with the conductor's knock, SC-22 is
"moments later". The script-to-canon diff finds the script's "her red gloves" vs canon look LK-INS-N2 (grey gloves,
dated 2026-11-18); a later canon entry of the same rank (2026-11-22) says "gloves red from SC-19 on" → newest dated
binding rule at the same authority level wins: red, matching the script; the report says which rule won. Had the red
gloves come only from a director note (a lower rank than canon), the conflict would be a question for the owner, not a
date comparison (fcc-authority R-A1).

**Ledger (excerpt).** Items: PR-cig (hero, states unlit/lit/one-third/half/stub), PR-letter (hero, folded/open),
PR-gloves (story), PX-berth-lamp (practical), DR-compartment (door, sliding). Characters: CH-INS (inspector),
CH-WID (widow), CH-CON (conductor, present in the corridor, heard only in S03).

| Shot | covers | state_in → state_out (declared changes) | visibility |
|---|---|---|---|
| S01 two-shot | L01–L02, A1 | PR-cig unlit → lit (A1: CH-INS lights it, right hand, 2.0 s) | seen INS, WID |
| S02 single WID | L03–L04 | PR-cig lit → one-third (A2: smokes during L03) | seen WID; INS present, in field? no (camera.verify) |
| S03 single INS | L05, A3 | PR-cig one-third; DR-compartment closed → open 0.3 m (A3: knock, door slides) | seen INS; CH-CON heard only |
| S04 insert | A4 | PR-letter folded → open (A4: WID unfolds it, both hands) | seen WID hands only (partial) |

**Checker result.** One F1: S03 `state_in` has PR-cig "lit" while S02 ends "one-third" (state teleport, SS-D1). One
F4: L05 has no listener on screen (SS-D5). Correction: the ledger had copied S01's state; fixed in v2. The F4 goes to
editing, which decides an over-the-shoulder reaction is not needed because the knock is the reaction.

**Generated exterior review.** The window plate shows a daylight sky in N2 → light/time drift (CK-23.D1) routed to the
generation spec (time of day missing in the spec), not to a retry.

## B. Generated domestic dialogue scene (production evidence, generic wording)
*A shared-flat kitchen, mother, child and two neighbours; segment of 33 generated shots.* Evidence: `[P1:15 §3.7]`.

- Two neighbours stay seated at their marks throughout. Frames picked from prompts that listed only the speakers showed
  empty chairs; 28 frames were picked before the owner noticed (RM-CS1). Ledger correction: both neighbours `present`;
  per shot `in_camera_field` from the camera model; either `seen` or a named occluder.
- The opposite rule ("everyone whose place is in the field must be visible") had earlier forced 3–4-person frames and
  collages (OS-05). The ledger keeps both questions separate.
- 14 prop swaps in 32 frames (saucepan, toy vehicle, basket, glass) traced to props without approved references
  (RM-CS3): hero/story items now need a reference with hash (SS-D9).
- Burner states undefined until a per-shot table existed (RM-CS5); a "front left, nearest to us" burner lit the wrong
  one at that angle (RM-E5): world ids for each burner.
- A towel thrown across a split pair of shots leaves picture-right in the first and enters from the left in the second;
  the exit/entry sides were part of the record by design (RM-E6, positive case).

## C. Correction routed to the earliest artifact
A generated clip shows the kettle on the left counter; the script says it is on the right counter (RM-CS4 pattern).
Diagnosis: the start frame was rendered from the set build, whose dressing file placed the kettle; the ledger had been
filled from the same dressing file instead of from the script. Earliest defective artifact: the ledger (derived from
the wrong source), then the dressing config. Correction: re-derive the ledger from the script (v2), file a change
request for the dressing config (the set was approved), mark the start frame and the clip `needs-recheck`. Not a
regeneration request: regenerating from the same frame repeats the defect (fcc-correction-loop).
