# Worked examples

**Contents:** 1 Period drama set extension (fictional) · 2 Generated domestic drama under a no-composite policy
(evidence case, generic wording) · 3 Sci-fi short: garbled screen text (fictional) · 4 Not repairing: the plan was
wrong

## 1. "The Salt Tax" (fictional, 1790s coastal drama, feature, hybrid capture + generation)
**Unit** SC-22/S04: wide of a harbour; a captured plate of the quay (real location, modern bollards and a power line)
plus a generated harbour beyond. **Policy** canon P-VFX-01 (2026-10-02): composites allowed; face edits banned.
**Method.** Composite: plate + rendered set extension (previs scene) + generated sea and sky element. Rejected:
generate the whole shot (layout must match the reverse angle S06, which is rendered; text and one reference do not bind
a layout) `[P1:EXP OS-12]`; capture only (no period harbour exists).
**Repair inside the plate.** Bollards and power line: cleanup/paint (rung 3), small, static, background, 4 s.
**Integration plan.** I3: plate blacks lifted by sea haze, code value 64 at 300 m; match element at equal depth. I2:
plate shot on a sensor with fine luminance noise; sample per channel from the sky region, regrain last. I5: plate
camera 1.6 m, 32 mm; render the extension from the same camera spec; vanishing lines of the quay continue. I6: locked
camera; masts in wind need blur equal to plate flags. I7: haze increases with depth; DoF deep (f/8).
**Acceptance.** Line and bollards gone for 0–4.0 s; no change on the actors (diff); I1–I8 met; no flicker in sky
seam at 24/1 fps; reverse S06 reads as the same harbour in the cut.
**Review.** Full rate, native 4K, whole frame; one F1: the generated sky boiled at 2.1–2.6 s (VFX-R2) → element
regenerated as a static sky plate (paid, via fcc-generation-planning, 1 attempt), then PASS. Owner acceptance requested.

## 2. Generated domestic drama, small apartment (evidence case from the reference production, generic wording)
**Policy** canon (dated): no masks, no composites, no pasted heads, props or mouths in frames or clips; clips are only
trimmed, reframed and graded `[P1:15 §8]` `[P1:EXP X-01]`. The skill therefore offers rungs 1, 2, 6, 7 only.
**Case A — stranger's hand** enters at 0.8–2.4 s of a 5 s clip `[P1:15 RM-G5]`. Used interval 2.6–4.8 s (the line
starts late) → defect outside the interval → **no repair**; note to the editor that the in-point must stay ≥ 2.5 s.
**Case B — window colour note on accepted clips.** Earlier, a per-frame window recolour looked right on stills, then
flickered in motion, put a patch on a face and made the window float `[P1:EXP OS-14]`. Under the current policy that
repair is not offered. Correct route: is it within grade range? Yes for hue → fcc-color with a tracked window
qualifier, reviewed in motion (CK-36.M1). Where the grade cannot reach (the base asset itself is wrong), impact list:
four accepted clips, their cost, options now / at grade / from the next scene `[P1:EXP OS-11]`; owner chooses.
**Case C — head leaves top of frame at the end.** Reframe within resolution impossible (generation at the delivery size,
crop factor would be 1.25 → VFX-L3 FAIL). Route upstream: camera spec on the axis of the defect (tilt, not pan)
`[P1:EXP OS-22]`. Not a VFX repair.
**Case D — two-person exchange keeps failing.** Same interaction failed twice with a verified spec → model limitation
→ re-cover as singles; succeeded at the first attempt `[P1:15 RM-ED3]` `[P1:EXP EXP-13-06]`.

## 3. "Orbit Nine" (fictional, near-future sci-fi short, fully generated, stylised world)
**Unit** SC-03/S11: a console screen shows garbled pseudo-text for 1.2 s; the audience must read "OXYGEN 12 %".
**Policy** canon P-03 (2026-11-01): region regeneration allowed for props and screens; no edits to faces.
**Ladder.** Trim: rejected (the readout is the beat). Reframe: rejected (text near the centre of interest). Paint:
rejected (screen reflects moving faces; 29 frames). Composite element: **chosen** — a rendered screen graphic tracked
onto the console, cheaper and deterministic, legible every time. Partial regeneration was rejected because generated
text garbles at a high rate (T4 capability card, dated) and would need several paid attempts.
**Integration.** I4: screen emits light on the operator's face — keep the original face (policy) and match the graphic's
luminance to the existing glow; I1 edges softened to the plate's focus; I2 regrain to the plate noise; I8 no pulse.
**Review.** Motion at 24000/1001 fps; text legible in the cut at speed (CK-01.E1); provenance: composed asset with the
graphic and the generated plate as ingredients (`compositeWithTrainedAlgorithmicMedia`) `[VP; S-AN-46]`.

## 4. Not repairing: the plan was wrong
A reviewer reports "the mug jumps hands" in S05. The ledger says left hand since S02; the generation spec for S05 says
right hand. Origin = generation specification (ledger-derived field missing). Correct route: fix the spec, re-derive,
regenerate via fcc-generation-planning. Painting the mug would leave the spec wrong for every later take (VFX-L2).
