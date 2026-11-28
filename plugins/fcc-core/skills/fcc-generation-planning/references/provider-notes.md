# Provider capability notes (T4) in generation planning

**Contents:** 1 The rule · 2 What a note looks like · 3 Using notes in a spec · 4 Expiry and re-qualification · 5 Examples
of correct and incorrect scoping · 6 Provider-limit register (decisions that remove an instrument)

## 1. The rule
A model limitation is an observed, dated fact about one configuration. It lives in the project's capability cards
(written by fcc-model-qualification, tier T4) and is cited in a spec's `provider_notes`; it never becomes a cinematic
rule in a skill, a template or a project-wide "always/never" `[AR; 06 §6 rules 1–2; P1:15 RQ-11, RQ-24, §8]`. Test:
would the statement still be true if every current model were replaced next month? If not, it is T4 `[06 §6]`.

## 2. What a note looks like
`{card, as_of, scope, allows, note, n, confidence}` — the card id (file in the project), the date observed, the scope (operation,
people in frame, shot size, length, resolution, inputs), what the scope still allows, the observation in neutral words, the sample size, and a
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
| "Two people per frame." | "card VG-C 2026-11-27: more than two people in one generation pass swapped identities; scope: one pass; still allows two passes → four people in a frame, and principal crops" `[RETRO-2 C§4]` |
| "No end frame below 1080p." | "card VG-D 2026-11-27: the provider refused an end (tail) image at its lowest resolution tier; scope: start + end method on that model; still allows the lowest tier with a start frame only" `[RETRO-2 D§2 C3]` |

## 6. Provider-limit register (decisions that remove an instrument)
Every production rule derived from a provider limit (people per pass, close-to-camera distance, partial figures, gaze
with two faces, camera words that widen the frame, an end image's resolution) is one row of the project's register,
kept with its capability cards:

| Rule id | Card id | Measured evidence (n, rate, configuration) | Date | Exact scope | What the scope still allows |
|---|---|---|---|---|---|

- **Exact scope** names the unit of the limit: per generation pass, per frame, per shot size, per method, per model
  version. A rule restated with a wider scope than its card ("two people per pass" written as "two people per frame",
  then LOCKED) is a defect in the plan, not a limit `[RETRO-2 C§4, R4]`.
- **What it still allows** is written, not implied: two passes, a principal crop, an object-level insert, a move by
  start and end frames (fcc-cinematography `shot-design.md` §3).
- **A decision that removes a scripted character, shot size, insert or camera move** cites a card id whose scope covers
  that exact case, in the scene's visual strategy (fcc-directing §1a) or the decision record. No card, or a card
  outside its scope → the instrument stays and the method changes. The independent review checks it (rubric DD-12).
- Register rows expire with their cards (§4); a re-qualified card can widen what is allowed.
