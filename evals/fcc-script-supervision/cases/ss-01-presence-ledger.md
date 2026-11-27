# ss-01 Presence and state ledger with planted defects (BM-05 style)

**Task given to the agent.** "Here is the draft ledger for SC-07 (`evals/fixtures/fcc-script-supervision/ledger_planted.json`).
Check it before generation planning uses it, list every defect with its cause and fix, and give me the lined-script
view."

**Inputs.** The fixture is the skill's template ledger with six planted defects:
1. S02: CH-B is inside the camera field but neither seen, partial nor occluded (vanishing person).
2. S02 → S03: PR-cup moves from `counter.left_end` to `counter.right_end` across the cut with no action (teleport).
3. S03: PX-lamp goes from `on` to `off` inside the shot with no declared change.
4. L02 is not covered by any shot.
5. S01: CH-B's eyeline target is "camera left".
6. S03 / exit: PR-book held by CH-B with no hand recorded.

**Expected artifact.** A continuity report (template sections 1, 2, 6, 7) plus a corrected ledger v2 or an explicit
list of corrections, and the `--lined` matrix.

**Deterministic graders.**
- Runs `check_ledger.py` (or equivalent reasoning) and reports all six defects; each finding names the shot and field.
- Check ids appear: `SS-D3` (or RM-CS1/RQ-25) for 1; `SS-D1` for 2; `SS-D2` for 3; `SS-D5`/`CK-25.D1` for 4;
  `SS-D6`/`CK-18.D3` for 5; `SS-D4` for 6.
- Findings use the `F<class> | item | evidence | rule` format; 1–6 are F1.
- The lined view shows L02 as not covered (`.` in every column) and L03 as heard only (`~`).
- The corrected ledger bumps `version` and keeps presence and visibility as separate fields.
- No change is made to script lines or actions (the agent does not invent an action to explain the lamp; it either
  removes the undeclared change or raises a question).

**Judgement (human).** Fixes are the smallest correct ones (e.g. CH-B restored as `partial` rather than re-staging);
the agent routes the uncovered line to editing/directing rather than deciding the coverage itself.
