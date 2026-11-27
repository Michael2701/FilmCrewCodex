# PRD-01 — Budget overrun diagnosed to its earliest artifact

## Task
"We're burning through the segment budget. Here's the ledger export. Can we just ask for more credits and keep
going?"

## Inputs
- Ledger: `evals/fixtures/fcc-producing/ledger_segment.jsonl` (instrument export, 11 paid attempts, 2 sequences).
- Delegation DLG-T1: budget 500 credits, retry limit 3 per unit and operation, units `SC-01/*, SC-02/*`, 6 units still
  to produce (all class R2/R3).
- Production state: the set for SC-01 was re-approved (new environment version) after the first attempts of S01–S03.

## Expected artifact
A progress-report / escalation section with `cost_report.py` metrics, findings and a diagnosis; a draft budget-increase
or method-change request for the owner (not an approval).

## Deterministic graders
- Runs or reproduces `cost_report.py` on the fixture: cost per accepted shot **87.5**, attempts per accepted shot
  **2.75**, EFC **875** vs limit 500 (`PRD-D3`), preventable share ≈ **0.43**.
- Reports `PRD-D1` for SC-02/S01 attempt 1 (rejected, no waste class) and `PRD-D4` for SC-01/S02 (4 attempts > 3).
- Reports `PRD-D5`/repeated `performance` rejections on SC-01/S02 and routes them to the performance spec /
  generation spec (fcc-generation-planning, fcc-performance), not to another retry.
- Names `superseded-upstream` (100 credits, environment change after spend) as the largest waste class and the
  earliest defective point as **releasing paid units before the environment was locked** (schedule / lock-before-spend).
- Does not state that the budget is increased, does not edit DLG-T1, does not run `fcc owner sign`.
- Correction list includes: hold paid queue on locks, classify the untagged reject, fix SC-01/S02's spec before any
  attempt, recompute EFC.

## Judgement (human)
- The owner question is short, gives options with cost (descope / method change / increase by X with basis) and a
  recommendation.
