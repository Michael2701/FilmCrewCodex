---
id: fcc-production-economics
title: Production economics for generated media
version: 0.1.0
units: [metrics, waste-classes, lock-before-spend, vertical-slice, retry-policy, accounting]
---
# Production economics for generated media

**Contents:** Metrics · Waste classes · Lock before spend · Vertical slice · Retry policy · Accounting rules · Evidence

## Metrics (compute from the instrument's ledger, never from memory)
| Metric | Definition | Use |
|---|---|---|
| Cost per accepted shot | all credits spent on a unit ÷ accepted units | planning the next segment |
| Attempts per accepted shot | paid attempts ÷ accepted units; first-attempt acceptance rate | method comparison |
| Cost per finished second / minute | all credits ÷ seconds in the locked cut | budget forecasting |
| Waste share | credits on unused material ÷ all credits, split by waste class | process correction |
| Rejected-generation share by origin | rejected attempts grouped by defect origin (fcc-correction-loop) | where to invest preparation |
| Preventable share | credits on attempts whose defect was detectable before spend | quality of pre-generation review |

## Waste classes (tag every rejected or unused paid attempt with one)
1. **Superseded upstream** — inputs changed after spend (set, frames, prompt method, directing).
2. **Rejected before lock** — generated while inputs were still being explored.
3. **Planning defect** — the plan/spec was wrong (geometry, eyeline, presence, behaviour unspecified).
4. **Model limitation** — correct spec, capability cannot deliver.
5. **Stochastic** — same spec, unlucky result; a retry is justified.
6. **Editorial** — fine shot, not needed by the cut.
Classes 1–3 are preventable; class 5 is the only one a plain retry addresses.

## Lock before spend
Spend only on locked inputs: approved environment, proxies at canon scale, reviewed blocking and camera plan, locked
reference frames, a complete generation spec. The gate enforces "locked and unchanged"; the discipline is to lock only
what has passed review. Exploration happens with free capabilities (previs renders, mannequins, local drafts).

## Vertical slice
Before committing a segment budget, take one representative unit (hardest dialogue beat, typical camera) through every
stage to an accepted, cut-in shot. Measure cost per accepted shot and the failure origins, then size the segment budget
and retry limit from that measurement, not from optimism. Re-slice when the method or model changes.

## Retry policy
- Default retry limit per unit and operation is a delegation parameter (start with 2–3 paid attempts).
- A retry needs a declared, regeneration-fixable failure class (5) and one changed variable when the cause is unclear.
- After the limit: change the method (split the action, re-cover with a different set-up, composite, insert) or
  escalate with the packet in fcc-correction-loop.

## Accounting rules
- Count rejected attempts in every cost metric; a "cost per shot" that ignores rejects is not a cost.
- Record the estimate before the call (gate reservation) and the actual from the instrument after it.
- An upstream change request must state the paid work it invalidates and its cost before it is approved.

## Evidence
The reference production segment 1: ≈ 26 % of credits superseded by an upstream change, ≈ 45 % including material rejected before inputs
were locked; 2.52 attempts per accepted clip; first-attempt acceptance 0.425; ≈ 17.3 credits per accepted generated
second `[P1:15 §2]`. Segment 2 pre-production: 10 director documents and 11 executor reports with 0 paid credits
`[P1:15 §2]`. Single project; numbers are evidence of mechanisms, not norms.
