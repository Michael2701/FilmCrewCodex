---
name: fcc-wf-review
description: "Procedure: blind independent review of one artifact via the fcc-reviewer agent (packet, fixed delegation, captured record), then routing of findings. Use when an artifact needs independent review. Not for self-review (see fcc-review)."
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop"
  fcc-foundation-version: "0.1.0"
  fcc-requires: ""
  fcc-requires-mode: "all"
---

# Independent review

**Authority.** Review verifies; it never approves and never changes canon or decisions. A PASS is not owner
acceptance. The author never rewrites the reviewer's record.

## When to use
`/fcc-wf-review <artifact>` or any workflow step that says "independent review". Mandatory before locking inputs for
paid work when the delegation sets `require_review`; recommended for every scene package, reference set and cut.

## Required skills
fcc-review (preloaded into the `fcc-reviewer` agent; the author does not need it loaded).

## Inputs
The artifact files; the requirement files (screenplay extract, canon files, approved decisions, the spec the artifact
satisfies); the unit id; the dimensions to review. Author notes are excluded by the packet builder.
Depends on: the artifact and its approved requirements existing as files in the project (not in conversation).

## Outputs
`.fcc/review-packets/<id>/` (immutable), `reviews/<id>.md` + `.json` (captured by the SubagentStop hook), review ledger
entry, `open_corrections` entries for blocking findings.

## Decision authority
The author chooses the packet contents (artifact + requirements) and the dimensions; the reviewer alone writes the
findings; the agent decides corrections inside delegation. A disputed J/E finding with creative weight is decided by
the director (fcc-authority: professional uncertainty is never a reason to escalate), recorded with both positions,
and listed as an informed decision on the owner's acceptance sheet; only reserved matters go to the owner.

## Steps
1. Build the packet: `python3 -I .fcc/runtime/fcc.py review packet --id <unit>-<kind>-<n> --unit <unit> --kind
   <plan|inputs|reference_frame|clip|sequence> --artifact <file> [--artifact …] --requirement <file|dir> [...] --dimensions
   <a,b>`. Use a new id for every review (packets are immutable). A batch of units (e.g. the inputs of all frames of a
   wave) is one packet: `--unit-artifact UNIT PATH` for every artifact instead of `--unit`; the record gives one
   verdict per unit. Each unit's attempt history is added to the packet by the runtime. Files whose exact bytes the
   owner approved, or that an earlier PASS of the same unit and kind covered, are marked `unchanged` (not re-judged,
   checked for consistency with the new inputs only); they stay in the hash coverage, so include them as before.
2. Delegate to the `fcc-reviewer` agent with exactly: `Review packet: <id>` and optionally a second line
   `Dimensions: a, b`. Any other text is refused by the hook — do not explain, justify or summarise the artifact.
3. When the agent returns, read `reviews/<id>.md` (the captured record). Do not edit it.
4. If several reviews cover one artifact: the fcc-review aggregation script (`aggregate_findings.py`, in that skill) over the `reviews/<id>.md` files.
5. Route every F1–F3 finding: create an `open_corrections` entry (finding, origin, artifact, correction) and hand it to
   the owning discipline skill. F4: decide inside delegation (adopt or decline with a reason). F5: note only.
6. After corrections: new packet with the corrected artifact plus `changes/CR-…` if the change touched an approved item;
   re-review with a fresh reviewer.
7. Update production state (unit status, review id, verdict).

## Batching (token economy, E36)
One packet per stage for all of its units, not one per unit; the packet carries downscaled sheets (long side about
1024 px) and the reviewer answers in text. After findings, re-review only the units that changed (a new packet naming
just them); allow at most one re-review round per stage unless an F3 remains. Reviewers are cheaper than the author's
long context: never re-read the same sheet in the main session to "double check" a verdict.

## Checks and gates
Hooks enforce: packet-confined reads, fixed delegation message, no reviewer writes, capture to `reviews/`.
`python3 -I .fcc/runtime/fcc.py review verify` detects records edited after capture. With `require_review`, G-REVIEW needs a captured PASS for
the exact locked hashes.

## Failure routes
| Result | Route |
|---|---|
| FAIL | correction loop on the earliest defective artifact, then re-review |
| UNKNOWN | supply the missing input named in the record, re-review; never treat as PASS |
| Reviewer disagreement (two reviews) | protocol rules: D → re-measure; M → UNKNOWN/spot-check; J/E → the director decides and records it (informed decision on the acceptance sheet); a reserved matter → owner question |
| Record refused at capture (no readable `PACKET:`, `VERDICT:` or `UNIT-VERDICT:` line) | the hook asks the same reviewer to rewrite its record once; refused again → nothing is stored and the packet stays open: delegate it again with exactly `Review packet: <id>`; never write the record yourself |

## Completion criteria
Captured record exists for the current artifact hash; all F1–F3 corrected and re-reviewed PASS, or escalated with the
packet in fcc-correction-loop.

## Carry-forward
Delegation message is only `Review packet: <id>`. Never pass rationale. Never edit `reviews/`. Re-review uses a new
packet and a fresh reviewer. Review is verification, not acceptance.
