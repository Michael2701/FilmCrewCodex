# Failure modes of VFX supervision and repair

**Contents:** Table (failure → signature → diagnosis → correction → evidence) · Diagnostic order

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Banned method recommended | Sheet offers a composite or mask the project retired | Policy not read, or an older rule used | Read canon policy (newest dated rule); remove the method; escalate only with rule id and evidence | `[P1:EXP X-01, EXP-07-03]` |
| Repairing a planning defect | Same defect returns in the next take or the next shot | Origin was spec, blocking or camera, not the shot | Route upstream; correct the earliest artifact; re-derive | fcc-correction-loop; `[P1:15 §2]` |
| Regeneration roulette | Several paid attempts, no failure class, no changed variable | Retry without diagnosis | Failure code + observation + hypothesis + one variable; stop at the limit; re-cover | `[P1:15 RM-M3, RQ-13]`; `06` §1.20 |
| Collage frame | Per-piece checks pass; whole frame shows wrong scale, cut limbs, mixed textures | Assembly hid whole-frame defects | Whole-frame review (VFX-R5); simpler method or re-cover | `[P1:EXP OS-01]`, `[P1:15 RQ-22]` |
| Still-approved temporal fix | Flicker, floating region or patch on a face in motion | Reviewed on stills | Motion review at full rate; tracked single correction instead of per-frame paint | `[P1:EXP OS-14]` |
| Detail loss through passes | Faces soft, waxy; sharpness falls each pass | Chained edits and rescales | Resolution ledger; cap passes; measure sharpness at native size; go back to the one-pass source | `[P1:EXP OS-06, X-19]`, `[P1:15 RM-G3]` |
| Upscale disguised as reframe | Punch-in looks soft or invents detail | Crop factor > 1 without a declared enhance step | VFX-L3; reframe within native or re-cover | `[P1:15 RQ-26]`; `06` §7 |
| Repair re-rolls accepted work | New errors in shots that were right | No impact analysis before regeneration | List affected locked shots and cost; options now / in post / next scene | `[P1:EXP OS-11]`, BM-28 |
| Colour sent to regeneration | Paid retries for a white-balance shift | Wrong tool | Route to fcc-color | `[P1:15 RM-M4]`, CK-36.D2 |
| Scope creep of a regenerated region | Changes outside the mask or after the window | Region/time bounds not enforced or not diffed | Diff outside region must be empty (VFX-R4) | `[HY; 06 §1.20]` |
| Mismatched blacks or grain | Element "sits on" the plate | Integration targets not planned | Plan I2/I3 before work; regrain last; per-channel match | `[PK; 02B R-C6-04]`, `[VP; S-P3-vfx-01]` |
| Edge fringes | Dark or bright halo after colour correction | Correction applied to a premultiplied element | Unpremultiply → correct → premultiply → merge | `[VP; S-P3-vfx-02]` |
| Baked grade in a VFX final | Colourist cannot match; archive holds only a display look | Pre-grade burned in | Deliver ungraded; CDL sidecar | `[VP; S-GAP-11, S-GAP-13]` |
| Metric picks the repair | "Best score" version chosen over the human pick | Metric treated as acceptance | Metrics only reject; record the human verdict | `[P1:EXP X-02]` |
| Self-review accepted | Maker's own check reports clean over a visible defect | No independent eye | fcc-review packet for composites and face-adjacent repairs | `[P1:15 RM-PR1, RQ-03]` |
| Performance changed by repair | Expression, gaze or mouth altered by paint or region regeneration | Repair crossed into performance | Treat as a performance/identity change: director/owner decision; consent if a real likeness | fcc-authority; `06` §4 |
| Guide leakage repaired instead of prevented | Mannequins or guides keep appearing | Conditioning method leaks | Paint this one; change the conditioning upstream for the rest | `[P1:15 RM-G5, RM-G2]` |
| Method adopted from one A/B | Method fails on the next shot class | Proof scope not stated | State n, shot size, length, people; re-test per class | `[P1:15 RQ-28]`, `[P1:EXP OS-09]` |

## Diagnostic order when a repair fails review
1. Was the origin right (VFX-L2)? 2. Is the policy current (VFX-P1)? 3. Is the reviewed file the sheet's hash? 4. Was it
reviewed in motion at the delivery rate? 5. Which integration target fails (I1–I8)? 6. Is the defect still inside the
used interval after the editor's latest trim? Only then choose another rung.
