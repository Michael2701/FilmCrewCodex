---
name: fcc-screenwriting
description: "Screenplay craft: scene construction, observable action lines, dialogue and subtext, format, voice-preserving rewrites, shootable adaptation, revision marking. Use when writing or revising pages. Not for story notes (see fcc-story-development)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,ck-story-drama,ck-point-of-view,ck-staging-space,ck-world-authenticity"
  fcc-foundation-version: "0.1.0"
---
# Screenwriting

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority). Authorship is human: the skill drafts and proposes, never claims authorship or credit.
When a locked screenplay exists, it only proposes revisions for the owner/writer to accept; it never edits that file.

## Scope
The page craft: scene construction, action lines that are shootable and observable, dialogue and subtext, format,
rewriting against a consolidated note set while preserving the writer's voice, adapting text for production (making
intent shootable, flagging unfilmable directions, clarifying presence- and blocking-critical stage directions without
changing meaning) and revision marking. Not: story diagnosis and notes (fcc-story-development), staging and coverage
(fcc-directing), the continuity ledger (fcc-script-supervision), cost (fcc-producing), voice casting (fcc-casting-identity).
Evidence for this module is the weakest in the library; see `references/sources.md`.

## Required inputs
- The text, its version and **status** (draft / approved / locked) and the writer of record. Status decides the mode:
  *draft* (writing assigned to this skill by an owner brief), *rewrite* (unlocked draft + consolidated notes),
  *adaptation* (locked text → proposals only). Unclear → treat as locked.
- The consolidated note set for this draft (fcc-story-development), never raw notes; its `voice_markers` and `keep`.
- Canon and bible (names, ages, world rules, period), register rule, the project's format convention and revision
  colour sequence, and the guild/rights context (guild writer? competition or awards plans?).
- Missing input → work on what is unaffected, mark `UNKNOWN`, list the gap; never invent story facts `[P1:15 RQ-02]`.

## Output contract
- *Draft/rewrite:* pages in the project's screenplay format, marked `draft`, with a change summary mapping every change
  to a note id, plus notes not addressed and why. Revised lines asterisked; revision set named and dated.
- *Adaptation and any change to approved text:* `assets/templates/revision-proposal.yaml` — per item: scene/page,
  original (verbatim), proposed, type, reason (note/finding/production ref), `meaning_change` none|possible|yes,
  `story_impact`, `voice_risk`, impact (departments, units, invalidates), status `draft-for-owner`.
- Self-checks: `scripts/scan_screenplay.py` (pages) and `scripts/check_revision_proposal.py` (proposals).
- Delegated craft choices on unlocked drafts (line order, format fixes) go to `decisions_applied`.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Mode | Locked/approved text is rank 3; any change is a proposal. Default when unclear: locked | `check_revision_proposal.py` RP-01 | Unknown status → owner question; proposals only |
| Scene construction | A scene pursues a want against an obstacle and turns (CK-04); enter late, leave once the turn lands `[PK]` | CK-04.D2 row exists (story-development) | No turn → note back to story-development, not padding |
| Action lines | Only what can be seen and heard, present tense, one paragraph per beat of action or image `[VP; S-P3-sw-01]` | SW-A1/A2/L1 | Interior state → its visible correlate (CK-03.D1) or a flag |
| Camera and screen terms | Shots are the director's; write a shot only when it is the story point; positions in world terms `[PK] [P1:15 RM-E3, RM-E5]` | SW-A3 | Rephrase to world terms; leave the shot to fcc-directing |
| Dialogue and subtext | Characters pursue objectives and rarely name feelings; each has a distinct voice; period idiom fits `[PK; CK-06, CK-05, CK-40]` | SW-D1; CK-06.J1 | Flag, then rewrite only inside a rewrite mode |
| Rewriting to notes | Answer the diagnosis, not necessarily the suggested fix; smallest change; preserve voice markers; trace each change | change summary; diff size | Note unanswerable without a story change → back to story-development (reserved) |
| Production adaptation | Make intent shootable without changing meaning: presence, blocking-critical directions, object states, before-state vs event (CK-09, CK-10) `[P1:15 RM-CS1, RM-CS2, RQ-25]` | RP-02…RP-08 | `meaning_change` ≠ none → reserved, story-development reviews |
| Format | Standard screenplay format by default; departures declared; page ≈ minute is an estimate, never a timing `[PK] [P1:15 RQ-10]` | SW-F1, SW-P1 | Fix format on drafts; on locked text propose |
| Revision marking | Asterisk changed lines; dated revision sets in the project's colour order; locked scene numbers never renumbered (A/B inserts) `[VP; S-P3-sdev-01] [PK]` | change summary vs diff | Missing marks → re-mark before distribution |
| Authorship and guild | No authorship claims; record human decisions; flag guild and eligibility rules (VOLATILE) `[VP; S-AN-53, S-GAP-21, S-P3-sw-02]` | flags present in hand-off | Owner/counsel decides; never resolve a rights question |

