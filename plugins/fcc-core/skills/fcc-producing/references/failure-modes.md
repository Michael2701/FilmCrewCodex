# Failure modes of production management

**Contents:** Table (failure → signature → diagnosis → correction → evidence) · Diagnostic order

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Spend before lock | Paid clips made from frames or sets replaced days later; large superseded share | Queue released on script order or enthusiasm, not on locks | Gate paid units on `depends_on` + locks; slice first; CR with invalidation before any upstream change | `[P1:15 RM-M1, §2, RQ-12]` |
| Cost per shot without rejects | Estimates repeatedly low by 2–3× | Price × shots; tests counted, rejects not | Measured cost per accepted shot (all attempts); basis ladder | `[P1:15 §2]`, `[P1:EXP EXP-14-02]` |
| Optimistic extrapolation | Season budget from one 40-second test | n too small, test conditions easier | Range + n + class; slice per new class | `[P1:EXP OS-17, OS-21]`, RQ-29 |
| Retrying instead of re-designing | Same origin rejected 3–4 times; credits climb on one unit | Planning defect treated as stochastic | PRD-D5; route upstream via fcc-generation-planning; ceiling in delegation | `[P1:15 RM-M3, RQ-13]` |
| Regenerating recoverable defects | Paid retries for colour/exposure or trim issues | Wrong tool for the defect | Route to post (grade/trim) | `[P1:15 RM-M4]` |
| Batch without first item | Whole overnight batch unusable | No first-item inspection | Run one, inspect, release | `[P1:15 RM-M5]` |
| Duplicate payment | Two charges for one intended attempt after an error | Resubmitted without checking job status | Check instrument status before any retry | `[P1:EXP EXP-14-08, EXP-13-10]` |
| Method swap drops checks | Quality falls after a tool change; old failures return | Checks lived in the old flow | Carry-over list; owner retires checks explicitly | `[P1:15 RM-M2, RQ-18]` |
| Silent rebuild | Downstream assets differ from approved ones with no CR | Change applied without impact analysis | CR, invalidation list, minimal diff, `needs-recheck` | `[P1:15 RQ-15]`, fcc-authority |
| Base-asset fix re-rolls everything | Fixing one set note on locked shots introduces new errors in each | Regeneration treated as editable | Options now / in grade / next scene with cost | `[P1:EXP OS-11]` |
| Agent pick reported as accepted | Owner rejects material the report called accepted | One "accepted" status for everyone | Acceptance provenance; `selected` vs `accepted` | `[P1:EXP OS-02, X-17]`, RQ-21 |
| Rule proliferation | Contradictory rules; agents follow the wrong one | Notes generalised; no scope/date | Rules registry with scope, source, date; newest wins | `[P1:EXP OS-04]`, RQ-24, RQ-34 |
| Units confusion | Budget approved in credits, reported in money (or the reverse) | No units policy | Agree units and conversion; show money if the owner wants it | `[P1:EXP OS-20, X-16]`, RQ-32 |
| Late validation depth | Each review round finds a deeper class of problem | Depth not fixed upfront | Define depth per risk class; batch findings | `[P1:15 RM-PR4]` |
| Stale or ambiguous approval | "Yes" applied to the wrong question; old approval used after a newer decision | Async channel, no question id | Approvals quote the question; check newer decisions | `[P1:15 RM-PR7, RQ-20]` |
| Hidden costs | Credits on budget, schedule weeks late | Review rounds and human time untracked | Report rounds and hours beside credits | `[P1:15 §2, §9]`, `[HY; 06 §1.21]` |
| Stale estimate to complete | EFC flat while overruns accumulate | Forecast not re-derived from measured rates | Recompute EFC every report from the ledger | `[VP; S-P3-prd-01]`, `[VP; S-PR1-26]` |
| Self-authorization | Agent "adjusts" the budget or retry limit after a gate block | Delegation treated as the agent's own | Stop; draft a request; owner signs | R-A4, fcc-authority |

## Diagnostic order (cost overrun or schedule slip)
1. Is the ledger complete and reconciled (reservations vs instrument actuals)? 2. Which waste class dominates? 3. Which
defect origin dominates the rejects? 4. Was the class preventable (1–3)? If yes, which lock or review was skipped or
too shallow — correct that step and its template. 5. If model limitation dominates: capability card + method change
(fcc-generation-planning, fcc-model-qualification). 6. Only if the plan was right and the class is stochastic is more
budget the answer — and that is the owner's decision.
