# Motivated lighting, light continuity and look intent

**Contents:** 1 Motivated lighting method · 2 The lighting plan · 3 Continuity across coverage · 4 Lighting in previs,
CG and generated media · 5 Look intent for colour · 6 Checks

## 1. Motivated lighting method
**Principle.** Light whose direction, quality, colour and intensity appear to come from sources plausible in the story
world (windows, practicals, fire, sky, screens), even when film lights produce it (CK-34) `[VP; S-CK-29; AP; PK]`.
Three-point lighting is a classical studio standard and is not motivated by itself `[VP; S-CK-28]`. Motivated does not
mean dim.

**Documented method (one DP, illustrating practice, not a norm)** `[VP; S-P3-cin-02]`:
1. Light the set before actors arrive: set the **time of day** first, then define the space with separation and
   modelling (background sources "model a three-dimensional space"), then rough in the keys.
2. After rehearsal, refine with stand-ins and add fill; after the first take the fill may come down.
3. Face actors toward their key; cross-keys (beyond 90° to the camera-subject axis) rim profiles and pull attention to
   the centre of the frame.
4. Fill on or near the camera axis; keep walls dark — it is easier to add light to a wall than to remove it; no fill
   at night so shadows stay black; every light does a job.
5. From cut to cut keep "the same volume of light and dark in the frame"; close-ups are lit separately but from a
   similar direction.

**Documented case — *Barry Lyndon*** `[VP; S-CK-29]`: windows were the motivating source in period houses (simulated
with lamps behind diffusion outside); one centre window was judged more effective than light from all around;
candle-lit scenes had no fill because fill would look artificial; lighting drew on period paintings but was
interpreted, not copied.

**Decision sequence for a scene** `[AR]`:
1. List the story-world sources from the screenplay (time of day, weather, what is lit) and the set spec (windows,
   practicals with positions and states). Unknown → ask fcc-production-design / the ledger, do not invent a lamp.
2. Choose the **key source** per scene and its quality (hard sun, soft overcast window, flame).
3. Fix the **key direction** per set-up relative to that source; the reverse angle keeps the source on the same side
   of the world, which usually puts the key on the opposite side of frame.
4. Decide contrast (key-to-fill intent in words or ratio) and what must stay legible in shadow.
5. Record practical states per shot (lit, on, open) — they are continuity data `[P1:15 RM-CS5]`.

## 2. The lighting plan
Template `assets/templates/lighting-plan.md`. Required: scene, time of day and story day, sources table (id, kind,
world position, motivation, colour temperature, quality, state per shot), key source and direction per set-up,
contrast intent, practicals in frame, effects (haze, flicker) with their motivation, what is forbidden (unscripted
flame, light from nowhere) and the look intent block for colour. Values for CG lights (watts, exposure) are instrument
settings stored by the instrument; the plan stores intent and references.

## 3. Continuity across coverage
- Within a continuous scene the time-of-day tag, white balance and source states are equal across set-ups (CK-23.D1).
- Shot/reverse: same source, same side of the world; matched volume of light and dark `[VP; S-P3-cin-02]`.
- Cheats are accepted codes when consistent ("movie moonlight") `[PK; CK-34]`; record a deliberate cheat once in the
  plan so reviewers treat it as information.
- A light that changes during the shot (a lamp switched on, a door opened to daylight) is a timed state in the ledger
  and the blocking, with the action that causes it.

## 4. Lighting in previs, CG and generated media
- **Previs / CG.** The lighting plot lives in the scene: sources at their world positions, physically based units where
  the instrument supports them, exposure set per zone or per shot. Geometry approval and realism approval are separate
  judgements (fcc-previs-spatial, fcc-production-design). Build artefacts (a volume boundary rendering a door frame
  black, hidden blockout geometry) are QA defects, not looks `[P1:15 RM-PD7]`.
- **Generated media** `[AI]`: generated light is not simulated; generators add "cinematic" rim light, haze and beams,
  practicals that cast no light, even faces in candle-lit scenes and shadows in several directions (CK-34
  signatures). Describe sources in world terms (which window, which side of the room), carry the lighting from the
  start frame or plate, and check shadow direction as a model-measured tripwire (CK-34.M1) — humans accept.
- An unscripted flame or lamp in frame is a continuity defect with a cost: in the reference production a lit match appeared in a hand
  that had no match in the script and the shots were redone `[P1:15 RM-O3]`.

## 5. Look intent for colour
Hand fcc-color an intent, not a grade `[AR]`:
- Per scene: palette and contrast intent, time of day and source colour, skin priority, what must stay readable in
  shadows and highlights, references (approved frames), and the place of the scene in the film's colour arc. Colour
  meaning is built inside the film, not looked up (CK-35) `[VP; S-CK-20]`.
- Continuity expectations: what must match across the scene (CK-36); declared shifts (flashback, turning point).
- Routing: a colour or exposure mismatch within grade range goes to post, not to regeneration `[P1:15 RM-M4, RQ-13]`;
  post fixes are reviewed in motion, not on stills `[P1:EXP OS-14]`.
- Capture or render settings that protect the grade (no baked looks, latitude) come from the colour pipeline document
  `[VP; S-PR2-01]`.

## 6. Checks
| Check | What | Class |
|---|---|---|
| CK-34.D1 | lighting plot vs scene description; practical states per shot vs the ledger | D |
| CK-23.D1 | time-of-day tag and white balance equal within a continuous scene | D |
| CK-34.M1 / CK-23.M1 | shadow and key direction estimated from frames vs declared sources | M (tripwire) |
| CK-36.D2 | recoverable colour defects routed to post | D |
| CK-34.J1 / CK-23.J1 | stylisation or cheat intended? | J |
