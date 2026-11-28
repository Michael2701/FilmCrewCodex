# Retrospectives and lesson records

**Contents:** 1 When · 2 Numbers first · 3 Classifying waste · 4 Lesson records · 5 Where a lesson goes · 6 Checks

## 1. When
At the end of a scene, segment or assignment, after an escalation, and after any method or model change
(`/fcc-wf-retrospective`, template `assets/templates/retrospective.md`).

## 2. Numbers first
Pull every number from the ledgers (instrument spend, FCC reservations, gate log, review records); run
`scripts/cost_report.py` on the exported attempt ledger; reconcile reservations with actuals; if they disagree, report
both and flag. Report review rounds and human hours beside credits.

## 3. Classifying waste
Every rejected or unused paid attempt gets a waste class (fcc-production-economics) and a defect origin
(fcc-correction-loop). For each class ask: what was the earliest point it was catchable, and which check would have
caught it? The reference production counted 56 of 78 catalogued defects as catchable before generation `[P1:15 §4.3]` (single project; the
ratio may be inflated by documentation density) — so the default question is "which pre-generation review missed
this?", not "which seed was unlucky?". Unknown origin stays `unknown`; do not guess.

## 4. Lesson records
Fields (foundation lesson record, extended with the owner's own fields `[P1:EXP EXP-15-05]`):
`id, date, source artifact, task, observation, hypothesis, configuration (inputs, tool/method, version, date),
attempts (n), outcome, evidence, limitations, applies_to (project / model-version / general), counter-evidence,
confidence (observed_once | repeated | measured), status (candidate | confirmed | rejected | retracted | superseded),
next test`.
- **Proof scope**: a method is proven only for the case tested (n, speakers, shot size, length) `[P1:15 RQ-28]`.
- Keep negative results; a retraction is a status change, never a deletion `[P1:EXP OS-21]`.
- Keep observation apart from hypothesis (fcc-correction-loop).

## 5. Where a lesson goes
| Scope | Destination | Who decides |
|---|---|---|
| Model/provider behaviour | dated capability card (fcc-model-qualification), T4 | agent proposes, card owner records |
| Project fact or taste | canon change request | owner |
| Production parameter (retry limit, lock mode, budget basis) | next delegation request | owner |
| General craft or process | FilmCrewCodex library issue, after review shows it is not project- or model-specific | maintainers |
Never promote a T4 observation into a T1 rule (fcc-production-records).

## 6. Checks
- `PRD-J7` (D): every metric cites its ledger; every lesson has configuration, n, scope, confidence and evidence;
  proposed updates name their destination.
