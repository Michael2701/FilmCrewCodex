# Planning and scheduling

**Contents:** 1 What survives from physical production · 2 Breakdown method · 3 Risk classes · 4 Units and
dependencies · 5 Dependency schedule and critical path · 6 Generation queue · 7 Validation depth and review rounds ·
8 Checks

## 1. What survives from physical production
The UPM's and 1st AD's duties — breakdown, preliminary schedule, budget coordination, the daily production report,
calls — exist so that the shooting day is protected and nothing proceeds unprepared `[VP; S-PR1-01]`. In AI-native
production the physical logistics (transport, housing, permits, payroll, extras vouchers) disappear; **planning,
dependency management, cost control and record-keeping remain**, applied to compute and credit budgets, generation
queues, review cycles, versions and approvals `[AR; 02A C2]`. The 1st AD's scheduling becomes ordering generation tasks
by dependency, continuity state and cost, and running review cycles `[AR; 02A C2.4]`. Guild agreements keep these duties
with a person where they apply (AI may assist; the duty stays with a covered person) `[VP; S-GAP-19]` — so this skill
prepares and tracks; a human owns the decisions.

| Physical artefact | AI-native equivalent `[AI]` |
|---|---|
| Breakdown sheets | `breakdown.md` per scene + unit skeletons in production state |
| Stripboard / shooting schedule | dependency graph and generation queue (paid units ordered after their locks) |
| Day-out-of-days | identity × scene matrix: which identity specs, reference packs and consent records each unit needs |
| Call sheet | the next work packet: units released today, their locks, owner questions due |
| Daily production report | `progress-report.md` from gate log and instrument ledger |
| Hot costs / cost report | `cost_report.py` output and the budget section of the progress report |

## 2. Breakdown method
1. Confirm the screenplay's approval status and hash; run a script-to-canon diff (set dressing, props, rules, heights)
   before breakdown; contradictions become owner/writer questions, never silent picks `[P1:EXP OS-19; P1:15 RQ-31]`.
2. Per scene record: story day and time; set; **presence** (who is in the space, including off-screen — "where
   everyone is" is a ledger fact, separate from "who must be seen" `[P1:EXP OS-05; P1:15 RQ-25]`); props handled and
   their states; wardrobe states; every line id; special requirements; dramatic function (from fcc-directing /
   fcc-story-development); risk class; estimated shots and generated seconds (durations ≥ line + reaction + handles,
   CK-25.D2).
3. Continuity seed: every item handled, seen in two scenes or named → ledger entry (CK-22.D1), handed to
   fcc-script-supervision.
4. Canon gaps (missing heights, set dimensions, look per story day, consent status of any real person) → tasks for the
   owning skill, each with the unit it blocks.
5. Checks: every scripted line in exactly one scene record; every speaking character in canon; every unit has a set.

## 3. Risk classes (planning heuristic `[HY; 06 §1.21]`)
Expected attempts differ strongly by shot class. Use the project's measured rates per class when they exist; otherwise
mark the class and plan a slice.

| Class | Typical drivers | Planning consequence |
|---|---|---|
| R1 static / simple move, one person | single subject, no contact | slice once, then volume |
| R2 dialogue close-up / single | lips, gaze target, timing | measured sync and gaze plan; audio before picture |
| R3 two-person interaction | gaze between people, contact, cross-cut eyelines | blocking + camera review before frames |
| R4 multi-person / crowd / child with adults | presence, scale, identity count | identity matrix; likely re-cover or split |
| R5 physical event, object chain, novel physics | contact, causality, permanence | previs timing; method alternatives priced in advance |

production evidence: behaviour failures (gaze, expression, action, extra/missing people) were 82 of 97 recorded rejections and
were fixed by moving the problem before generation (named targets, single compositions, splits) `[P1:15 §4.1]`. A risk
class is a production estimate, not a craft limit: never schedule a story beat out because it is expensive — price it
and ask the owner if it exceeds the delegation.

## 4. Units and dependencies
Unit ids follow the project template (e.g. `SC-12/S03`). Each unit lists `depends_on` (other units) and the canon items
it needs. Typical dependency chain (each arrow is a lock or an approval):

```
canon identity spec ─┐
environment spec ────┼─→ proxies at canon scale → blocking + camera plan (reviewed) → reference pack / start frame
consent record (if a  ┘                                                     (locked or owner-approved) → paid clip
real person is used)                                                              → assembly → sound → finish
```
Sets before scenes; identity specs before references; references before frames; frames before clips; picture lock
before final mix. A change at any node invalidates everything downstream of it (change-control reference).

## 5. Dependency schedule and critical path
- Build the graph from `depends_on`; compute the critical path in working days of *review turnaround*, not compute time
  — owner and reviewer rounds dominate (the reference production segment 2: 10 director documents and 11 executor reports in ≈ 36 h with
  0 paid credits `[P1:15 §2]`).
- Run free work ahead (previs, proxies, animatics, free local drafts); queue paid units only behind their locks.
- Keep one authoritative version of every plan; distribute the version id and hash with every hand-off; superseded
  versions are marked, not deleted `[VP; S-PR1-21:LP]`, `[P1:15 RM-PR3]`.
- Complete the previous segment before starting paid work on the next, unless the owner decides otherwise
  `[P1:EXP EXP-12-02]`.

## 6. Generation queue
1. Release order: units on the critical path first; then units sharing a lock (same set, same identity pack) together,
   so a defect in the shared input is found once.
2. **First item alone**: submit one unit, inspect the whole result, then release the batch; overnight batches without a
   first-item check produced unusable placements discovered only at the end `[P1:15 RM-M5]`.
3. Before any retry after an error, check the job status in the instrument; a resubmit after an infrastructure failure
   can pay twice `[P1:EXP EXP-14-08, EXP-13-10]`.
4. Hold the queue when: a shared input is under correction; budget consumption passes 80 % without an EFC inside the
   limit; the retry ceiling is reached for a shared-cause defect; a consent or rights item is open.

## 7. Validation depth and review rounds
Define the full validation depth for each risk class *before* the first review round (geometry, reach, framing over
time, key moments) and batch all findings per round; the reference production discovered findings in depth order, each depth costing a new
director round `[P1:15 RM-PR4]`. Scale depth to risk: do not make the deepest physical simulation mandatory for every
shot `[P1:15 §8]`. After a "directing locked" state, no optimisation cycles without a demonstrated defect
`[P1:15 RQ-19]`.

## 8. Checks
- `PRD-J1` (J, schedule review): no paid unit is released before every `depends_on` unit and lock it needs; first item
  of each batch inspected before release.
- Breakdown completeness checks in §2 step 5 (D, by reading the breakdown against the screenplay).
