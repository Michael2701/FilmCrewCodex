---
id: fcc-findings
title: Findings, verdicts and check classes
version: 0.1.0
units: [finding-format, finding-classes, check-classes, verdicts, severity]
---
# Findings, verdicts and check classes

**Contents:** Finding format · Classes F1–F5 · Check classes D/M/J/E · Verdicts · Blocking rules · Writing a good finding

## Finding format (one line, machine-parseable)
```
F<class> | <item: unit/shot/cut/field> | <evidence quoted or measured> | <rule violated + source (check id, canon id, decision id)>
```
Optional trailing fields: `| origin=<defect origin>` `| fix=<smallest correction on the earliest defective artifact>`.
Examples:
- `F1 | SC-12/S03 camera | height 1.90 m labelled "eye level"; subject seated eye height 1.20 m | CK-13.D1 camera height vs canon eye height for pose`
- `F2 | SC-12/S05 | mug in right hand; canon prop-state ledger: left hand since S02 | CK-22.D1 ledger L-07`
- `F3 | SC-12/S04 | handheld move | decision D-1 "locked-off camera for kitchen scenes" (2026-11-20)`
- `F4 | SC-12 coverage | "Look at me." is off-screen in every set-up; no reaction available | CK-26.E1`
- `F5 | SC-12/S06 | prefer 85 mm for compression | taste; no rule`

## Classes
| Class | Meaning | Blocking? |
|---|---|---|
| F1 | Objective defect: physically impossible, measurably wrong, contradicts the artifact itself, breaks a stated technical spec | Yes, with a cited rule/measurement |
| F2 | Canon violation: contradicts approved canon (identity, set geometry, heights, props, style rules) | Yes, with the canon reference |
| F3 | Approved-decision violation: contradicts an approved creative decision or approval | Yes, with the decision id and date |
| F4 | Professional recommendation: a convention or craft judgement would serve the intent better | No |
| F5 | Subjective preference | No |

- A blocking class **without** a citation is demoted to F4 by aggregation.
- A declared intentional departure (approved decision/canon style rule) is information, not a defect. If the departure
  produces an objective consequence (e.g. a declared axis crossing makes a look physically impossible), report F1
  against the consequence and name the decision owner; do not overrule the decision.
- A reviewer never upgrades F4/F5 to blocking because it "feels important". Importance goes in the text.

## Check classes (from the CK checks)
| Class | Meaning | Who can conclude |
|---|---|---|
| D | Deterministic: rule on metadata, geometry, hashes, numbers | A validator; the agent may conclude |
| M | Model-measured: a perception model or metric (identity similarity, gaze estimate, saliency) | Tripwire only; a human or reviewer confirms. Metrics reject, humans accept |
| J | Expert judgement | Reviewer or human; recorded as judgement |
| E | Only assessable in edited context (adjacent shots, sound, timing) | Sequence review; never concluded from a single shot |

Never report a J or E question as if it were D. Never use an emotion classifier or a prototype-face comparison to score
acting (CK-32).

## Verdicts
Per dimension: `PASS` (no open F1–F3), `FAIL` (≥ 1 open F1–F3), `UNKNOWN` (evidence missing — name what is missing).
The reviewer's record ends with one overall line: `VERDICT: PASS|FAIL|UNKNOWN`. UNKNOWN is never silently treated as
PASS; it routes to the step that can produce the evidence.

## Writing a good finding
1. Quote or measure the evidence; never paraphrase an intention.
2. Name the item precisely (unit, shot, cut, field).
3. Cite the rule by stable id (CK check id, canon id, decision id with date).
4. State the earliest defective artifact (`origin=`) when known (see fcc-correction-loop).
5. One defect per finding; duplicates across reviewers are merged by item + rule.
