# Drift review: whole frames, metrics as tripwires

**Contents:** What drifts · Review protocol · Metrics policy · Calibration · Routing drift · What this skill does not
judge

## What drifts
Within a shot (gradual facial drift over a clip, textures that boil), between shots (face, age, build, costume detail,
skin tone, prop shape), between characters (two people averaged in one frame, swapped identities), and toward a
generic face `[HY; P1:06 §1.1]`. Back-turned and small faces drift first `[HY; P1:EXP OS-16]`. Logos, buttons,
jewellery and hand-held props change between generations (CK-22 [AI]).

## Review protocol
1. **Whole frame first**, at full size, against the identity spec invariants, the look sheet and the pack — not a face
   crop. Then 100 % contact crops (hands, feet, seats, edges). Identity, scale and integrity defects hide in crops and
   assemblies `[P1:EXP EXP-07-05, EXP-02-08, OS-01]`.
2. **Matching angles across cuts**: compare the frame with the pack reference of the same view and light, and with
   the first and last shot of the scene, not only its neighbour (cumulative drift) `[AI; P1:06 §1.1]`.
3. **In motion** for clips and anything post-processed: full frame rate; a fix that looks right on stills can flicker
   or float in motion (CK-36.M1) `[P1:EXP OS-14]`.
4. **Independent eyes**: the reviewer sees the frames and a one-line intent, not the generator's justification; a
   blind reviewer found every major defect the owner had named in the reference project `[P1:EXP EXP-12-07, OS-08]`.
5. Record findings in fcc-findings format; one defect per line; J findings stay J.

## Metrics policy
| Metric | Measures | Use | Limits |
|---|---|---|---|
| Face-embedding similarity (recognition-class embeddings) | face identity vs reference `[VP; S-AN-01, S-AN-09]` | tripwire | invariant to make-up, age, costume by design; weak on stylised faces; biometric data `[HY; P1:06 §1.1]` |
| Self-supervised feature similarity (subject consistency) | frame-to-frame stability `[VP; S-AN-13]` | tripwire within a clip | not a match to canon `[AI]` |
| Colour ΔE on skin / wardrobe patches | colour drift (CK-36.D1) | tripwire | lighting changes move it |
| Person count / detection | presence | tripwire | counting did not establish anatomy or placement `[P1:EXP EXP-02-05]` |
| Region sharpness ratio | assembly / upscale | tripwire | relative only |
Policy: metrics may reject gross defects automatically; humans accept. No metric score overrides a human verdict —
in the reference project the highest-scoring lip-sync method was the one the owner rejected `[P1:EXP X-02]`
`[AR; P1:06 §3]`. Never use an emotion classifier to judge expression (CK-32).

## Calibration (before a metric may block)
- Positive controls: approved frames of the same character across the project's angles and lights.
- Negative controls: the other cast members (the next-closest character) and deliberately wrong frames.
- Threshold *and* margin: a match must beat the next-closest character by a margin, not only exceed a threshold —
  true matches scored 0.43–0.67 while an invented face scored 0.41 with almost no margin to other characters in the
  reference project `[P1:EXP OS-07]`.
- Record metric model version, threshold, margin and controls in `drift_policy.metrics`; set `calibrated: true` only
  then. An uncalibrated check that warns on almost every take is noise and stays advisory `[P1:15 RM-G6, RQ-14]`.
- Thresholds are project data (T5), re-calibrated when the metric model or the generator changes.

## Routing drift (fcc-correction-loop)
| Observation | Likely origin | Correct first |
|---|---|---|
| Drift traced to two references disagreeing (two costume days, two faces) | reference-preparation | the pack (remove the contradiction, new version) |
| Drift in one view only | reference-preparation (coverage gap) | add the angle-matched reference |
| Drift toward another cast member | reference-preparation / casting distinguishability | role-separated references; distinguishing features (fcc-casting-identity) |
| Drift with complete, consistent references and spec | model-limitation (after two correct attempts) | method change: closer face size, split, re-cover; or escalate |
| Scale drift | identity spec / layout reference / generation spec | see fcc-casting-identity diagnostic order |
| Colour/exposure only, within grade range | none (post) | grade, not regeneration (CK-36.D2) |

## What this skill does not judge
Whether a performance is good (fcc-performance, fcc-review), whether a costume is right for the period
(fcc-character-look, human expert), whether consent covers a use (fcc-provenance-consent). It reports identity and
continuity facts against the pack and the spec.
