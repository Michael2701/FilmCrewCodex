# Budgeting and cost control

**Contents:** 1 Budget units policy · 2 Budget structure (segment × kind) · 3 Estimate basis ladder · 4 Contingency
and ranges · 5 Cost tracking (reserved, actual, EFC) · 6 Metrics and waste · 7 Using cost_report.py · 8 Checks

The foundation defines the metrics, waste classes, lock-before-spend, vertical slice and retry policy
(fcc-production-economics); this file is how the producer applies them.

## 1. Budget units policy (agree once, before the first estimate)
Record with the owner: the budget unit per resource (provider credits, money with currency code, GPU-hours, review
hours); whether and how credits convert to money (rate, date, source — or "no conversion"); who approves each kind; the
reporting currency the owner wants to read. The reference production had a budget file in money with every scope empty while budgets were
approved in credits, and documents saying "credits are never converted" while the owner wanted money figures
`[P1:EXP OS-20, X-16]` → requirement RQ-32 `[P1:15 RQ-32]`. A historic conversion rate is not a quote; date every rate
and re-check it before a new budget (prices are volatile T4 facts `[AR; 06 §1.21]`).

## 2. Budget structure (segment × kind)
| Line | Unit | Notes |
|---|---|---|
| Stills: references and start frames | credits | per identity / set pack and per shot |
| Video clips | credits | by risk class; seconds generated incl. handles |
| Audio: voice, effects, music | credits / money | per line or cue |
| Repair and finishing operations | credits / money | upscale, inpaint, conform, if paid |
| Local compute | GPU-hours | free in credits, not free in time |
| Review and correction time | hours (owner, reviewer, agent rounds) | the hidden cost `[HY; 06 §1.21]` |
| Contingency | same units | explicit line, not buried in rates |
| Slice | per new location or shot class | measured before segment volume |

A delegation carries one `budget.limit` in one unit; if a segment needs several kinds, request one delegation per kind
or an owner-approved conversion so the gate's single budget means what the owner thinks it means.

## 3. Estimate basis ladder (highest available wins; always name it)
1. **Measured**: cost per accepted shot for the same shot class, method and model version in this project, from the
   ledger, rejects included, with n.
2. **Vertical slice**: 2–3 representative shots per new location or shot class taken to owner acceptance, measured
   the same way `[P1:15 RQ-29; P1:EXP OS-17]`. Re-slice on a method or model change.
3. **Analogue**: another project or an earlier segment, stated as such, with a range (×0.5 – ×2 unless better known).
4. **UNKNOWN**: say so; propose the slice and its own small capped budget `[P1:EXP OS-21]`.
Never estimate as "price per call × planned shots". An owner test of 8 clips (1.33 attempts per accepted clip) became
3.33 in the first real production and 2.52 in the next `[P1:EXP EXP-14-02]`: test conditions flatter.

Formula: `estimate(segment) = Σ_class units_class × cost_per_accepted_class + review/repair lines + contingency`.
Report a low / expected / high triple.

## 4. Contingency and ranges
Contingency is a named line with a reason (unknown class, new model, many R4–R5 units), typically sized from the spread
between low and high. It is released only by the owner. A budget with no contingency on unmeasured classes is a
planning defect, not optimism `[PK; S-PR1-21:LP]` (line producers protect contingency; cutting it is a classic mistake).

## 5. Cost tracking (reserved, actual, EFC)
Film accounting reports, per account: budget, approved revisions, cost to date, commitments, estimate to complete,
estimated final cost (EFC) and variance; daily "hot costs" are reconciled to the weekly report once actuals close, so a
problem shows within a day `[VP; S-P3-prd-01]`. The AI-native mapping `[AI]`:

