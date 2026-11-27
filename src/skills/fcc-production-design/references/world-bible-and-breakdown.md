# World bible, design breakdown, dressing, props and graphics

**Contents:** 1 What the department decides · 2 Design breakdown · 3 World / look bible · 4 Set list and build
strategy · 5 Set dressing · 6 Props with states · 7 Graphics · 8 Visual-development briefs · 9 Hand-offs

## 1 What the department decides
The production designer creates "the way the film looks, the visual world in which the story is set", researching
with the director, DP and heads of department and coordinating every visual department `[VP; S-PR1-21:PD]`. The
shared art-department method is script → research → concept → director approval → technical drawings → costing →
build/hire/dress → director and DP check of the dressed set → shoot → strike `[VP; S-PR1-21:PD, S-PR1-21:SDEC]`.
In AI-native production the physical build disappears, but its decisions remain and become **data**: a world bible
and per-set asset bibles that every generated shot is checked against `[AI; 02A §6]`.

Delegated (decide, record in `decisions_applied`): dressing choices, wear placement, material values, prop variants,
background graphics, reference selection, which views to render. Reserved (change request): anything in canon (set
layout, fixture counts, period, palette rules), approved images, story-relevant objects the script names.

## 2 Design breakdown (do this before designing anything)
Split the script into sets → scenes per set → actions per scene (the decorator's method `[VP; S-P3-PD-04]`). For
each scene record: set, story time and day, time of day, what the space must do dramatically (directing brief), every
object the script names (priority — "scripts rarely go into detail", so a named object matters), objects handled by
actors (props), objects that change state (lit, open, broken, full, wet), practical light sources, text visible on
screen, views through openings, and anything that contradicts canon. Run the **script-to-canon diff** here: wall
finish, number of fixtures, forbidden effects, approval status of the script `[P1:15 RQ-31; P1:EXP OS-19]`.

## 3 World / look bible (`assets/templates/world-bible.md`)
- World rules: period, place, class, economy, technology level, climate — and what is *not* in this world.
- Palette (with fcc-character-look and fcc-color), materials vocabulary, texture density, how new or worn things are,
  and why (`wear logic`: who uses what, how long, how cleaned).
- Architecture and interiors vocabulary with references; signage and typography rules.
- Declared departures (deliberate anachronism, stylisation) with scope and decision id (CK-40 intentional departure).
- Per-set summaries pointing to `environment_spec` files. The bible is the single reference CK-08.D1/M1 run against.

## 4 Set list and build strategy
One row per set: id, scenes, story function, spec file, build method (3D build, captured location, plate, hybrid),
status, open questions. Choose the method by what the shots need: reverse angles and new angles of one space come
from geometry, not from text or a single image `[P1:EXP OS-12]`; a set seen once in a wide may be a plate. Take 2–3
shots of each new set to accepted quality before building the rest at volume `[P1:15 RQ-29]`.

## 5 Set dressing
- The decorator is "storyteller of the background": walls, floors, furniture, vehicles; the prop master handles what
  actors handle `[VP; S-PR1-21:SDEC]`. Every object is a choice the character would have made `[VP; S-P3-PD-04]`.
- Build in layers: base texture (wall finish, floor, paper, paint) → furniture → dressing `[VP; S-P3-PD-04]`.
- Dress where the camera looks; spend detail by salience (CK-01, CK-22 shared rule).
- Keep detailed or busy set pieces out of the paths of moving people when the instrument re-synthesises occluded
  background; record it as a provider limit, not a design rule `[P1:EXP OS-15]`.
- Dressing states are **derived from the script's ledger**, never configured separately `[P1:15 RM-CS4]`. "Before"
  and "after" dressings of one set are two named states, not two sets `[VP; S-P3-PD-04]`.

## 6 Props with states (`assets/templates/props-list.yaml`)
Per prop: id, name, hero / background / multiple-state variant, scenes, owner character, hand use, **scale anchor**
(dimensions in metres and relative to a hand, body or furniture — a reference shot alone on a plain background carries
no scale `[P1:15 RM-H4]`), approved reference (one per recurring prop `[P1:15 RM-CS3]`), allowed states (full/empty,
lit/unlit, open/closed, intact/broken) and where each state first occurs, hazard/attention flag (flame, blade, phone
screen) — those appear only where scripted `[P1:15 RM-O3]`, and a source for any prop that enters a shot (a prop with
no established source reads as a mistake `[P1:EXP EXP-03-05]`). Per-shot states live in the ledger
(fcc-script-supervision); this list defines which states exist.

## 7 Graphics
Signage, documents, labels, screens. Fields: exact text, language and script, typeface era, wear, legibility at the
planned shot size, clearance status (fictional names, numbers, brands) `[VP; S-PR1-21:PD; 02A C4.7]`. Generated text
garbles and changes between shots `[CK-22]`; hero text is designed and supplied as an asset, checked letter by letter.

## 8 Visual-development briefs (`assets/templates/visual-development-brief.md`)
Concept work answers a design question cheaply. Brief: question, set/prop, story function, references (with role),
constraints from the spec (dimensions, openings, period), what may vary, what may not, deliverable, how it will be
judged. Exploration images are not canon and never feed generation until approved and registered.

## 9 Hand-offs
- To fcc-previs-spatial: `environment_spec` version for collisions, door sweep with bodies, reach, sightlines.
- To fcc-cinematography: practicals, windows, orientation, time of day, reflective surfaces, ceiling height.
- To fcc-script-supervision: prop list and state vocabulary; dressing states per scene.
- To fcc-consistency-references: approved environment and prop references with roles and versions.
- To fcc-character-look and fcc-color: palette and materials vocabulary.
