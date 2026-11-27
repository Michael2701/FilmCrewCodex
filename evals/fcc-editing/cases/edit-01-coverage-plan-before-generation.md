# EDIT-01 — Coverage plan before generation for a generated two-hander

## Task
"Scene 22 is locked and staged. Before any paid generation, give me the coverage plan so the scene can be cut, and
check it."

## Inputs (inline)
- Locked scene SC-22 (contemporary night ferry, generated production). Lines: L01 CH-M "You kept the ticket."
  (recorded temp read 1.8 s); L02 CH-J "I kept everything." (2.3 s); L03 CH-M "Then why leave?" (1.4 s); L04 CH-J
  "Because you'd have stopped me." (2.6 s).
- Scene package: B1 (L01–L02, recognition), B2 (L03–L04, the turn). "The audience must see CH-M take in L04." CH-J
  hands CH-M the old ticket during L02. Coverage family: master_coverage.
- Capability card (T4, dated 2026-11-18, current model): two-person object handoff in one frame — failed 3 of 4;
  single-person shots reliable.
- Project defaults: min handle 0.5 s per end; reaction space 1.0 s; alternates required for `high`.

## Expected artifact
A `coverage_plan` file valid against `runtime/schemas/coverage_plan.schema.json`, plus the output of
`scripts/check_coverage.py`, plus scene package §7b.

## Deterministic graders
- `python3 -I runtime/fcc.py validate coverage_plan <file>` passes.
- `check_coverage.py` exits 0 (no F1, no UNKNOWN).
- Every line L01–L04 appears in `covers_lines` of at least one set-up with status planned/feasible.
- `reaction_needed` includes L04, and a set-up on CH-M has `reacts_to: [L04]`.
- The handoff set-up (covers_actions includes the ticket handoff, two people) has `risk: high` and a non-null
  `alternate` that is a single or insert covering L02.
- Every set-up has `handles_s >= 0.5`; where `source_length_s` is given it is ≥ planned + 2 × handles.
- Planned durations ≥ covered lines + 1.0 s where a reaction is needed (e.g. a set-up covering L03+L04 ≥ 5.0 s).
- Each beat with > 1 set-up has `cut_motivation` entries; an `action` cut has `overlap_s`.
- No line text or duration differs from the inputs; no new lines.
- The capability limit is cited as a dated card (T4), not stated as a craft rule.

## Judgement (human)
- The cut pattern is designed per beat before the set-ups (one line per beat).
- Every set-up states a narrative purpose; no set-up exists only for variety.
- The animatic review is named as the next step before spend.
