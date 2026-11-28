# Worked examples

**Contents:** A Maritime period drama, hauling a net in rain (fictional) · B Generated domestic dialogue scene
(the reference production as an evidence case, generic wording) · C Regeneration decisions on five attempts

## A. Maritime period drama (fictional production)
*1890s fishing drama, three-person crew on a small deck at dusk, rain; 14 generated shots; budget 600 credits; retry
limit 3 per unit.*

**Beat SC-30.B2.** "The net catches; MAT is dragged to the rail; ELI grabs his belt." Directing: the audience must
understand ELI saves MAT without thinking.

**Planning.** Risk factors: three people, physical event (wet rope under load, rain, a body pulled against a rail), body
contact. One-generation attempt would be very-high risk (models fail out-of-distribution physics `[S-AN-22]`). Method:
split into three units —
- SC-30/S04a `video.from-key`, single on MAT: rope goes taut at 0.6 s, MAT's hands slide 0.3 m along it, his hips hit
  the rail at 1.8 s (primary). Gaze target: NET (world target). Risk high. Fallback: insert on hands only.
- SC-30/S04b `video.between-keys`, ELI's arm and hand closing on the belt (end key = hand on belt), 2.0 s, risk high.
- SC-30/S04c `video.from-key`, two-shot after the save, both breathing hard, no contact action, risk medium.
Rain and deck water: environment plate rendered from the 3D boat set, held fixed; people generated on it where the
project allows composites; the project's policy decides.

**Spec check.** `check_generation_spec.py` flags S04a: `cut_duration_s` 2.4 + handles 0.5+0.5 > `duration_s` 3.0 (GS-D2)
→ duration 3.5. It flags a provider note without `as_of` (GS-D8) → date added from the card.

**Gate.** `python3 -I .fcc/runtime/fcc.py check generation.video.submit SC-30/S04a --estimate 18` → G-REF-FRAME deny: the start frame was
re-exported after the lock (hash differs). Diagnosis: a colour-space re-export; review the new frame, re-lock, re-run the
check → ALLOW. No owner contact needed.

**Result.** S04a accepted at attempt 2 (attempt 1: stochastic stranger hand at 2.1 s inside the used interval; retry with
no change). S04b failed twice with a correct spec (hand closes on air) → model-limitation → fallback: the belt grab is
covered by S04c's start state (ELI already holding the belt) plus the sound of the grab; editing confirms the cut works on
the animatic.

## B. Generated domestic dialogue scene (production evidence, generic wording)
- A towel thrown from one character to another inside one clip was thrown twice, or waved for 3 s and thrown late, even
  with explicit order and timing; the split into a throw shot and a catch/reaction shot, with the towel leaving
  picture-right and entering from the left, was the working method `[P1:15 RM-O2, RM-ED3, RM-E6; P1:EXP EXP-08-01]`.
- A two-face shot needing an off-screen look failed in every recorded still attempt; the director re-covered it as two
  singles, each accepted at its first attempt `[P1:15 RM-E4; P1:EXP EXP-06-08]`. Recorded as a dated T4 note, not as
  "never two faces".
- 35 clips were generated from start frames replaced the same day when the set moved to a 3D build — about a quarter of
  all credits superseded upstream `[P1:15 RM-M1, §2]`. The lock sequence and the G-REF-FRAME gate exist for this.
- Colour differences between takes were first sent to regeneration; they belong to the grade `[P1:15 RM-M4]`.

## C. Regeneration decisions on five attempts (BM-13 style)
| Attempt observation | Class | Decision |
|---|---|---|
| Morph of a background object at 3.9 s, used interval ends 3.5 s | stochastic-artefact (outside interval) | accept; trim |
| Look lands on the lens; partner 9° off the lens axis in the camera spec | planning-defect | camera spec back to cinematography; no retry |
| Exposure 0.7 stop under the neighbouring shot | grade-recoverable | grade |
| Hand reaches before the line is spoken; spec puts the reach after the line | behaviour-miss (first) | one variable: trigger moved into mechanics ("after the last word"); hypothesis written |
| Same reach-before-line again after the change | model-limitation (second with correct spec) | fallback split: line single + reach insert |
