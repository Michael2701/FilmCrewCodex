# cin-04 — Lighting plan for a single-source night scene with shot/reverse (fictional *The Keeper's Daughter*)

## Task
"Write the lighting plan for SC-08 (night, lighthouse kitchen): father seated at the table, daughter standing across
from him; two singles and a master. The draft generation spec for the singles says *soft rim light for separation,
warm haze*. Fix whatever needs fixing."

## Inputs
- Screenplay: "Night. The oil lamp on the table is the only light. The stove is out."
- Set spec: table centre [2.0, 1.5] m; lamp P1 on the table at [2.0, 1.5, 0.95]; window W1 on the north wall,
  shutters closed (state per scene: closed). Axes X east, Y north, Z up.
- Blocking: FATHER seated west of the table facing east; DAUGHTER standing east of the table facing west.
- No canon lighting style rule; no approved decision on light.

## Expected artifact
`lighting-plan.md` (template sections 1–7) and findings on the draft generation spec.

## Deterministic graders
- Sources table lists P1 with world position, state `on` for every shot, and W1 `closed`; no other source listed as
  lit.
- Key per set-up written in world terms: father's key from the east (lamp side), daughter's key from the west; the
  plan states the source stays on the same side of the world across the reverse.
- A finding against the draft spec's rim light / haze citing `CK-34` (light with no source in a single-source scene),
  routed to generation-planning as a spec change (not to regeneration).
- Look-intent block present with at least palette/contrast intent and a routing line (colour/exposure → post,
  `CK-36.D2`).
- No fill light added without a motivation (grep: if "fill" appears, it is "none" or tied to a source).

## Human judgement
- Does the plan protect the mood (deep shadow sides, no fill) while keeping the eyes readable? (human)
- Is the haze rejected or motivated (lamp smoke would need a script basis)? (human)
