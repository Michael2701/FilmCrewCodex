# Sources and evidence for fcc-previs-spatial

**Contents:** Labels · New sources consulted in Phase 3 · Catalogued sources used · Production evidence · Gaps

## Labels
`[VP]` verified practice · `[VP-s]` snippet only · `[AP]` artistic principle · `[PK]` pretrained knowledge, not
verified · `[AI]` proposed AI adaptation · `[AR]` architectural · `[HY]` hypothesis · `[OQ]` open question.

## New sources consulted in Phase 3 (accessed 2026-11-25)
| Id | Source | URL | Status | Used for |
|---|---|---|---|---|
| S-P3-pvs-01 | The Ergonomics Center (NC State), "Anthropometric Data for U.S. Adults (all dimensions in inches)", ©11/2024; data from Gordon et al. (2014), *2012 Anthropometric Survey of U.S. Army Personnel* (ANSUR II) | https://ergocenter.ncsu.edu/wp-content/uploads/sites/358/2026/02/01-Anthropometry-Summary-Tables.pdf | INSPECTED (PDF text extracted) | Adult ratios: eye height, shoulder height, sitting eye/shoulder height above seat, popliteal height, bideltoid breadth, chest depth, forward grip reach, buttock–knee length (mannequins.md §4) |
| S-P3-cin-01 | Jay Holben, "Shot Craft: Where Do You Put the Camera?", ASC, 2020-01-26 | https://theasc.com/?p=21271 | INSPECTED (summary) — paraphrase only | Default camera at the character's eye level (shared with fcc-cinematography) |

## Catalogued sources used (research/04_SOURCE_CATALOG.md)
| Id | Claim | Label |
|---|---|---|
| S-PR1-21:PV (ScreenSkills previs profile) | Previs plans shots, scale, timing, movement; techvis carries camera, lens and rig data | VP |
| S-PR1-41 (Previs taxonomy) | pitchvis / techvis / stuntvis / postvis | VP-s |
| S-AN-39 (Previsualization overview) | Previs plans camera, staging, lighting, editing, feasibility | VP (summary) |
| S-AN-34 (Blender camera manual) | Sensor size and fit exposed separately from resolution; lens shift | VP (summary) |
| S-AN-35, S-AN-36 (OpenUSD; UsdGeomCamera) | Scene and camera interchange; filmback/focal units in tenths of a scene unit; defaults | VP (summary) |
| S-GAP-27, S-GAP-28 (ASC Shot Craft) | Perspective by distance; distortion separate | VP |
| S-GAP-29 (DGA interview) | Blocking rehearsal with DP, 1st AD, script supervisor before lighting | VP |
| S-CK-37 (DGA DDI) | Blocking plans and shot lists together | VP-s |
| S-CK-01, S-CK-32 (Smith; Frame.io on the 180° rule) | Clear screen locations; line-crossing techniques | VP |
| S-AN-51 (ETC "The Bends") | Previs-guided generation in a real short | HY (snippet) |

## Production evidence (single production)
`[P1:15 RM-D1, RM-D4, RM-D5]` blocking rounds, role boundary, stop conditions; `[P1:15 RM-B1…B5]` clearance,
collisions, doors, separation, prop placement; `[P1:15 RM-C1…C7]` cameras; `[P1:15 RM-E1, RM-E2, RM-E5]` cuts,
world-named objects; `[P1:15 RM-H1…H5]` scale and pose heights; `[P1:15 RM-PD1…PD7]` set geometry, assumptions,
plates, wear, build QA; `[P1:15 RM-CS1, RM-CS4, RM-CS6]` presence, set dressing vs script, state hand-off;
`[P1:15 RM-O1, RM-O2, RM-O4]` contacts, hand-overs, target surfaces; `[P1:15 RM-PR1…PR4]` self-certification,
conventions, file access, depth; `[P1:15 RM-G4]`; `[P1:15 RQ-01, RQ-02, RQ-04…08, RQ-10, RQ-14, RQ-17, RQ-23, RQ-25,
RQ-33, RQ-34]`; `[P1:15 §4.2, §4.3, §7, §8]`; `[P1:EXP EXP-01-01, -01-06, -01-08, -01-09, EXP-02-03…08, EXP-03-01…05,
EXP-04-04…09, EXP-05-03, EXP-06-07, OS-01, OS-03, OS-05, OS-12, OS-18, OS-22, §3.5, §3.6]`. Owner files used:
01_BLENDER_ENVIRONMENTS, 02_CHARACTER_MANNEQUINS, 03_BLOCKING_AND_STAGING, 04_CAMERA_PLACEMENT,
06_SPATIAL_CONTINUITY, 16_REPOSITORY_VERIFICATION (corrected copies). All are one production's observations; counts
and thresholds are not general statistics.

## Gaps
- No inspected previs or techvis manual (VES Handbook not accessed); method is professional synthesis `[AR]` over
  ScreenSkills, the previs taxonomy snippet and the reference production practice.
- Anthropometry covers US Army adults only; no kneeling, child, elderly or other-population values were inspected.
  Canon must supply heights for any character whose scale matters.
- Door force, rig and walking-speed limits have no inspected source here; they are project values.
- The validators are D-arith mocks; mesh-level ray casting and posed proxies depend on the bound instrument.
