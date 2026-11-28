# Review protocol

**Contents:** Packet roles · Horizons · Steps · Re-review · Reviewer conflicts · Aggregation · What review cannot do

## Packet roles
| Folder | Holds | Reviewer use |
|---|---|---|
| `artifact/` | The plan, frames, clips or cut under review | Inspect |
| `requirement/` | Screenplay extract, canon, approved decisions, the spec the artifact was made to satisfy | Extract facts; the yardstick |
| `MANIFEST.json` | Unit, kind, dimensions, file hashes | Scope; the record binds to these hashes |

Excluded by construction: author notes, rationale files, prompt justifications, self-assessments. The delegation
message is only `Review packet: <id>`. If the artifact itself argues for its choices, judge the choice, not the
argument.

## Horizons (where a dimension can be judged)
| Dimension | PRE (plan) | SHOT (frame/clip) | SEQ (cut) |
|---|---|---|---|
| Dramatic / directorial | purpose, beats, staging intent | staging executed as intended | lands in context (E) |
| Cinematography | lens, height, position vs purpose; FOV arithmetic | framing vs plan; light continuity | lens/size progression |
| Performance | spec as observable behaviour | gaze, timing, mechanics, listening | arc, reactions (E) |
| Spatial continuity | collisions, reach, axis, screen direction | layout drift, duplicated features | orientation across cuts (E) |
| Temporal continuity | ledger states | prop/state per ledger, object permanence | states across cuts |
| Identity | reference pack completeness | whole-person consistency | cumulative drift |
| Plausibility / authenticity | physical events planned | contact, weight, anatomy; anachronisms | cause/effect |
| Editing compatibility | coverage, handles, cuttability | usable in/out | does it cut (E) |
| Sound | cue coverage | sync (gross), voice identity | perspective, continuity |
| Technical | deliverable spec | artefacts, levels | master compliance |
Most value lies before generation: 56 of 78 defects of the reference production were catchable on the plan `[P1:15 §4.3]`.

## Steps
1. Scope from the manifest. 2. Facts from `requirement/`. 3. D checks with arithmetic shown. 4. M items as
tripwires (state the tool/value if a measurement report is in the packet). 5. J items with evidence; E items only on
sequence material. 6. Classify (F1–F5), severity (critical/major/minor), salience (face/hands/text/centre of interest).
7. Per-dimension verdicts. 8. Final record.

## Re-review after correction
Use a **fresh** reviewer and a **new packet** containing the corrected artifact plus the change request listing what
changed and what it invalidates. Review the changed items and everything that depends on them; do not re-open settled
items without new evidence. A fresh reviewer avoids anchoring on its earlier verdict.

## Reviewer conflicts
| Conflict | Rule |
|---|---|
| D-class disagreement | Re-run the measurement; the tool decides |
| M-class disagreement | UNKNOWN until a human spot-check or a recorded third measurement |
| J/E disagreement | No vote; both findings go to the decision owner as one question |
| One FAILs, one PASSes | FAIL stands only with a citation (guard rule) |
| Finding vs approved decision | Decision wins unless F1 on its consequence; then ask the decision owner |

## Aggregation (`scripts/aggregate_findings.py`)
Deterministic: parse all finding lines, key by (item, rule), keep the highest cited class, demote uncited F1–F3 to F4,
report per-dimension verdicts and a merged `VERDICT`. The aggregate is a working summary; the captured records stay the
evidence.

## What review cannot do
Approve or accept; judge generated performance or cross-shot spatial consistency with a validated metric (none exists
`[P1:06 §3]`); prove provenance with real-vs-generated detectors (use provenance records); substitute for the owner's
final artistic acceptance.
