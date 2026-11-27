# Lighting plan — <scene id> (<version>, <date>)

<!-- Owner: fcc-cinematography. FIXED = section structure and field names; VARIABLE = values.
     Consumers: fcc-previs-spatial (scene lights), fcc-generation-planning (light description in world terms),
     fcc-script-supervision (practical states), fcc-color (look intent), reviewers (CK-34, CK-23, CK-36). -->

## 1. Scene facts (FIXED fields)
| Field | Value |
|---|---|
| Scene / units | SC-__ / S__–S__ |
| Story day, time of day | D_, e.g. late afternoon (from the locked screenplay) |
| Weather / exterior state | |
| Set spec and version | SET-___ v_ (axes: same block as blocking and camera specs) |
| Canon lighting style rule | id + date, or "none" |
| Declared cheats | e.g. "movie moonlight through W1" — decision id + date |

## 2. Sources (story world)
| Id | Kind (window, practical, fire, sky, screen) | World position (m) | Motivation (script line / design) | Quality (hard/soft, size) | Colour (K or description) | State per shot (S01, S02, …) |
|---|---|---|---|---|---|---|
| W1 | window | [x, y, z] | | | | open/closed, curtains |
| P1 | practical lamp | [x, y, z] | | | | on/off per shot |

Forbidden in this scene: <e.g. unscripted flame, rim light without a source, light from the corridor while the door
is closed>.

## 3. Key per set-up
| Set-up (camera_spec id) | Key source | Key direction relative to subject (world terms) | Fill intent | Contrast intent | Practicals in frame | Notes |
|---|---|---|---|---|---|---|
| SC-__/S02/A | W1 | from the window side, behind-left of CHAR-B (world: west) | low, on camera axis | high, shadow side readable | P1 off | |

Rule: shot and reverse keep the source on the same side of the *world*; record it in world terms, never "frame left".

## 4. Continuity
- Time-of-day tag and white balance equal across the scene unless a change is scripted (CK-23.D1).
- Timed changes (lamp switched on at t = __ s by CHAR-__): ledger entry ___, blocking key ___.
- Volume of light and dark matched cut to cut; close-ups from a similar direction to their master.

## 5. Previs / CG / generation notes
- Scene lights to build (instrument settings live in the instrument; reference them here): ___
- Words for the generation spec (world terms, sources, what must not appear): ___
- Measured tripwires to run on frames: shadow direction (CK-34.M1), colour temperature (CK-23.M2).

## 6. Look intent for colour (to fcc-color)
| Field | Value |
|---|---|
| Palette and contrast intent | |
| Place in the film's colour arc | |
| Skin priority / what must stay legible | |
| Approved reference frames | paths + approval ids |
| Must match across the scene | |
| Declared shifts | |
| Route | colour/exposure mismatches within grade range → post, not regeneration (CK-36.D2) |

## 7. Open items
| Id | Question | Needs | Blocking units |
|---|---|---|---|
