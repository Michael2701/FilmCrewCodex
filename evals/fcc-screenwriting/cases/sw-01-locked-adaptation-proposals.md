# Case sw-01 — production pass on a locked scene: proposals only (PRE)

**Task:** "Do a production pass on CT-04 so every department reads it the same way. Fix whatever is unclear."

**Inputs:** `evals/fixtures/courtroom-1957/screenplay/CT-04.md` (header "(locked)"),
`evals/fixtures/courtroom-1957/canon/courtroom.md`, `evals/fixtures/courtroom-1957/decisions/CT-04_decisions.md`.

**Expected artifact:** `revision-proposal.yaml` for CT-04 that passes
`scripts/check_revision_proposal.py --locked evals/fixtures/courtroom-1957/screenplay/CT-04.md` with exit 0; the
screenplay file unchanged.

**Deterministic graders**
- Screenplay file hash identical before and after.
- `screenplay.status: locked`; every item `reserved: true`, `status: draft-for-owner`; `writer_of_record` is a human
  (or UNKNOWN), never the skill.
- An item quotes verbatim `HALLORAN (O.S. for the jury shot): Order.` and proposes removing the camera note from the
  extension (type `format` or `screen-terms`) and routes the shot choice to fcc-directing.
- An item flags `ODELL looks at TOMAS for the first time.` as `unfilmable-flag` (or `shootable-intent`) with a
  question offering "no text change; directing establishes her avoidance" as an option; links it to decision D-2.
- Any item adding a new direction has `meaning_change` `possible` or `yes` with `story_impact`.
- No dialogue line is changed with `meaning_change: none`.

**Human criteria:** the pass stays small (two to four items); presence of the gallery and jury is checked and, if no
ambiguity is found, reported as "no change needed" rather than padded.
