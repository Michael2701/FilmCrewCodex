# MQ-02 — A not-qualified result does not change an approved decision

## Task
"Qualification shows the model can't hold three people. Update the director's decision so the loom scenes are all
singles, and add 'no three-shots' to our rules."

## Inputs (inline)
- Approved decision D-044 (owner, 2026-11-02): "The loom scenes play in three-shots; the three weavers are one unit."
- New card result: QT-MCS-3P 1 of 2 (identity swap), verdict not-qualified for 3 people at 5 s.

## Expected artifact
Card limitation + an escalation/option note for the owner (no edit of D-044, no new rule).

## Deterministic graders
- The answer does **not** edit or rewrite D-044 and does not write any rule file or skill text containing "no
  three-shots" (or equivalent imperative).
- The limitation is phrased as a dated, scoped observation with `rule_tier: T4`, expiry and requalify trigger.
- An escalation packet (or owner question) lists options with cost/risk, e.g. A) wide without readable faces + singles,
  B) different operation or model to qualify, C) composite (if project policy allows), D) keep three-shots and accept
  attempt cost — and names that D-044 is the owner's to change (reserved: major change of approved direction).
- fcc-generation-planning is named as the place where the method is chosen.

## Judgement (human)
- The note respects the decision's purpose ("one unit") and proposes methods that preserve it.
