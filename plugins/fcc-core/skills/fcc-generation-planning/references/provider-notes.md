# Provider capability notes (T4) in generation planning

**Contents:** 1 The rule · 2 What a note looks like · 3 Using notes in a spec · 4 Expiry and re-qualification · 5 Examples
of correct and incorrect scoping

## 1. The rule
A model limitation is an observed, dated fact about one configuration. It lives in the project's capability cards
(written by fcc-model-qualification, tier T4) and is cited in a spec's `provider_notes`; it never becomes a cinematic
rule in a skill, a template or a project-wide "always/never" `[AR; 06 §6 rules 1–2; P1:15 RQ-11, RQ-24, §8]`. Test:
would the statement still be true if every current model were replaced next month? If not, it is T4 `[06 §6]`.

## 2. What a note looks like
`{card, as_of, scope, note, n, confidence}` — the card id (file in the project), the date observed, the scope (operation,
people in frame, shot size, length, resolution, inputs), the observation in neutral words, the sample size, and a
confidence state (observed_once, repeated, measured) that can be retracted `[P1:EXP OS-21, EXP-15-05]`. "8 of 8" from one
configuration of still images is evidence for a hypothesis, not a statistic `[P1:EXP §6]`.

## 3. Using notes in a spec
- Read the cards for the bound capability before choosing operation and method; a card marked UNKNOWN for the case means
  capability and price are unverified — check before spending `[P1:EXP EXP-08-06]`.
- Cite only notes whose scope matches the unit; a note about two faces in frame says nothing about a single.
- Let a note change the *plan* (risk class, split, re-cover, end key), not the cinematic intent; if a note would force a
  lower creative bar, that is a compromise the owner approves `[06 §6 rule 3]`.
- After attempts, propose updates to the card as lesson candidates with configuration, n and outcome; negative results
  are kept (fcc-production-records lesson record).

## 4. Expiry and re-qualification
Cards carry `as_of` and an expiry (default ≤ 90 days `[HY]`); the checker flags notes older than 90 days. On a model or
version change, re-qualify identity references and look before resuming, as on a camera-body change `[AI; 06 §1.22]`.

## 5. Examples of correct and incorrect scoping
| Incorrect (over-generalised) | Correct (scoped, dated) |
|---|---|
| "Never put more than two people in a generated frame." | "card VG-A 2026-11-19: 3–4 people in a still → doubled/swapped people in most attempts (n small); scope: reference-conditioned stills" `[P1:15 RM-G1]` |
| "An end frame always needs high resolution." | "card VG-B: end-frame input required the higher tier on that model only" `[P1:EXP X-20]` |
| "Characters cannot look off screen." | "card VG-A 2026-11-19: off-screen gaze with two faces in frame failed 8/8 stills; re-cover as singles worked once" `[P1:EXP EXP-06-04, EXP-06-08]` |
| "No partial figures." | "unintended partial *secondary* figures were drawn whole on that model; craft allows partial figures" `[P1:15 RM-PR5]` |
| "Keep shots static." | "as of 2026-11, model X tends to stall motion in keyframe-to-video" `[06 §6 rule 2]` |
