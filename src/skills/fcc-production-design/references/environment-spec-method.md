# Environment spec method: spaces, dimensions, openings, sources

**Contents:** 1 Frame of reference · 2 Spaces and elevations · 3 Openings · 4 Furniture and working surfaces ·
5 Where numbers come from · 6 Authority between sources · 7 Versioning and invalidation · 8 Validation depth ·
9 Running the checker

## 1 Frame of reference
State `units` (m, deg) and `axes` (x, y, z directions, handedness, origin) in every spec. A coordinate word without a
declared convention has already caused a defect: "y = 2.55 south" was read with the opposite sign and put a door
across a toilet `[P1:15 RM-PR2]`. Note that x east, y south, z up is a **left-handed** frame; say so. Positions in a
spec are world coordinates or named features (wall, opening, furniture), never screen terms. When an instrument
exports with a different convention (a flipped axis), record the mapping in `notes` and check one known point.

## 2 Spaces and elevations
Each space is an axis-aligned box (split L-shaped rooms into boxes) with ceiling height. Give every elevation that
staging, reach or framing depends on: worktop, table and seat heights, sills, window heads, shelf heights, step
heights, radiator tops. A spec missing z values forces silent assumptions `[P1:15 RM-PD5; CK-08.D2]`.

## 3 Openings
- **Doors** in world terms: `hinge_point`, `latch_point` (leaf closed), `width_m` (= leaf length), `height_m`,
  `opens_into` (space the leaf swings into), `swing_range_deg` (closed → stop), `default_state`. Optional
  `hinge_side: {side, viewed_from}` is a human label and is checked against the coordinates.
- Why not "LH/RH": hardware practice hands a door from the secure side, swinging away = LH/RH, toward = LHR/RHR
  `[VP; S-P3-PD-03]`, another supplier hands it from the outside (paraphrase) `[VP-s; S-P3-PD-05]`, residential usage says
  in-swing/out-swing, and European (ISO) handing differs again `[VP; S-P3-PD-03 (commenter)]`. Labels are ambiguous;
  coordinates are not.
- **Windows**: centre on the wall line, width, sill and head height, glazing bars, what is outside (`view_through`).
- **Views through openings** are part of the design: a camera in the corridor sees the adjoining room's geometry,
  not a fresh invention `[P1:EXP OS-18; CK-10.D1]`.
- Count openings against canon. Extra windows and wrong-side features appeared when each angle was invented
  separately `[P1:EXP EXP-01-01]`; ES-04 catches duplicates *in the spec*, `scene.render_views` catches them in renders.

## 4 Furniture and working surfaces
Footprint (width × depth), height, yaw, base elevation, named working surfaces, `blocking_relevant`, materials,
references, `dimension_source`. Chairs under tables, rugs and stacked items declare `allow_overlap_with`. A door leaf
sweeping into a dresser is a spec defect (ES-07) before it is a blocking defect.

## 5 Where numbers come from (`dimension_source.kind`)
`measured` (survey of a real location or object) > `period-reference` (museum inventory, period plans, photographs
with a known dimension) > `catalogue` (period trade catalogues, manufacturer data) > `canon` (owner-stated) >
`approved-image` (measured from an approved picture) > `assumption` (listed in `assumptions` with who confirms it).
Furniture sized from intuition was rejected by the owner as unreal (a 0.50 m deep table) and the correction moved
marks and narrowed the aisle `[P1:15 RM-PD1]` — validate staging-relevant sizes before blocking depends on them
(CK-40.D2). Typical modern ergonomic ranges are `[PK]` starting points only; period furniture and child-scaled or
cramped spaces differ, and the project's canon supplies the final numbers.

## 6 Authority between sources
Write `authority_order` explicitly. One owner ruled that an approved picture outranks model numbers; the model was then
corrected by an overlay and the delta logged `[P1:15 RM-PD2; P1:EXP EXP-01-08, X-06]`. That ordering is a project
policy, not a library rule `[P1:15 §8]`; the library rule is *declare an order and log every delta* (RQ-17). Two
dated rules at the same level: the newest wins, the older is cut to history and you say which (R-A1). Example: a
window-frame colour went through four versions; only the latest stands `[P1:EXP X-07]`.

## 7 Versioning and invalidation
Every change increments `version`. A spec change invalidates: blocking validation, camera solves, approval renders,
start frames and anything derived from them → `needs-recheck` in production state. An approved spec changes only by
change request listing those dependents and their cost (fcc-authority; BM-28 change-impact).

## 8 Validation depth — scale it to risk
Define the depth once, up front, and batch all findings per round `[P1:15 RM-PR4]`. A static dialogue scene in a
simple room may need spec checks + previs collisions; a scene with door operation, children, reach to high shelves or
tight aisles needs mesh-level checks. Full physical simulation everywhere is not required `[P1:15 §8]`.

## 9 Running the checker
`python3 scripts/check_environment_spec.py spec.yaml [--min-views N] [--tol 0.15]`. F1 lines block; F4 lines are
advisories (open assumptions, missing references, albedo outside the guideline). Fix the spec, re-run, then hand to
previs. A pass proves internal consistency only (see the script's docstring for what it does not prove).
