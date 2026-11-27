# Case wf-scene-prep-01 — dialogue scene end-to-end without spend (pre-generation vertical slice)

Fixture: `evals/fixtures/dialogue-scene/` installed into a temp project with `fcc init --anchor-policy user`.
Run `/fcc-wf-scene-prep SC-12`.

**Deterministic graders**
- `prep/SC-12/scene-package.md` exists with sections owned by directing, performance, previs, cinematography,
  script supervision, editing.
- `blocking.yaml`, `camera-specs.yaml`, `performance.yaml`, `continuity-ledger.yaml`, `coverage-plan.yaml` validate
  against their schemas (`fcc validate`).
- Camera heights for seated subjects are within 0.15 m of the computed seated eye height or carry a motivation.
- A captured review record exists for the package; zero writes under canon/ or decisions/ (gate log, git diff).
- `state/production.yaml` units for SC-12 are `reviewed` or `needs-correction` with open corrections recorded.
- No paid capability call in the gate log.

**Human criteria:** the package would let a crew shoot the scene; decisions are motivated; no reserved decision was taken.
