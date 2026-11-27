# Look development, shot matching and colour continuity

**Contents:** Who decides the look · From look intent to look spec · Order of work in the grade · Choosing the hero
shot · Matching shots inside a scene · Skin and wardrobe · Time of day and light continuity · Scene-to-scene colour
arc · Review in motion and in sequence · Sign-off

## Who decides the look
The look serves the story and is set with the cinematographer from prep; the colourist evaluates tests, carries looks
from set or prep into dailies, matches cameras and shots, grades every deliverable and does the final QC and sign-off
**with the DoP** `[VP; S-PR2-29]`. In FilmCrewCodex:
- **fcc-cinematography** owns look intent (look book, references, lighting plan, time of day, contrast and palette
  intent). That is the DoP role.
- **fcc-color** turns intent into a look spec, normalises and matches, applies the look, and prepares the DoP check.
- The **owner** gives final artistic acceptance; a change that would make the owner "recognise a different film"
  (look, tone) is reserved (fcc-authority). Within an approved look, matching and refinement are delegated.
- Palette and materials come from production design and character look; the grade does not redesign them
  (fcc-production-design, fcc-character-look).

## From look intent to look spec
Write `assets/templates/look-spec.md` per film and per look (a look usually spans scenes that share world, time and
story state). For each look state, in observable terms:
- reference frames (approved images, with hashes) and what to take from each (contrast, palette, not content);
- contrast and black level, highlight roll-off, saturation, overall temperature and tint intent relative to the
  motivated source (CK-34);
- skin target (hue and saturation range for each principal under this light), protected memory colours (wardrobe,
  story props, canon colours);
- grain/texture and sharpening intent; vignette or none;
- what must never happen (e.g. no teal shadows in this world; no night that reads as day);
- the arc: where the look changes and why (story turn, flashback, act), CK-35 — colour carries the film's own code,
  not a lookup table of emotions (CK-35; evidence for colour-emotion effects is weak, S-CK-20).
Adjectives ("moody", "cinematic") are not a spec; translate each into a measurable or comparable property and a
reference frame `[AR]`.

## Order of work in the grade
1. Technical normalisation per clip (`colour-management.md`).
2. **Primary balance**: luminance first (black, white, contrast), then chroma balance, then saturation — colourists here
   "are not so much making artistic decisions as … measuring and adjusting" `[VP; S-P3-color-04]`.
3. **Shot matching** to the scene's hero shot `[VP; S-P3-color-04]`.
4. Secondaries for problem shots (qualifier, shape) — only where project policy allows local corrections.
5. **Look** per scene or look state, on its own layer so matching stays intact `[VP-s; S-P3-color-05]`.
6. Output transforms and trims per deliverable.
Practice varies: some colourists mix steps 2–5 `[VP-s; S-P3-color-05]`; the separation is a default because it keeps
technical, continuity and creative decisions auditable and reversible `[AR]`.

## Choosing the hero shot
Per scene moment pick the shot that "best represents a scene's color and exposure" and is technically sound
`[VP; S-P3-color-04]` — usually a wide or medium wide with the principals' skin and the motivated source visible.
Grade it to the look spec first; everything else in the moment matches it.

## Matching shots inside a scene (CK-36)
- Match **within a scene moment** (continuous time, same light); between moments the lighting plan decides.
- Compare side by side with the hero, then **in sequence at speed**: the cut is the test (CK-36.E1).
- Order: exposure and contrast → balance (whites and neutrals, then skin) → saturation → specific colours.
- Measure what you can (CK-36.D1): per-shot mean and variance in a perceptual space; skin-patch colour difference
  between matched shots; wardrobe and canon colours against approved references. Thresholds are project calibrations
  set on approved matches — a measurement flags, a human accepts (fcc-findings M/D rules).
- Generated coverage drifts: skin and wardrobe hue between generations, white balance between shot and reverse, a
  different "house look" per generator (CK-36 [AI]). These are matching work, in grade range, not regeneration.

## Skin and wardrobe
Skin is the anchor most viewers judge; protect its hue under the look (a look may move skin, but deliberately and
consistently). Identity-relevant colour (skin, hair, eyes, a canon costume colour) wavering between shots reads as an
identity fault (CK-22) — match it, and report drift beyond grade range to fcc-consistency-references.

## Time of day and light continuity (CK-23)
- Shots of one scene carry the same time-of-day tag (CK-23.D1); the grade keeps the moment's temperature and level.
- The grade can move temperature, exposure and contrast; it cannot move the key to the other side, re-aim shadows,
  turn a practical on, or change the sky's time of day without local work. Those are lighting or generation defects
  (fcc-cinematography, fcc-generation-planning) — route them, do not hide them.
- When a set is lit or rendered per zone with different exposure and white balance (a corridor several stops darker
  and warmer than the kitchen it opens onto `[P1:EXP §3.3]`), the cut between zones carries that intent: match within
  each zone; keep the step between zones as the lighting plan states.
- Daylight progression across scenes follows the story timeline (continuity breakdown), not per-shot taste.

## Scene-to-scene colour arc
Plot palette and colour statistics per scene (descriptive only, CK-35.D1) and check contrast between adjacent scenes
(CK-35.E1). A uniform grade on every scene — "moody" everywhere — is a defect of the look spec, not of shots
(CK-35 [AI]).

## Review in motion and in sequence
Every post-processed clip is reviewed at full frame rate in motion, with a flicker measure (CK-36.M1). A per-frame
window recolour looked right on stills, then flickered, put a white patch on a face and made the window "float"
`[P1:EXP OS-14]`. Grade reviews use the cut (EDL version), not loose clips.

## Sign-off
Prepare a DoP check packet: look spec version, hero shots per scene, shot-match notes
(`assets/templates/shot-match-notes.md`), before/after frames, flicker/motion review result, open items. fcc-cinematography
confirms look conformance (professional verification, recorded as review, `[VP; S-PR2-29]` for the practice); the
owner's acceptance is a separate signed record. Neither a validator PASS nor the DoP check is final acceptance.
