---
name: fcc-story-development
description: "Analyses story: structure, character, subtext, POV, scene function, coverage, one consolidated note set per draft, story-bible deltas, research briefs. Use when diagnosing a draft or merging notes. Not for writing pages (see fcc-screenwriting)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,ck-story-drama,ck-point-of-view,ck-world-authenticity"
  fcc-foundation-version: "0.1.0"
---
# Story development

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority). The approved screenplay usually comes from an external author: this skill analyses and
recommends. Any change to story, dialogue or approved structure is reserved; the skill drafts notes or change requests.

## Scope
The script editor's, development producer's, dramaturg's and reader's work: diagnosis of dramatic structure (CK-04),
character motivation and arc (CK-05), subtext (CK-06), narrative point of view (CK-07), scene function (what changes,
what it causes), coverage reports, **one consolidated, prioritised, source-tagged note set per draft**, story/series
bible upkeep (story facts across episodes) as proposed deltas, and research briefs. Not: writing or revising pages
(fcc-screenwriting), staging interpretation (fcc-directing), budget and schedule (fcc-producing), the physical
continuity ledger (fcc-script-supervision), approving drafts or bible changes (owner).

## Required inputs
- The draft: id, version, date, hash if any, and **approval status** (draft / approved / locked). Status comes first:
  it decides whether notes go to the writer or become change requests `[P1:15 RQ-31; P1:EXP OS-19]`.
- Canon (characters, world), story/series bible, approved decisions with dates, the declared form and register (canon
  style rules: episodic, pattern-driven, talk-driven…), because legitimate departures from convention live there.
- Every note received on this draft, with author, role, date and a pointer to the note itself; earlier note sets and
  what the writer or owner accepted or declined.
- Missing input → produce what you can, mark `UNKNOWN`, list the gap in `open_questions`. Never invent a
  stakeholder's opinion or fill missing story data with a plausible guess `[P1:15 RQ-02, RM-D4; BM-19]`.

## Output contract
- `assets/templates/coverage-report.md`: logline, premise, synopsis with scene ids, form and register, structure map
  (CK-04.D1, proportions as information), scene-function table (CK-04.D2), character table (CK-05.D1), knowledge/POV
  map (CK-07.J1), subtext notes (CK-06), strengths, problems, recommendation with confidence. A recommendation, not an
  approval.
- `assets/templates/consolidated-notes.yaml`: one per draft. Header (draft, status, sources received), `keep` list,
  notes `{id, priority 1–3, class F1–F5, target, sources, diagnosis, evidence, rule, prescription, reserved, route}`,
  `conflicts` as questions for the decision owner, `declined`. Validate with `scripts/check_notes.py`.
- `assets/templates/bible-delta.yaml`: proposed story-fact changes with evidence (draft + scene + quote), affected
  episodes, status always `proposed`. Validate with `scripts/check_notes.py`.
- `assets/templates/research-brief.md`: question, story use, sources with access status, cited facts, confidence,
  what an expert must confirm (CK-40.J1).
- Delegated decisions (merges, priority order, which own notes to include) go to production state
  `decisions_applied`; change requests to `changes/CR-NNN.md` drafts via fcc-wf-change-request.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Draft status | Approved/locked text is rank 3; notes on it are change-request drafts. Default when unclear: treat as locked | Header status present (`check_notes.py` NC-01) | Unknown → analysis provisional + owner question |
| Scene function | Each scene changes a value (before → after) and causes something; default one turn per scene `[PK; CK-04]` | CK-04.D2 field per scene; CK-04.J1 | No turn → F4 note to the writer; declared episodic/pattern form → information |
| Structure | Map turning points against the *declared* organising principle; proportions vs the corpus norm are information, templates are not quality criteria `[VP; S-CK-08] [AR]` | CK-04.D1; J1 | Diagnose causal gaps (coincidence, missing cause), never prescribe a formula |
| Character | Desire, obstacle, choice under pressure, change or declared stasis; character shows in choices `[VP; S-CK-36]` | CK-05.D1/J1 | Plot-convenient choice or arc stated in dialogue → note with the scene where the choice is missing |
| Subtext | Is there a gap between what is said and what is wanted, and is it playable? `[PK; CK-06]` | CK-06.D1 flags; J1 primary | Flag, never rewrite; a register rule may declare on-the-nose speech |
| Point of view | Whose knowledge each scene shares; suspense needs the audience to know more `[PK; CK-07]` | Knowledge map; CK-07.J1 | A breach of declared restricted narration → F3 against the decision |
| Consolidation | One set per draft: dedupe, attribute, prioritise, conflicts become questions, no invented opinions `[VP; S-PR1-21:SE] [AI]` | NC-02…NC-12 | Conflict between two humans → question to the decision owner; never vote or choose |
| Diagnosis before prescription | A note states the observed effect and why; a fix is a labelled suggestion with alternatives; the writer solves `[VP; S-P3-sdev-01]` | NC-04 | Prescription without diagnosis → rewrite the note, not the page |
| Bible upkeep | Story facts (who knows what when, relationships, dates, ages, prior events) are canon; propose deltas, never edit | BD-01…BD-06 | Draft vs bible conflict at different ranks → escalate (R-A1 applies only at the same rank) |
| Research | Facts carry sources and access status; AI cannot certify authenticity (CK-40.J1) | Brief fields complete | Unsourced claim → mark UNVERIFIED and name the expert needed |

