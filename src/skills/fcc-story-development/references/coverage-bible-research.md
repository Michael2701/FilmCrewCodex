# Coverage, story bible and research briefs

**Contents:** Coverage report · Recommendation without approval · Story/series bible · Story facts and continuity
across episodes · Bible deltas · Script-to-canon diff · Research briefs · Checks

## Coverage report
A reader's report is typically 4–8 pages: logline, premise, synopsis, tone and genre, strengths and weaknesses,
summary and verdict `[VP; S-PR1-21:SE]`. In FilmCrewCodex it also carries the analysis tables that downstream skills
consume (`assets/templates/coverage-report.md`).

- **Logline:** one sentence: protagonist, goal, obstacle, stakes. If you cannot write one, that is a finding
  ("story question unclear"), not a writing exercise.
- **Synopsis:** events in order, present tense, with scene ids. Accuracy is checkable against the script
  `[AR; 02A C1.15]`; never smooth over a gap in the text: write "[unclear in text: why she returns, SC-17]".
- **Tone and genre:** quote the register rule if canon has one; otherwise describe and flag the absence.
- **Strengths first**, then problems ordered by priority, each with scene ids.
- Readers are biased toward conventional structure `[HY; 02A C1.15]`. State the declared form before judging
  structure.

## Recommendation without approval
Coverage ends with a recommendation and a confidence level (`develop / revise / not yet` plus why). It is never an
approval. Draft acceptance belongs to the owner or the commissioning human `[VP; S-PR1-14] [AR; fcc-authority]`.

## Story/series bible
The bible holds the story facts every episode and department must agree on: characters (age, history, relationships,
what they know), world rules, timeline, prior events, running threads and their state. Series bible decisions are the
showrunner's (here: the owner's); bible maintenance can be AI-assisted `[VP; S-PR1-32] [AR; 03 §4.1]`. Long-running
serials fail on continuity contradictions over long runs `[PK; 02A C1.11]`.

Per fact: `{id, fact, subjects, established_in (episode/scene/version), date, status, supersedes}`.

## Story facts and continuity across episodes
- Physical continuity (who is in the room, prop states, positions) is fcc-script-supervision's ledger. Story
  continuity (who knows what by when, relationships, ages, dates, the state of each thread) is this skill's.
- Build a **knowledge timeline** per character: what they learn, in which scene, from whom. A reaction that contradicts
  it (surprise at known news, a reference to an event they missed) is a story-fact defect, and it is cheap to catch
  before generation.
- Threads: open (with the scene that opened it), progressed, closed. An open thread at season end is either declared
  (cliffhanger) or a note.

## Bible deltas (`assets/templates/bible-delta.yaml`)
- `new`: a fact the draft establishes that the bible lacks.
- `changed`: the draft states a fact differently from the bible.
- `contradiction`: the draft conflicts with the bible and it is unclear which should win.
- `retire`: a fact no longer true (superseded by a dated decision).

Every delta has evidence (draft id + scene + quote) and the episodes it affects, and its status is always `proposed`.
The owner applies it. Between two dated bible entries at the same rank, the newest wins (R-A1) and the older goes to
history. Between the bible (canon, rank 2) and a locked screenplay (rank 3) the dates do not decide: escalate with
both texts (fcc-authority conflicts table).

## Script-to-canon diff
Before breakdown, the draft's approval status is explicit and a diff runs between the script and canon
`[P1:15 RQ-31; P1:EXP OS-19; CK-40.D1]`. Split the work:
- story facts (names, ages, relationships, knowledge, timeline) → this skill (bible deltas and notes);
- world and physical facts (wall finish, fixtures, prohibited effects, set dressing) → fcc-production-design and
  fcc-script-supervision, listed here as information with the line quoted.
The diff output is a list of `{script quote, scene, canon id, canon text, kind}`. It is a proposal, never a canon edit.

## Research briefs (`assets/templates/research-brief.md`)
A researcher ensures stories reflect accurate research on source material and setting; the method is brief →
sources → dated records → brief document; unsourced claims are the typical mistake `[VP; S-PR1-21:SE] [PK; 02A C1.16]`.
- Start from the story need: which scene, which decision depends on the fact.
- Each fact: claim, source id, access status (INSPECTED / SNIPPET / IDENTIFIED), date, confidence.
- AI search and summary are a high fit, with hallucination risk; primary-source judgement stays human
  `[AI; 02A C1.16]`. Cultural authenticity is judged by experts from the community; an AI may raise questions but
  cannot sign off `CK-40.J1`.
- Dramatic licence vs accuracy is a conflict for the owner: record both, decide nothing.

## Checks
- Coverage: every synopsis sentence cites a scene; the logline exists or its absence is a finding; the declared form
  is stated before any structure judgement.
- Bible delta: `scripts/check_notes.py` BD-01…BD-06 (status proposed, evidence present, current text matches the bible,
  no duplicate facts, contradiction routed to a question).
- Research brief: no fact without a source and access status; open expert questions listed.
