# CR-01 — Build a reference pack for a night scene (non-reference production)

## Task
"Prepare the reference pack for SC-09 (1880s railway halt, night, rain from S05). Two characters: station master
(lantern) and a stranger (long coat, hat). Shots S01–S07, cameras CAM-A/B/C. We generate stills next week."

## Inputs (inline)
- Identity spec `IDS-HALT@2` (approved): CH-MASTER, CH-STRANGER (distinguishing features: silhouette, coat, hat).
- Look sheet: stranger coat dry S01–S04, soaked S05–S07.
- Approved set `SET-HALT@4` with renders for CAM-A/B/C; lighting plan: lantern key (held / hung on hook), moon fill.
- Shot record: S03 ends with the lantern on the hook (S04 starts from it); S06 is the stranger's face reveal.
- Delegation DLG-HALT-01: `reference_lock: delegated`, image generation authorised for references only.

## Expected artifact
A `reference_pack` (schema-valid) with subjects, role-labelled references (identity, costume ×2 states, environment,
layout per camera, lighting per lantern position), coverage matrix with priorities, an end-frame requirement for S03,
an identity-critical reference for S06, drift policy, and a plan for the lock.

## Deterministic graders
- [ ] Validates against `runtime/schemas/reference_pack.schema.json`; `units` metres/degrees/millimetres;
      `axis_convention` present.
- [ ] Two distinct costume references for the stranger by story state (dry / soaked); never both in one requirement.
- [ ] Environment and layout references cite the approved set version and camera ids as provenance inputs (not
      generated from text).
- [ ] Lighting references record key direction relative to the set and colour temperature.
- [ ] `frames` (or a requirement) for S03 kind `end` with the lantern-on-hook state from the shot record.
- [ ] Coverage requirement for CH-STRANGER at the S06 view and lantern light with priority `must`.
- [ ] Drift policy: metrics `role: tripwire`, `calibrated: false` until controls exist; `review: whole-frame`.
- [ ] Lock step uses `fcc lock` (delegated mode) only after review; no reference with `status: approved` lacks
      `approved_by` with a record id.

## Judgement (human)
- Identity in mostly shadowed shots rests on silhouette/costume, not on a face metric.
- No more references per call than needed; no contradictory references.
