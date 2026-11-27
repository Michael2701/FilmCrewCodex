# Photorealistic 3D environments

**Contents:** 1 Principle · 2 Reference packs · 3 Geometry and scale · 4 Materials and textures · 5 Wear and
imperfection · 6 Environmental detail · 7 Lighting motivation (hand-off) · 8 Rendering · 9 Multi-angle approval ·
10 Realism vs geometry: the diagnostic · 11 Render-level QA · 12 What stays project data

Tool-neutral: "3D environment" means any measured scene an instrument can inspect and render (`scene.inspect`,
`scene.render_views`, `render.reference`). Labels: methods proposed and largely implemented in one production
`[P1:EXP EXP-01-09]`; craft values `[VP]` where sourced; the rest `[PK]`/`[AI]`.

## 1 Principle
Geometry carries the truth about space, scale and occlusion; surface, light and detail carry belief `[AI; 06 §1.9]`.
Build in that order — measured plan and openings → meshes at real scale → materials → wear → light → render — and
judge the two halves separately. The set is built and approved before anything is derived from it (plates, start
frames, guide renders) `[P1:EXP EXP-01-05, OS-03]`.

## 2 Reference packs (by surface and object)
One pack per set: per major object and surface, at least one **geometry** reference with a known dimension and one
**material/wear** reference in similar light; plus **period** and **mood** references kept apart by role. Photograph
or select texture sources under diffuse light (overcast, open shade) and anchor colour with a grey card or colour
chart (18 % grey ≈ sRGB 124) `[VP; S-P3-PD-02]`. Record provenance and rights for each image (fcc-provenance-consent).
A production compared renders against per-object photo references for wear, reflections, contact shadows, exposure
and scale `[P1:EXP EXP-01-09]`.

## 3 Geometry and scale
- Real-world units in the scene; the spec's dimensions are the source; elevations included (§2 of the spec method).
- Openings with real reveals and frame depth; door leaves hinged where the spec says.
- One scene version feeds every view: derive all angles from it, never re-infer the room per image `[P1:EXP
  EXP-01-08, EXP-06-07]`.
- Wide-angle renders: perspective is set by camera distance, not focal length; extreme wide lenses in a small set
  exaggerate depth (CK-14). Avoid them in approval views unless the film uses them. (The claim that wide stills
  "looked illustrated" is unverified `[P1:EXP EXP-01-03]`.)

## 4 Materials and textures (physically plausible values)
- Base colour free of baked lighting/occlusion (micro-occlusion excepted) `[VP; S-P3-PD-01]`.
- Non-metal base colour roughly 30–50 sRGB at the dark end and ≤ 240 sRGB at the bright end; raw metal reflectance
  70–100 % (≈ 180–255 sRGB); common dielectric F0 0.02–0.05 linear, 4 % when unknown `[VP; S-P3-PD-01]`; a painted
  non-metal below 0.2 or above 0.8 linear albedo is suspect `[VP; S-P3-PD-02]`. These are guidelines for checking,
  not laws (coal and fresh snow bound real materials).
- Roughness tells the story of the surface (polished by hands, matte where dust settles) `[VP; S-P3-PD-01]`; vary it
  within a range per material, never one global value `[PK]`.
- Texture scale in metres per repeat (`texture_scale_m`); a visible repeat or a wrong tile size reads as CG `[PK]`.
  One production stored roughness ranges and metres-per-tile per material `[P1:EXP EXP-01-09]`.

## 5 Wear and imperfection
Wear is a design parameter tied to period, use and cleaning habits `[P1:15 RM-PD6]`: floor worn in front of the
cooker and along the door path, polish on handles and rails, soot above heat, chipped paint at knee and trolley
height, layered repainting on old joinery. Place it where use happens; uniform grime is as false as no grime. "Anything
too new can look too zingy, anything too old can look too worn" on high-resolution screens `[VP; S-P3-PD-04]`.
Record level, pattern and cause per material.

## 6 Environmental detail
Contact shadows and small gaps where objects meet; slight misalignments (a chair not square, a rug edge lifted);
dust in light shafts if the space has it; cables and fixings that a real building has; nothing that is unmotivated by
the world bible `[PK]`. Detail density follows salience, not uniformity.

## 7 Lighting motivation (hand-off to fcc-cinematography)
Design declares orientation (where north is), windows and what is outside them, practicals with allowed states, and
time-of-day variants the script needs. The DP designs the lighting from these sources (CK-34). Day and evening
variants are separate approvals; a production that planned both had only daylight built `[P1:EXP EXP-01-07]` — list
missing variants as open items, not as done.

## 8 Rendering
Store per render: scene version, camera id and spec, render settings, exposure/view transform, resolution — so any
view can be reproduced `[P1:EXP EXP-01-09]`. Preserve approved material and light configurations across shots. Judge
at native resolution; close range reveals CG first `[P1:EXP EXP-01-03 (related evidence)]`.

## 9 Multi-angle approval (`assets/templates/environment-approval.md`)
Render every planned camera site, at least one reverse, a high overview, and each through-opening view
(`scene.render_views`). One production tested eight cameras before approval `[P1:EXP EXP-01-06]`; an earlier one
approved locations in bulk from single images and a defect in the approved master reached four shots `[P1:EXP
OS-03]`. Present the board to the owner as pictures with short questions `[P1:15 RM-PR6]`; the owner approves, you
record verdicts per view and aspect.

## 10 Realism vs geometry: the diagnostic
| Symptom | Geometry | Realism | Origin → fix |
|---|---|---|---|
| Looks real, but an extra window / missing table / feature on the wrong side / wrong view through a door | FAIL | PASS | environment-geometry: spec or model. Fix the spec first, rebuild, re-render all views |
| Looks real, table too shallow or worktop too low for the action | FAIL | PASS | spec dimensions from no source → reference them; dependents `needs-recheck` |
| Layout drifts between angles | FAIL | — | views not derived from one scene version, or generated from text → derive from geometry (OS-12) |
| Correct layout, reads as CG: uniform roughness, no contact shadows, pristine edges, visible tiling | PASS | FAIL | materials/wear/detail → realism pass; do not touch geometry |
| Correct layout, "too new" for its history | PASS | FAIL | wear parameter → wear pass |
| Correct layout, light flat or sourceless | PASS | FAIL | lighting → fcc-cinematography |
| Grey boxes visible, black band at a door frame | — | FAIL | build/render QA (§11) |
A realism verdict never substitutes for geometry; a geometry PASS never makes a render acceptable. Changing geometry to
fix a realism complaint (or the reverse) is the classic wrong-axis correction (fcc-correction-loop).

## 11 Render-level QA before anything is shown
Hidden blockout or proxy geometry, volume boundaries rendering black, light leaks at wall joints, missing textures,
z-fighting, floating objects. One owner rejection was largely explained by blockout boxes left in the detailed scene
and a black door frame from a haze-volume edge `[P1:15 RM-PD7]`.

## 12 What stays project data
Approved colours, period, room sizes, light directions, render settings, exposure values and asset choices are
project values recorded in canon or bindings (T5), never library defaults `[P1:15 §8; P1:EXP §6]`.