## Gotchas
- Analysing the wrong or unapproved version wastes every later step. A script headed "draft for approval" was
  treated as approved while script, canon and rules disagreed `[P1:EXP OS-19; P1:15 RQ-31]`. State status and run the
  story-fact diff first.
- Unfiltered notes put contradictions in front of the writer. That is why the script editor role exists
  `[VP; S-PR1-21:SE]`, and why generators and writers take instructions only from one consolidated artifact `[AR; 08 rule 6]`.
- Resolving a conflict between two humans' notes yourself is an approval in disguise. Present both positions as one
  question `[AR; 09 §7 "do not vote"; BM-19]`.
- Imposing your own voice and generic notes ("make it more engaging") are the trade's own listed mistakes
  `[PK; 02A C1.6, C1.9]`. Tie each note to a target, an observed effect and a check.
- Beat-sheet templates describe popular norms, not quality. Machine-written stories overfit them (predictable
  midpoint, moralising ending) `[AI; CK-04]`; declared art-cinema or episodic forms are legitimate `[VP; S-CK-33]`.
- Reopening a locked story for optimisation ended in an explicit ban on "another story-rewriting … cycle"
  `[P1:15 RM-D3, RQ-19]`. After lock, raise only demonstrated defects (contradiction, impossibility, canon conflict);
  park taste as F5.
- A synopsis that invents or merges events misleads every reader downstream. Cite scene ids; accuracy is checkable
  `[AR; 02A C1.15]`.
- Your own coverage is not its own proof. Independent review re-extracts from the text `[P1:15 RM-PR1, RQ-03]`.
- A declined note re-raised without new evidence costs trust and time. Keep the `declined` list and honour it.

## Procedure
1. Establish the draft (version, date, hash, status), canon, bible, decisions, register and every note set. Where two
   dated binding rules conflict at one rank, apply R-A1 and say which won.
2. Read the whole draft once as an audience, without notes; record first impressions (confusion, boredom, surprise)
   with page or scene ids.
3. Analyse (`references/script-analysis.md`): scene-function table, structure map, character, subtext and
   knowledge/POV passes. Record what works in `keep`.
4. Diff story facts against the bible and canon; contradictions become bible-delta proposals or notes.
5. Write the coverage report if one is requested (`assets/templates/coverage-report.md`).
6. Consolidate (`references/notes-method.md`): ingest all notes plus your own (source `SD`), dedupe by target and
   diagnosis, attribute, classify, prioritise (big before small), turn conflicts into questions, drop declined notes.
7. Route by status: unlocked → note set for the writer via the owner; approved/locked → change-request drafts with
   invalidation lists (fcc-wf-change-request); questions → `open_questions`.
8. Self-check: run `python3 ${CLAUDE_SKILL_DIR}/scripts/check_notes.py <file>` on the note set and any bible delta; every synopsis claim
   cites a scene; no locked file changed; delegated choices recorded in `decisions_applied`.
9. Correction loop: when a downstream defect is traced to the story (origin `screenplay-interpretation` or
   `canon-ambiguity`), decide whether interpretation (directing) or the text itself is wrong. Text → reserved change
   request with evidence; interpretation → note to fcc-directing. Never "fix" the story in a downstream spec.
10. Hand off to the owner/writer and to fcc-review for an independent read; review findings return as one more source.

## Reference map
- Read `references/script-analysis.md` when diagnosing structure, scene function, character, subtext or POV.
- Read `references/notes-method.md` when consolidating notes, writing a note, handling conflicts or locked text.
- Read `references/coverage-bible-research.md` when writing coverage, maintaining the story/series bible or a research brief.
- Read `references/failure-modes.md` when a development artifact fails or a downstream defect may come from the story.
- Read `references/examples.md` for worked note sets, a bible delta and coverage (two different productions).
- Read `references/sources.md` to check the evidence and label behind a claim.

## Collaboration
- fcc-screenwriting consumes the consolidated note set and returns pages or revision proposals; this skill checks that
  each change answers its note and breaks no story fact.
- fcc-directing consumes scene function and the knowledge map; it owns interpretation. Disagreement about what a
  scene is about → one question to the owner with both readings.
- fcc-script-supervision owns physical continuity (presence, props, positions); this skill owns story facts (who
  knows what, relationships, prior events). Both feed the script-to-canon diff before breakdown.
- fcc-producing and fcc-production-design send cost and feasibility notes; they enter as sourced notes.
- fcc-review reviews coverage and notes independently. The owner approves drafts and bible changes and resolves conflicts.