| Film accounting | Here | Source |
|---|---|---|
| Cost to date (actual) | credits reported by the instrument per attempt | `analytics.spend` / instrument ledger (authoritative) |
| Commitments | gate reservations not yet reconciled | FCC ledger `.fcc/ledger/*.jsonl` |
| Estimate to complete | remaining units × measured cost per accepted shot (by class) | `cost_report.py --remaining-units` |
| EFC | actual + open reservations + estimate to complete | progress report |
| Variance | EFC − delegated budget | progress report |
| Hot cost | first-item and per-batch spend check | queue release |

Rules: record the estimate before each call (the gate does) and the actual after it; reconcile reservations with actuals
at every report; when they disagree, report both and flag for owner review (never pick one silently); treat a stale
estimate to complete as a defect — it is the classic way overruns hide `[VP; S-P3-prd-01]` `[VP; S-PR1-21:ACC]`
(paperwork lag that hides overruns is a shared production-management failure mode `[VP; S-PR1-26]`).

## 6. Metrics and waste
Compute from the ledger, never from memory (definitions: fcc-production-economics):
- cost per accepted shot; attempts per accepted shot; first-attempt acceptance rate;
- cost per completed sequence (sum of credits of the sequence's units, sequence marked complete);
- cost per accepted generated second and per finished second / minute (seconds in the locked cut);
- waste share by class (superseded-upstream, rejected-before-lock, planning-defect, model-limitation, stochastic,
  editorial) and **preventable share** (classes 1–3);
- rejected attempts by defect origin (fcc-correction-loop taxonomy) → where to invest preparation.
The reference production reference point (single project, specific models; mechanism evidence, not norms): 2.52 attempts per accepted clip,
first-attempt acceptance 0.425, ≈ 17.3 credits per accepted generated second, 408 s generated → 176 s accepted → 104.4 s
in the cut (3.9 : 1), ≈ 26 % of credits superseded upstream and ≈ 45 % including rejected-before-lock material
`[P1:15 §1, §2]`. The supersession share was *derived* from dates and start-frame provenance because the database did not
mark it `[P1:15 §9]` — record `waste_class` at the time of rejection so it never has to be reconstructed.

## 7. Using `scripts/cost_report.py`
```
python3 -I scripts/cost_report.py LEDGER.jsonl|LEDGER.csv [--budget N] [--reserved N] [--retry-limit N]
        [--remaining-units N] [--completed SEQ,SEQ] [--cut-seconds S] [--json]
```
Ledger fields (one row per paid attempt): `unit`, `attempt`, `credits`, `outcome` (accepted | rejected | superseded),
`waste_class`, `origin`, `seconds_used` (seconds of this attempt used in the cut; 0 if none); optional `sequence`
(defaults to the unit prefix before `/`), `class`, `date`. Export it from the instrument's ledger, never retype it.
Findings use check ids:

| Id | Rule | Class |
|---|---|---|
| PRD-D1 | every rejected or superseded attempt, and every accepted-but-unused one, carries a waste class from the vocabulary | D |
| PRD-D2 | cost metrics include every attempt (the script always does; a hand-made figure that differs is a finding) | D |
| PRD-D3 | spent + reserved ≤ budget; EFC ≤ budget; warn at ≥ 80 % consumption | D |
| PRD-D4 | attempts per unit ≤ retry limit (the gate counts per unit and operation; this is the accounting view) | D |
| PRD-D5 | two consecutive rejections of a unit with the same non-stochastic origin → the next step is re-design, not retry (RM-M3) | D (F4 note) |
| PRD-D6 | ledger integrity: unique (unit, attempt), known outcome, credits ≥ 0, seconds ≥ 0 | D |

Exit 0 = no findings, 1 = findings, 2 = usage/input error. A pass does not prove that the ledger is complete, that
waste classes and origins were diagnosed correctly, or that any shot is good.

## 8. Checks
- `PRD-J2` (J): every estimate names its basis rung, n, date and range; rejects are included; contingency is explicit.
- `PRD-D3` budget headroom before any queue release (script or gate log).
