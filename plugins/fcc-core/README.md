# fcc-core 0.10.0 — FilmCrewCodex

Professional filmmaking competence for Claude Code: 24 discipline skills (directing, cinematography, performance, script supervision, previs, production design, editing, sound, colour, VFX, producing, generation planning, review, technical QC and more), 13 explicit production workflows (`/fcc-init`, `/fcc-wf-scene-prep`, `/fcc-wf-produce-scene`, …), the independent `fcc-reviewer` agent, and a stdlib-only runtime that gates paid generation on signed owner authority, locked inputs, budget, retries and consent.

Install: `claude plugin marketplace add <path-or-repo>` then `claude plugin install fcc-core@filmcrewcodex`. Then type `/fcc-init` in a film project. The plugin activates no hooks until a project is initialised.

Built from `src/`, `foundation/`, `crew/`, `runtime/` by `build/build.py` — do not edit here. Documentation: docs/INSTALL.md, docs/OPERATING_GUIDE.md, docs/INTEGRATION.md, docs/KNOWN_LIMITATIONS.md. Licence: Apache-2.0 (see LICENSE).
