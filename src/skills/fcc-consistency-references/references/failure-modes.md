# Failure modes — consistency references

**Contents:** Table · Diagnostic order

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Spend on superseded references | Clips generated from start frames replaced the same day | Paid work before inputs were reviewed and locked | Lock before spend; G-REF-FRAME; tag waste "superseded upstream" | `[P1:15 RM-M1, §2]` (≈ 26 % of credits) |
| Environment references made before the set | Most generated room references rejected; rooms inconsistent across angles | Environment identity sought from a generator instead of geometry | Approve the set first; references from plates/renders | `[P1:15 §2]` (26 of 30 rejected); `[P1:EXP OS-12]` |
| Self-certified picks | Picks pass self-QC, fail independent strict audit | Producer judged its own output; counters as QA | Independent whole-frame review before approval | `[P1:15 §2]` (30 of 32 failed); `[P1:EXP EXP-13-09]` |
| Method regression | New tool drops references and rules the old flow enforced | Method change without carrying checks over | Carry over every check or have the owner retire it | `[P1:15 RM-M2, RQ-18]` |
| Mixed identities | One character wears another's item; faces blend | Too many references in one call, roles unlabelled, contradictory | Fewer, role-labelled, non-contradictory references | `[P1:EXP EXP-07-08, OS-10]` |
| Passport poses | Characters face camera, stand stiffly | Identity portraits doubled as pose references | Separate identity and pose/expression roles | `[P1:15 RM-P4]` |
| Prop swaps | Recurring prop changes kind between shots | No approved prop reference or ledger state | One approved reference per recurring prop; ledger | `[P1:15 RM-CS3]` |
| Prop at wrong scale | Toy comes out ride-on size | Reference alone on a plain background | Reference in a hand / next to known object; spec size | `[P1:15 RM-H4]` |
| Redrawn room / wrong reverse | Furniture on the wrong side in a new angle | Angle generated from text | Plate/render for every angle; FS-05 | `[P1:EXP OS-12]`, `[P1:15 RM-PD4]` |
| Master defect propagates | Same stain/window error in many shots, seen late | Bulk single-image approval; no cross-angle board | Consistency board + motion test before derivation | `[P1:EXP OS-03]` |
| Guide leakage | Mannequins/markers visible in output | Layout reference passed where it is copied | Keep guides out of copied slots; FS-12 | `[P1:15 RM-G5]` |
| Collage frame | Scale, grounding, edge and sharpness mismatches | Frame assembled from pieces | Whole-frame generation or declared composite with whole-frame QC | `[P1:EXP OS-01; P1:15 RQ-22]` |
| Soft references | Faces soft in video despite "2K" files | Upscaled crops; no resolution ledger | Native-size check; resolution ledger | `[P1:EXP OS-06]` |
| Start frame shows the event done | Wheel already off, object already placed | Frame described the shot's content | Before-state from the ledger; FS-01 | `[P1:15 RM-CS2]` |
| Missing people in frame | Seated characters vanish from frames that show their place | Presence not checked against the ledger | FS-04 vs ledger | `[P1:15 RM-CS1]` |
| Metric noise or false pass | Identity warning on every take; or two different people pass | Uncalibrated metric; face-only | Calibrate with controls and margin; whole-person review | `[P1:15 RM-G6; P1:EXP OS-07]` |
| Reroll of accepted work | New defects appear in clips that were fine | Regeneration for an unrelated note | Change-impact list; owner chooses now / grade / next | `[P1:EXP OS-11, EXP-13-08]` |
| "Accepted" by nobody | Agent picks labelled accepted | Acceptance provenance missing | approved_by with record; RP-D7 | `[P1:EXP X-17; P1:15 RQ-21]` |
| Edited in place | Approval points at a different file than reviewed | Overwritten file, same version | New version, new hash; RP-D2/D6 | `[HY; P1:06 §1.23]` |
| Spec uses a candidate frame | Paid call conditioned on an unreviewed image | Spec not checked against the pack | RP-D5 before lock | fcc-production-economics |

## Diagnostic order (drift or inconsistency in generated media)
1. Is the defect visible on the whole frame and in motion, and does it contradict the identity spec, look sheet,
   ledger or pack? If it contradicts nothing written → canon-ambiguity: ask the owning skill, not the generator.
2. Did the generation spec use only locked pack references, with roles? Run `check_reference_pack.py --spec`.
   No → generation-specification.
3. Is the pack complete for this view, light and story day, and free of contradictions? No → reference-preparation.
4. Was the reference itself faithful to the spec (scale cue, whole person, before-state)? No → re-prepare it.
5. Are the upstream sources right (identity spec numbers, look sheet, approved set, camera spec)? No → that skill.
6. All correct, defect repeated twice → model-limitation; method change or escalate (fcc-correction-loop).
