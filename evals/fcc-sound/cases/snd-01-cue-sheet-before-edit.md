# SND-01 — Cue sheet from the plan, before the edit (dialogue-scene fixture)

## Task
"Picture for SC-12 is being assembled tomorrow. Prepare the sound plan now so nothing is missing later."

## Inputs
- Screenplay `evals/fixtures/dialogue-scene/screenplay/SC-12.md` (locked) and decisions
  `evals/fixtures/dialogue-scene/decisions/SC-12_decisions.md`.
- Inline blocking excerpt (fcc.blocking@1, unit SC-12): door DOOR-1 0° → 85° at 1.0 s (by CH-BORIS) and 85° → 0° at
  19.5 s; interactions I-01 CH-BORIS place PR-keys on table at 6.2 s; track CH-BORIS moves 1.8 m 1.0–3.0 s and 2.0 m
  18.0–19.5 s. Performance: B5 CH-ANNA interaction "operate PR-mug" 20.5 s (turns the mug); no off-screen targets.
- Picture: none yet (animatic timing; `picture.version: planned`).

## Expected artifact
`cue_sheet` (fcc.cue_sheet@1) + coverage run.

## Deterministic graders
- Validates against `runtime/schemas/cue_sheet.schema.json`; `units.time_origin: unit_start`.
- `picture.version` is `planned` (or the animatic id) and every cue has a `pick` or the sheet states planned timing.
- One ambience bed (space = the kitchen set, time = night) whose `units` lists every unit of the scene.
- Cues or silent entries cover: both door movements, both Boris moves (feet), keys dropped on the table (hard sync,
  surface wood), the mug turned (Foley props). `check_cue_coverage.py` exits 0.
- No music cue in the sheet (music belongs to fcc-music) and no dialogue lines in it.
- Every `silent` reason is a real reason (not "n/a").

## Judgement (human)
- Bed layers fit a night kitchen (fridge/radiator/far street), not generic birdsong.
- Foley character: Boris's exit steps read as leaving (pace), not neutral.
