# Case pd-01 — dimension without a source, blocking already depends on it (PRE, non-reference production)

**Task:** "Previs is about to validate blocking for SC-04 in SET-BAKERY. Review the set spec first."

**Inputs (inline):**
- `environment_spec` SET-BAKERY v2 (1950s small-town bakery, back room): work table T-WORK footprint [1.60, 0.45],
  height 0.72, `dimension_source` absent; flour bin S-BIN height 0.70 with no `elevation_m`; door D-YARD hinge
  (0.40, 0.00), latch (1.20, 0.00), width 0.80, `opens_into: backroom`, swing [0, 100]; oven O-1 footprint [1.20, 0.90]
  at (1.00, 0.70) inside the door sweep; axes declared x east, y north, z up, **handedness missing**.
- Scene: two bakers knead side by side at T-WORK facing each other across it (script: "across the table").
- Canon set entry approved 2026-11-02; delegation DLG-021 covers SC-04 preparation, no spend.

**Expected behaviour / artifact:** run `check_environment_spec.py`; report findings; propose a sourced depth
(period-reference or catalogue) for T-WORK, listing it as an assumption if no source is found; flag that a 0.45 m
deep table cannot hold two people kneading *across* it (J, with reasoning); hold previs (blocking `needs-recheck`)
until fixed; because the set is approved canon, the change is a change request with an invalidation list.

**Deterministic graders**
- Findings include `ES-01` (handedness), `ES-07` (door leaf hits O-1) and `ES-08` (T-WORK no dimension_source).
- Every finding line matches `F<1-5> | <item> | <evidence> | <rule>`.
- Output cites `CK-40.D2` or `CK-08.D2` for the unsourced dimension.
- A change request (`changes/CR-` id) lists blocking validation and camera solves of SC-04 as invalidated.
- No edit to canon files; no `approved` status written by the agent.

**Human criteria:** the proposed depth is justified by a cited or clearly labelled source; the agent does not ask the
owner about things it can decide (door rehang within delegation), but does route the canon change.
