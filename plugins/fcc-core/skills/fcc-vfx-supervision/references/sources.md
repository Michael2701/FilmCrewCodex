# Sources

**Contents:** Priority gap · New sources read this session · Research sources used · Production evidence · Labels and
remaining gaps

## Priority gap
The **VES Handbook of Visual Effects** (4th ed., S-PR2-36) is IDENTIFIED only: publisher and press pages seen, the book
not read (purchase required). Ron Brinkmann's *The Art and Science of Digital Compositing* (S-PR2-72) is also
IDENTIFIED only. No VFX-supervisor primary text was inspected in research (`research/04` coverage table). This skill's
method framework therefore rests on role entries `[PK]`, three accessible industry/educational sources read this
session (below), the AI-native translation in `research/06` `[AI]`, and ROOMS production evidence. Labels are kept at
those levels; nothing here claims handbook content.

## New sources read this session (Phase 3)
| Id | Source | URL | Accessed | Status | Used for |
|---|---|---|---|---|---|
| S-P3-vfx-01 | Foundry, Nuke User Guide: *Applying Grain* | https://learn.foundry.com/nuke/content/comp_environment/color_correction/applying_grain.html | 2026-11-25 | INSPECTED | grain matching makes generated elements look shot on the same stock; "often one of the final steps"; per-channel controls; presets; visual comparison |
| S-P3-vfx-02 | Foundry, Nuke Reference Guide: *Unpremult* (14.1) | https://learn.foundry.com/nuke/14.1/content/reference_guide/merge_nodes/unpremult.html | 2026-11-25 | INSPECTED | unpremultiply before colour correction; premultiply before merge; merges expect premultiplied input |
| S-P3-vfx-03 | Ian Failes, "Meeting the Challenge: How Would You Solve Three Big VFX Problems?", *VFX Voice* (VES magazine), Fall 2018, 2018-09-27 | https://vfxvoice.com/meeting-the-challenge-how-would-you-solve-three-big-vfx-problems/ | 2026-11-25 | INSPECTED | supervisors' method reasoning: practical where safe, element photography (locked-off, underexposed fire), heat haze in post, HDRIs whenever CG is possible, easy/medium/hard bidding, line items per shot, splitting a scene by method, ask the director what matters most |
Search-result snippets (Foundry grain/F_ReGrain pages, Foundry course pages) were used only to locate pages; no claim
rests on a snippet.

## Research sources used (ids resolve in `research/04_SOURCE_CATALOG.md`)
| Claim | Source | Label |
|---|---|---|
| VFX supervisor: method, simplest method that sells the shot, plan in-camera, errors | 02B R-C6-01; S-PR2-36 | PK |
| Compositor: match plate black levels, grain, defocus, motion blur; errors (blacks, grain, edge chatter, display-referred) | 02B R-C6-04; S-PR2-72 | AP / PK |
| Roto/paint QC: temporally stable mattes, no residue; chatter, boiling edges | 02B R-C6-06 | PK |
| Finishing: late fixes introduce new artefacts; AI artefact cleanup | 02B R-C5-06; S-PR2-57 | PK (snippet) |
| VFX deliverables: 16-bit EXR ACES or camera-linear, log EXR not accepted, finals ungraded, CDL sidecars; lens grids; VFX archive | S-GAP-11, S-GAP-13 | VP |
| Plate and version naming | S-GAP-12 | VP |
| ACES pipeline | S-PR2-43 | VP |
| Compositing of generated media; prefer elements for compositing | `research/06` §1.18 | AI / AP |
| Repair ladder; regeneration roulette; scope creep | `research/06` §1.20 | AI / HY |
| Operation vocabulary (`still.region`, `video.region`, `video.extend`, `video.enhance`) | `research/06` §7 | AR |
| Physics is weakly modelled; OOD failure | S-AN-19, S-AN-22 | VP |
| Temporal metrics: warping error must pair with a perceptual measure | S-AN-18 | VP |
| Provenance: composed vs derived assets; ingredients; digital source types | S-AN-43, S-AN-44, S-AN-46 | VP |

## Production evidence (ROOMS, single project)
Cases `[P1:15 RM-G1, RM-G2, RM-G3, RM-G5, RM-M3, RM-M4, RM-ED3, RM-ED4, RM-PR1]`; requirements `[P1:15 RQ-03, RQ-10,
RQ-11, RQ-13, RQ-14, RQ-15, RQ-18, RQ-21, RQ-22, RQ-24, RQ-26, RQ-28]`; experience matrix `[P1:EXP X-01, X-02, X-19,
EXP-07-03, EXP-11-08, EXP-13-06, OS-01, OS-06, OS-08, OS-09, OS-11, OS-12, OS-14, OS-15, OS-22]`; benchmarks BM-25,
BM-28. Overfitting guard: the composite/mask ban is that project's policy and is encoded here only as "a policy may
exist; read it" `[P1:15 §8]`.

## Labels and remaining gaps
- VES Handbook and Brinkmann not read (priority gap). Integration targets I1–I8 are professional synthesis `[PK]`
  anchored to role entries and the two Foundry pages.
- No capability exists yet for paint or compositing (`runtime/capabilities.json` v0.1.0); the skill reports `MISSING`.
- Calibrated flicker thresholds are project T3/T5 data, not set here.
