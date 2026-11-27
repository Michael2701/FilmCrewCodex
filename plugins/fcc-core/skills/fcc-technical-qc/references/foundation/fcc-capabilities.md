---
id: fcc-capabilities
title: Capabilities and production instruments
version: 0.1.0
units: [capability-principle, vocabulary, binding, missing-capability, specs]
---
# Capabilities and production instruments

**Contents:** Principle · Vocabulary · How a binding works · When a capability is missing · Spec contracts

## Principle
FilmCrewCodex decides *what* must be true and *why*; an instrument (OpenMontage, a project CLI, Blender scripts, an
MCP server) does the work. Skills and workflows name **capabilities**, never commands or providers. The project file
`.fcc/bindings.json` maps each capability to a concrete command or MCP tool and declares cost class, unit template,
cost estimate and the guards the tool itself provides. `fcc capabilities` reports what is bound, weak or missing.

## Vocabulary (contracts in `runtime/capabilities.json`)
| Capability | Use it to | Cost |
|---|---|---|
| `scene.inspect` | read environment geometry (bounds, openings, units, axes) — never trust a text description of a set over this | free |
| `scene.render_views` | render the environment from several viewpoints for approval | free |
| `character.inspect_geometry` | read proxy heights, eye heights (standing/seated), reach | free |
| `character.place` | place proxies at marks with pose and facing | free |
| `blocking.validate` | collisions, door sweep, reach, path clearance over time | free |
| `camera.place` / `camera.solve` / `camera.verify` | create a camera from a spec / search for one / measure what it frames | free |
| `continuity.check_cuts` | axis, screen direction, eyelines, size/angle change per cut | free |
| `render.reference` / `render.animatic` | previs frames, start-frame candidates, timed animatic | free |
| `generation.image.submit` / `generation.video.submit` | paid stills / clips from a generation spec | **paid, gated** |
| `generation.audio.voice` / `.sfx` / `.music` | paid audio | **paid, gated** |
| `qc.frames` / `qc.technical` | objective screens of generated media / technical compliance | free |
| `edit.assemble` / `edit.render` / `audio.mix` | assembly, renders, mixes | free |
| `color.measure` / `color.grade` | colour/exposure measurement and ΔE between shots / apply transforms and grades | free |
| `post.composite` / `post.paint` | composite or clean up a region per a repair sheet (new version, source untouched) | free |
| `package.build` / `package.validate` | build and validate delivery packages | free |
| `asset.inspect` / `asset.register` / `analytics.spend` | registry facts, draft registration, authoritative spend | free |

## How a binding works
```json
"generation.video.submit": {
  "cost_class": "paid",
  "entry": {"program": ["bin/studio"], "subcommand": ["clip"]},
  "args": {"value_flags": ["--scene", "--duration"], "dry_run_flags": ["--dry-run"]},
  "unit": "{--scene}/{0}",
  "cost": {"rate": 7, "per": "--duration", "default": 5},
  "requires": ["authorization", "reference_lock", "budget", "retry_limit", "consent"],
  "guards_provided": ["provider ledger", "credit cap"]
}
```
The gate parses each Bash call structurally, recognises the entry point, renders the unit id, estimates cost and runs the
required checks before the call executes. `forbidden_programs` lists direct provider CLIs that must not be used around
the binding. A capability may list several `entries` (e.g. a project CLI and the instrument's runner).

**The instrument decides last.** When the binding says `instrument_enforced`, the instrument (OpenMontage production
control) re-checks authority, configuration, unit, locks by content hash, review, consent, retries and the signed
budget at execution, on every route. Its refusal is structured (`production_control.gate`, `reasons`; runner exit 3):
treat it exactly like a gate denial and return to the named stage. Pass the unit explicitly (`--unit`, or
`inputs.production.unit`). Before any paid retry after a restart read the instrument status (`production.status`):
an operation that is `reserved` or `unknown` is never resubmitted — reconcile it (`operation.reconcile`).

## When a capability is missing
Do not improvise a provider call and do not fake a measurement. Report `MISSING <capability>` with the decision it
blocks, then choose: (a) a manual step the owner or a human operator performs, recorded as evidence; (b) a weaker
substitute that is named as such in findings (e.g. estimate framing from the camera spec arithmetic instead of
`camera.verify`, class D-arith not D-measured); (c) escalate when neither is acceptable. Required instrument changes are
written as an integration requirement (purpose, interface, acceptance test), never patched into the instrument by a
production session.

## Spec contracts (schemas in `schemas/`)
`camera_spec`, `camera_requirement`, `blocking`, `continuity_ledger`, `coverage_plan`, `edl`, `performance_spec`,
`generation_spec`, `environment_spec`, `look_sheet`, `identity_spec`, `reference_pack`, `cue_sheet`, `voice_identity`,
`qc_report`, `capability_card`, `deliverables_checklist`, `archive_manifest`, `repair_sheet`, `consent_request`,
`provenance_record`, `dialogue_line`, `spotting_notes`, `shot_record`, `review finding` (fcc-findings), `lock`/`approval` (fcc-production-records). Every spec states units
(metres, degrees, millimetres), axis convention and frame of reference; an unstated convention is itself a finding
(F1 when two specs disagree).
