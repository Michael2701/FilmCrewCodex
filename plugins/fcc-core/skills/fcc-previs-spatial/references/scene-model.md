# The authoritative scene model

**Contents:** 1 What the model must contain · 2 Conventions · 3 Inspecting, not reading · 4 Geometry approval vs
realism approval · 5 Convincing but wrong, correct but unconvincing · 6 Authority between model, image and text ·
7 Versioning and invalidation

The build methodology for photoreal environments (references, materials, wear, render) belongs to
fcc-production-design. This file covers what previs needs from the model and how geometric correctness is verified.

## 1. What the model must contain
`[AR]`, from the reference production requirements RQ-01, RQ-04 and the environment_spec contract:
- Spaces with floor, wall and ceiling bounds; **elevations** of every surface staging depends on (table, counter,
  seat, sill, shelf). An elevation nobody stated is an assumption, listed for confirmation, never silent
  `[P1:15 RM-PD5]`.
- Openings: doors with hinge point, latch point, swing side and range, handle position and height; windows with
  sill and head height and **what is seen through them** `[P1:EXP OS-18]`.
- Furniture and fixed fixtures with world bounds (or position, footprint, yaw), validated against real or period
  references before blocking depends on them: a 0.50 m-deep table "that does not exist" was deepened to 0.65 m and
  moved every mark around it `[P1:15 RM-PD1]`.
- Clearances that matter: aisles, chair pull-out space (chairs with 0.18–0.23 m behind them were unreachable)
  `[P1:15 RM-B1]`.
- Practicals with positions and states (for lighting and continuity).
- A version id and content hash; scene.inspect reports it.

## 2. Conventions
State units (metres), up axis, handedness, origin, and the yaw convention (zero axis, positive direction) in one
block reused verbatim by environment_spec, blocking and every camera_spec (schemas `$defs/axes`). Name directions by
world (north, stage-left) and objects by stable ids, never "left of frame" `[P1:15 RM-E5]`. The reference production used X east, Y
south, Z up — a left-handed frame — and a reviewer's "south" mistake put a door across a toilet `[P1:15 RM-PR2;
P1:EXP EXP-04-09]`. When two specs use different conventions the finding is F1 (fcc-capabilities); convert once,
explicitly, and test the conversion with a known point (a door hinge) in both systems.

## 3. Inspecting, not reading
- Use `scene.inspect` for bounds, openings, units and axes; `character.inspect_geometry` for proxies;
  `scene.render_views` for pictures. A prose description, a quoted excerpt or a remembered coordinate is not
  evidence; the director who worked from quotations of the model instead of the files needed ten documents in about
  36 hours `[P1:15 RM-PR3]`.
- Cite the model version (and hash) in every finding and every spec (`scene_model`).
- If a capability is missing, report `MISSING scene.inspect` and fall back to a declared weaker substitute (a
  measured plan exported by a human, labelled as such) — never fake a measurement (fcc-capabilities).

## 4. Geometry approval vs realism approval
Two verdicts, two reviewers' questions, recorded separately (environment_spec `approvals.geometry` /
`approvals.realism`):

| Geometry (previs owns verification) | Realism (production design owns) |
|---|---|
| Dimensions and elevations match the spec and references | Materials, wear, ageing, contact shadows, exposure read as photographed |
| Openings: count, position, hinge side, swing, views through them | Lived-in history motivated by use and period `[P1:15 RM-PD6]` |
| Furniture placement and clearances; blocking-relevant surfaces | Light motivation and quality |
| The same layout from 5–8 named views, including reverses `[P1:EXP EXP-01-06]` | No render artefacts (blockout leaking, black volume boundaries) `[P1:15 RM-PD7]` |
| Overlay of renders on the model (edges and region classes), checked per frame `[P1:15 RM-PD3]` | Comparison with photographic references |

An approval of one is never read as approval of the other. Bulk approval of a location from single images let
defects propagate into four shots `[P1:EXP OS-03]`; approve across angles and, where motion matters, with a short
motion test `[P1:15 RQ-23]`.

## 5. Convincing but wrong, correct but unconvincing
**Aesthetically convincing, spatially incorrect** — the dangerous case, because the eye approves it:
- Generated or edited views of "the same room" with furniture on the other wall, a stove on the wrong side in reverse
  angles (4 of 4 attempts), duplicated windows `[P1:EXP EXP-01-01, OS-12]`.
- A plate where a stove stands free in a corner that the model fills; the edge-line check passed it because few lines
  matched `[P1:15 RM-PD3]`.
- The view through a door shows the wrong adjoining room `[P1:EXP OS-18]`.
Diagnosis: overlay against the model; region-class comparison (floor, wall, furniture) per frame; count openings;
check every fixed feature projects where the model puts it (CK-10.D1). Correction: regenerate or re-render from
geometry (plate, control render), never re-describe the room in text.

**Spatially correct, aesthetically unconvincing**:
- Clean, new-looking surfaces in a lived-in story world; uniform texture scale; missing contact shadows; grey
  blockout visible inside the detailed scene `[P1:15 RM-PD6, RM-PD7]`.
Diagnosis: realism review against photographic references. Correction: production design's material/wear/light
pass — **without moving geometry**. Re-run the geometry overlay afterwards to prove nothing moved.

## 6. Authority between model, image and text
Declare the project's authority order (approved image vs model numbers vs script) and log every delta
`[P1:15 RM-PD2, RQ-17]`. In the reference production the owner's approved image outranked the model; that is project data, not a rule.
When the screenplay, set dressing and model disagree (a kettle on one stove in the set, on the other in the script),
the ledger derived from the script wins for state, and the disagreement goes to its owner `[P1:15 RM-CS4]`; between
two dated binding rules the newest wins `[P1:15 RQ-34]`.

## 7. Versioning and invalidation
A geometry change after blocking or cameras were verified sets every dependent unit to `needs-recheck`
(fcc-production-records): the table-depth change above re-solved marks and four cameras `[P1:15 RM-PD1, RM-H2]`. Store
scene version, camera id and render settings with every reference render `[P1:EXP EXP-01-09]`; derive all views from
one scene version `[P1:EXP EXP-06-07]`.
