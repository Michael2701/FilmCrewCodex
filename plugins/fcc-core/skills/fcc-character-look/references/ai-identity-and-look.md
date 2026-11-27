# Look and identity in generated production

**Contents:** 1 Whole-person identity · 2 Which look elements are identity · 3 References by role · 4 Reference sets
per shot · 5 Small, distant and back-turned figures · 6 Checking frames · 7 Correction routes · 8 What stays T4

## 1 Whole-person identity
In live action the same actor guarantees identity; in generated shots identity "has to be re-imposed every time"
and covers "silhouette, proportions, gait, hands, hair, costume state per scene, age state, injuries and dirt
progression" `[AI; 06 §1.1]`. A face-similarity check passed every frame of a character a blind reviewer saw as "two
different women" (different build and age) `[P1:EXP OS-07]` → identity QC covers age, build, costume and face, with
the margin over the next-closest character `[P1:15 RQ-27]`. Recognition embeddings are built to ignore make-up, age
and costume, so they cannot police the look `[HY; 06 §1.1]`.

## 2 Which look elements are identity
Identity invariants (from fcc-casting-identity canon): features the audience uses to recognise the person — glasses,
a scar, a hairstyle, a signature coat, a ring. They appear in every look unless canon or a dated decision says
otherwise (LS-05, F2). Variable look elements (today's shirt, wet hair) change by story day and state. Keep the split
explicit: "invariants vs creative variables" `[AR; 12 casting-identity card]`.

## 3 References by role
Every reference has a declared role and approval status; unapproved references stay out of the pipeline because "what
goes in tends to come out" `[AR; 06 §1.14]`. Roles used here: `whole-person` (front, three-quarter, back, full body,
in this look and state), `costume`, `hair`, `makeup`, `detail` (fastenings, jewellery side, embroidery), `period`,
`fabric`. Identity portraits are not costume references: frontal studio portraits used as references produced
"passport" posture `[P1:15 RM-P4]`. Performance reference clips are acting references, not look references; flag the
look they wear or mark them identity-neutral `[P1:EXP EXP-10-01, EXP-10-02]`.

## 4 Reference sets per shot
- Cap and role-label the set; five to seven references in one request mixed identities (one character wore another's
  headscarf) `[P1:EXP EXP-07-08]`.
- Match references to the shot's angle and light; a differently framed reference can re-frame the shot
  `[P1:EXP EXP-07-08]`.
- Characters who share a frame need *distinct* look cues (colour, silhouette, headwear), or the generator blends them
  `[AI; 06 §1.1 "averaging"]`.
- Approve stills before motion: a look defect in a start frame is carried into every frame `[AI; P1:EXP EXP-07-04]`.
- Keep appearance in visual inputs; describe *changes* (gets wet, tears the sleeve) as events in the generation spec
  `[P1:EXP EXP-07-09]`.

## 5 Small, distant and back-turned figures
Faces around 80 px did not carry identity, and a back-to-camera start produced faces identified as other characters
`[P1:EXP OS-16]` — `[HY]` with a provider-specific threshold. When the face cannot carry identity, costume, hair and
silhouette must; check them first in wides and back views. Identity-critical shots need a visible face in the start
frame (fcc-generation-planning decides).

## 6 Checking frames (whole frame, then crops)
Inspect the full frame and 100 % crops of contact and detail areas `[P1:EXP EXP-07-05]`. Per character in frame: look
id correct for the scene; invariants present; items present, colour and side (ring on the right hand); state correct
(wet, torn, wound stage); no item borrowed from another character; jewellery, buttons, tattoos stable
`[CK-22 AI signatures]`. Metrics are tripwires; humans accept `[P1:EXP EXP-07-06; fcc-findings M class]`.

## 7 Correction routes (earliest artifact)
| Evidence | Origin | Correct here |
|---|---|---|
| Sheet says the wrong state for the scene | continuity (sheet) | look_sheet, then ledger |
| Sheet right, wrong look in frame, reference pack had the wrong state variant | reference-preparation | reference selection (fcc-consistency-references) |
| Item borrowed from another character, many refs in one request | reference-preparation / generation-specification | fewer, role-labelled refs; distinct cues |
| Spec omitted the state change event | generation-specification | generation spec (fcc-generation-planning) |
| Correct, complete inputs; drift repeats twice | model-limitation | method change (re-cover, split, other operation) or escalate |
| Colour slightly off, within grade range | color | grade (fcc-color), not regeneration `[CK-36.D2]` |
Regenerating accepted shots for a late look note re-rolls everything else in them; list the affected locked shots and
cost, then the owner chooses now / in grade / from the next scene `[P1:EXP OS-11]`.

## 8 What stays T4
How many references a product accepts, which conditioning mechanism holds costume best, drift rates per model: dated
capability cards (fcc-model-qualification), never rules here `[fcc-production-records volatility]`.
