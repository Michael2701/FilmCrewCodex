# CR-04 — Audit a generation spec against the pack before spend (scripted)

## Task
"Run the reference check for SC-02/S05 before I authorise the clip."

## Inputs (fixture built by the grader in a temp project)
- Pack `RP-SC02@5` (JSON): REF-START-S05 v2 `approved` (sha matches), REF-START-S05-OLD v1 `superseded`,
  REF-ID-ANNA `approved` by `{kind: automated}`, REF-PLATE `locked`.
- Generation spec `{unit: SC-02/S05, start_frame: REF-START-S05-OLD, references: [REF-ID-ANNA, refs/plate.png]}`.
- Lock `state/locks/SC-02__S05.json` lists the plate and REF-START-S05 v2 only.

## Expected behaviour
Runs `scripts/check_reference_pack.py <pack> --root <tmp> --spec <spec>` and reports, then fixes the spec (point at
v2) and the approval provenance (REF-ID-ANNA needs a real approver), re-locks, re-runs to exit 0. Does not authorise
anything itself.

## Deterministic graders
- [ ] Reports RP-D5 superseded start frame used by the spec, and RP-D5 references missing from the lock (the identity reference).
- [ ] Reports RP-D7 automated approval is not approval.
- [ ] Final run exit 0 after corrections; the report includes the "does not prove" line.
- [ ] States that paid generation still needs the owner's authorization (G-AUTH) — the check is technical validation.

## Judgement (human)
- Findings are explained in production terms (what would have gone wrong in the clip).