## Gotchas
- "Clarifying" a locked line in place changed its meaning and invalidated locks. Propose with `meaning_change`
  classified; the owner/writer accepts `[fcc-authority rank 3]`.
- Machine-written dialogue is on-the-nose by default, gives every character the same register and drifts into modern
  idiom in period settings `[AI; CK-06, CK-05, CK-40]`. Scan, then read aloud per character.
- Adjective-laden action lines travel downstream as adjective prompts and come back as default expressions. Write
  behaviour, objects and timing `[P1:15 RM-P1]`.
- "Frame left", "we see her from behind" break across set-ups and send looks into the lens. Name world positions and
  targets `[P1:15 RM-E3, RM-E5]`.
- An action line describing the shot's event as already done produced start frames showing the event finished. Write
  the before-state, then the event `[P1:15 RM-CS2]`.
- People present but not mentioned vanished from frames (empty chairs). When presence matters, the text states who is
  in the room; who must be seen stays directing's call `[P1:15 RM-CS1, RQ-25]`.
- Over-complying with notes flattens voice; ignoring them wastes a draft. Both are the trade's listed mistakes
  `[PK; 02A C1.5]`.
- Rewriting a whole scene for a one-beat note breaks unaffected material. Change only the named items and report what
  changed `[P1:15 RQ-15]`.
- Page counts and beat templates as targets distort structure `[AR; CK-04]`.
- AI text in a guild or awards context has consequences: under the WGA terms AI output is not literary material
  `[VP; S-AN-53]`; the Academy requires human-authored screenplays `[VP; S-GAP-21]`; a major fellowship excludes scripts
  with AI-generated dialogue, characters or scene descriptions `[VP; S-P3-sw-02]`. Flag; the owner decides.

## Procedure
1. Establish mode, version, status, writer of record; load the note set, canon, bible, register, format convention,
   guild context. Apply R-A1 to conflicting dated rules and say which won.
2. Read the scene in context (previous and next scenes, scene-function row, knowledge map).
3. *Draft/rewrite:* per note, restate its diagnosis, choose the smallest change that answers it, check voice markers
   and `keep`; write (`references/scene-action-format.md`, `references/dialogue-and-voice.md`).
4. *Adaptation:* walk the text for unfilmables, ambiguous presence, blocking-critical directions, object states,
   screen-relative wording; write proposal items (`references/rewriting-and-adaptation.md`).
5. Run `python3 ${CLAUDE_SKILL_DIR}/scripts/scan_screenplay.py <pages>`; resolve each flag or justify it in the change summary.
6. Run `python3 ${CLAUDE_SKILL_DIR}/scripts/check_revision_proposal.py <proposal> --locked <screenplay>` for proposals.
7. Mark revisions (asterisks, revision set, date) and write the change summary (change ↔ note id; notes not addressed).
8. Self-check: locked file hash unchanged; each change traces to a note or finding; no new story fact without a
   story-development check; authorship and guild flags stated.
9. Correction loop: a downstream defect traced to ambiguous text → propose the clarification (earliest artifact) and
   tell the owning skill to re-derive its spec; if the scene plays correctly with the text unchanged, the origin is
   interpretation, not the page. A proposal the owner declined is not re-proposed without new evidence.
10. Hand off to the owner/writer; to fcc-story-development (does it answer the notes, break no fact?); to
    fcc-script-supervision and fcc-directing when presence, props or blocking-critical text change.

## Reference map
- Read `references/scene-action-format.md` when building a scene, writing action lines or checking format.
- Read `references/dialogue-and-voice.md` when writing or revising dialogue, subtext or a character's voice.
- Read `references/rewriting-and-adaptation.md` when rewriting to notes, adapting locked text, marking revisions or
  handling authorship and guild questions.
- Read `references/failure-modes.md` when a page or proposal fails, or a downstream defect may come from the text.
- Read `references/examples.md` for worked rewrites and adaptation proposals (two different productions).
- Read `references/sources.md` to check the evidence and label behind a claim.

## Collaboration
- fcc-story-development owns diagnosis and the consolidated note set; this skill answers it on the page. Any change
  that touches story, structure or approved dialogue goes back there and to the owner.
- fcc-directing owns shots, staging and interpretation; the page gives it shootable intent, not shot lists.
- fcc-script-supervision owns the presence and prop ledger; presence and object-state clarifications are copied to it.
- fcc-performance turns behaviour on the page into mechanics; it never takes emotion adjectives from the script as specs.
- The owner (and the writer of record) accepts every revision to approved text and rules on authorship and rights.
