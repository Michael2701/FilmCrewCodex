# Risk, economics and the spend gate

**Contents:** 1 Risk classes · 2 Estimates and budgets · 3 Retry limits · 4 Lock-before-spend sequence · 5 The gate
(G-AUTH … G-CONSENT) and `python3 -I .fcc/runtime/fcc.py check` · 6 Vertical slice and batches · 7 Accounting · 8 What the instrument already does

## 1. Risk classes (`[HY]` calibration; measure per project)
| Class | Typical content | Planning consequence |
|---|---|---|
| low | static or simple move, one person, no contact, no dialogue onset | 1 attempt planned |
| medium | one person acting with a prop or a line; simple two-person frame without contact | 1–2 attempts; acceptance list tight |
| high | two people interacting, object handoff, off-screen gaze with two faces in frame, 3+ people, partial secondary figures, close-to-camera subject, physical event | anticipated failures + fallback route before spend; consider split/re-cover now |
| very-high | novel physics, crowds with action, long continuous action, fire/liquid/glass interaction | plan as VFX/plate/composite or re-design; vertical-slice it |
Risk drives attempts planned, contingency and review depth; it never justifies skipping pre-generation review — those
are the cheapest defects to fix `[AI; 06 §1.21]`. Of 78 defects of the reference production, 56 were catchable before generation `[P1:15 §4.3]`.

## 2. Estimates and budgets
`estimate = per_attempt × attempts_planned`, in the budget unit agreed with the owner (credits or money; the unit policy
is the owner's `[P1:15 RQ-32]`). `basis` cites the binding's cost rule and the date of the rate; rates are volatile T4
data `[06 §1.21]`. The scene plan's planned + contingency must fit the delegation's budget; if it does not, escalate
before the first call (budget increases are reserved).

## 3. Retry limits
The delegation's `retry_limit` is the maximum paid attempts per unit and operation (gate G-RETRY); the spec's
`retry_policy.limit` (retries after the first) never exceeds it. A retry needs a failure class a new attempt can fix
(stochastic artefact, minor motion glitch; a behaviour miss only with one changed variable; identity drift only after
the references were verified). Planning defects route upstream (fcc-correction-loop). The reference production: retries without diagnosis
(4 retries on one burner shot) ended in a re-design anyway; the project then required failure code + observation +
declared changes and capped retries `[P1:15 RM-M3]`. The cap value is a project parameter `[P1:15 §8]`.

## 4. Lock-before-spend sequence
directing locked → geometry validated (blocking.validate, camera.verify) → ledger verified → animatic reviewed at
sequence level → references locked → start frames approved → specs checked (and independently reviewed if required) →
gate dry-run → spend `[P1:15 RQ-12; fcc-production-economics]`. An upstream change after spend invalidates dependent
paid work explicitly: the change request lists it with its cost `[P1:15 RM-M1, BM-21]`. When a tool or method changes,
carry every check of the old method over or have the owner retire it `[P1:15 RM-M2, RQ-18]`.

## 5. The gate and `python3 -I .fcc/runtime/fcc.py check`
Spend is enforced by the runtime, not by this skill (fcc-authority "What the runtime enforces"):
- **G-AUTH** — a valid signed owner authorization covers this unit and operation (delegation or approval).
- **G-REF-FRAME** — every locked input's hash still matches the file on disk (owner approval or delegated lock).
- **G-BUDGET** — reserved spend + this estimate ≤ authorized budget; the ledger chain is intact.
- **G-RETRY** — attempts for this unit and operation < retry_limit.
- **G-CONSENT** — every declared identity has signed consent covering the operation.
- (G-REVIEW when the delegation requires an independent review PASS on the locked hashes.)
Before asking for spend, run the dry evaluation `python3 -I .fcc/runtime/fcc.py check <capability> <unit> --estimate N`
(no reservation) and read which gate denies. A deny is information about the plan: fix the lock, the estimate or the
scope; ask the owner only for what is reserved (authorization, budget, consent). Never call a provider directly, never
edit approvals, budgets or ledgers, never create or extend a delegation (R-A4). Direct provider CLIs and disabled
instrument guards were real bypass paths in the inspected instrument `[P2:14 §4.4 B1–B7]`.

## 6. Vertical slice and batches
Take one representative hard unit through every stage to an accepted, cut-in shot before committing the segment; size
budget and retry limit from that measurement `[P1:15 RQ-29, OS-17]`. In any batch, run the first item alone and gate
the rest on it `[P1:15 RM-M5]`.

## 7. Accounting
Cost per accepted shot counts all attempts including rejects; attempts per accepted shot and first-attempt acceptance
by risk class; cost per finished minute from the locked cut; waste by class (superseded upstream, rejected before lock,
planning defect, model limitation, stochastic, editorial) — read from `analytics.spend`, never from memory
(fcc-production-economics). Reference point, single project: 2.52 attempts per accepted clip, first-attempt acceptance
0.425 `[P1:15 §2]` — evidence of mechanisms, not a norm.

## 8. What the instrument already does
The inspected instrument has its own fail-closed chain (retry policy with failure code, observed, hypothesis, changed;
credit cap; frame approval with hash; preflight; budget after sync; job ledger dedup) `[P2:14 §2 row 9, §4.4]`. Teach
the method; do not re-implement those mechanisms. Bind them through `.fcc/bindings.json` (`guards_provided`) and keep
the FilmCrewCodex gate as the first layer.
