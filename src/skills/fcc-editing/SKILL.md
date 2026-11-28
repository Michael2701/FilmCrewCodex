---
name: fcc-editing
description: "Picture editing: plans coverage and cuttability before generation, selects and builds performances into scenes, judges rhythm and the sequence, controls cut versions. Use when cutting or planning coverage. Not for staging intent (see fcc-directing)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,fcc-production-economics,ck-editing-construction,ck-editing-time,ck-continuity-state,ck-continuity-spatial,ck-perception-attention,ck-staging-space"
  fcc-foundation-version: "0.1.0"
---
# Picture editing

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority). Picture lock, scripted order and dialogue are reserved.

## Scope
Editing requirements **before** generation (coverage plan per beat, handles, alternates, reaction space, animatic
cuttability review); selection of takes and intervals; construction (cut motivation, match on action, reactions,
inserts, cutaways, ellipsis, J/L cuts, screen direction and geography across cuts); rhythm and emotional pacing;
sequence evaluation; change control between versions; turnover and conform. Not: staging intent and the coverage
family (fcc-directing), ledger and cut-pair geometry (fcc-script-supervision), camera specs (fcc-cinematography),
sound design and mix (fcc-sound), grade (fcc-color), technical QC (fcc-technical-qc).

## Required inputs
- Locked scene text with line ids; scene package (beats, what the audience must understand and feel, §7a coverage
  family and set-ups); approved decisions with dates; delegation (scope, budget, reserved items).
- Timing evidence: recorded or temp reads, previs walk times. Camera specs with computed sizes; eyeline and screen
  direction map; capability cards that rate set-up risk.
- For cutting: accepted assets by id and hash (`asset.inspect`), measured onsets, the previous EDL and its notes.
- Missing input → produce what you can, mark the field `UNKNOWN` (durations, handles), list the gap in
  `open_questions`; never invent a line, a duration or a take.

## Output contract
- `assets/templates/coverage_plan.yaml` (schema `coverage_plan`): per beat lines (duration + evidence), set-ups
  (`purpose` = the coverage role master/single/reaction/insert/cutaway/pov/two-shot/over; the shot's dramatic
  purpose is the shot record's, owned by fcc-directing), size, subject by world id, covers_lines, reacts_to,
  handles_s per end, planned_duration_s, source_length_s, risk, alternate, status), reaction_needed, cut_motivation.
  Units: seconds.
- `assets/templates/edl.yaml` (schema `edl`): events with asset_id, sha256, in_s, out_s, track, transition, speed,
  lines, reason; `version`, `changes_from_previous`.
- `assets/templates/sequence-review.md` per animatic or cut; `assets/templates/change-report.md` per new version;
  `assets/templates/turnover-checklist.md` per turnover. Scene package §7b (cut plan) is written here.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Cut pattern first | Design how the beat will cut before listing set-ups; shots solved one by one give jump cuts and repetition `[P1:15 RM-ED1, RM-ED2]` | Plan per beat has cuts with motivation (CV-D6) | Redesign the beat's pattern with fcc-directing |
| Coverage completeness | Every line has a usable angle; impact lines have a reaction; the scene has an insert or cutaway (CK-25.D1, CK-26) | `scripts/check_coverage.py` CV-D1/D2/D7 | Add or re-cover a set-up; withheld reaction → declared departure |
| Timing and air | Duration ≥ lines + reaction space, from recorded takes; generation length = plan + head + tail handles (CK-25.D2) `[P1:15 RQ-10, RM-ED4]` | CV-D3/D4 | Lengthen the plan; never speed up dialogue to fit |
| Risky set-ups | A set-up the method is known to fail gets a cuttable alternate up front; re-cover, don't retry `[P1:15 RQ-11, RM-E4]` | CV-D5 | Promote the alternate; record the limit as T4, not craft |
| Selection | Choose the take for the beat's intention, the interval by measured onsets, not plan timing `[P1:15 RM-ED4]` | Reason per event in the EDL | Another interval → take → set-up → (paid) new unit |
| Cut motivation | Cut on an attention event: action, look, line, sound, reaction (CK-01, CK-21) | CK-21.D1 overlap; CK-01.E1 at speed | Move the cut point; split edit; insert |
| Geography and direction | Viewer knows where people are at position-dependent beats; direction and axis hold unless declared (CK-10.E1, CK-16, CK-17) `[P1:15 RM-C7, RM-E2]` | Sequence review | Re-order or wider view; else coverage + lens with fcc-cinematography |
| Rhythm and pacing | Rhythm serves the scene; shot-length stats are descriptions, never targets; Rule of Six orders trade-offs, its numbers are not literal (CK-29, CK-30) `[VP; S-CK-30]` | CK-29.D1 (no pass/fail), CK-29.E1, CK-30.E1 | Trims, holds, split edits; look upstream for "referred pain" |
| Sequence, not shots | A collection of good shots is not a scene; judge at speed with sound `[P1:EXP EXP-05-04]` | Sequence review VERDICT; E-class only here | Route each note to the earliest artifact |
| Change control | A fix changes only named items; every version lists what changed; low-confidence items stay put `[P1:15 RQ-15, RM-ED5]` | Unchanged diff = identical; change report | Revert collateral changes |

## Gotchas
- Plans "with no air" (a 3.87 s take in a 3.8 s plan) make scenes uncuttable; derive durations from takes
  `[P1:15 RM-D2]`.
- Generated lines started up to 1.9 s late; without handles the take cannot be put on the lips `[P1:15 RM-ED4]`.
- Retrying a two-face off-screen gaze failed 8 of 8; singles worked first time — plan the alternate `[P1:15 RM-E4]`.
- Long-lens singles chosen for face size lost the room for 4.5 s; check geography in the sequence `[P1:15 RM-C7]`.
- A one-line sync fix moved another line on a weak correlation; unasked changes destroy trust `[P1:15 RM-ED5]`.
- Variety is not a motivation; an overhead angle "to differ" was rejected `[P1:15 RM-C6]`. Repetition needs a reason
  too: a repeated set-up in the plan names its purpose (return, echo, anchor) or changes (fcc-directing §1a) `[RETRO-2 R8]`.
- The 30° and size heuristics flag, never reject; deliberate exceptions are legitimate (CK-20.D1) `[P1:15 §8]`.
- Speeding up speech changes the performance; the reference production made "never time-stretch speech" binding policy `[P1:15 §8]`.
- Sound cues timed to one take went silently wrong after a re-pick; list what each change invalidates `[P1:15 RM-S4]`.
- Generators default to fixed clip lengths; do not let the default decide the rhythm (CK-29.D3).
- A metric or validator PASS is not a cut that works; E-class questions need the cut (fcc-findings).
- "Locked" is the owner's acceptance; the skill mirrors it, never declares it (fcc-authority R-A4).

## Procedure
1. **Read** the scene package, locked text, decisions (R-A1 winner noted), timing evidence, capability cards.
2. **Plan coverage** (`references/coverage-and-cuttability.md`): cut pattern per beat → lines with durations → set-ups
   with purpose, handles, risk, alternate → reactions → cut motivations. Run
   `python3 -I ${CLAUDE_SKILL_DIR}/scripts/check_coverage.py <plan>`; fix every F1/UNKNOWN; record delegated choices in
   `decisions_applied`.
3. **Animatic review** before spend: cut previs to the plan's timing with lines (`render.animatic`), review with
   `sequence-review.md`; route findings (missing set-up → plan; eyeline → camera/eyeline map; duration → timing).
4. **Hand off** the plan for independent review and lock with the scene package (§7b filled).
5. **Cut** (`references/cutting-the-scene.md`): watch all material at speed; select by beat; assemble; refine cut
   points, reactions, split edits, air; write the EDL with a reason per event (`edit.assemble`, `edit.render`).
6. **Evaluate the sequence** at speed with sound; findings in fcc-findings format with origin and fix.
7. **Correct** with the cheapest fix that addresses the origin: interval → take → order/trim → split edit → existing
   insert → planned alternate → new set-up (coverage plan change; paid only via shot generation). Change one thing,
   re-render, re-review the changed cuts and their neighbours; never repeat a tried change.
8. **Version** (`references/change-control-and-turnover.md`): `changes_from_previous`, unchanged diff, change report,
   downstream `invalidates`; turnover checklist when handing to sound, colour, VFX, captions.
9. **Self-check**: plan PASS; every EDL event hashed and accepted; dialogue at speed 1; change report complete;
   sequence review VERDICT stated with what it does not prove. Request owner acceptance; never declare lock.

## Reference map
- Read `references/coverage-and-cuttability.md` when writing or reviewing a coverage plan or an animatic before
  generation (purposes, durations, handles, alternates, cut motivation, AI-native coverage).
- Read `references/cutting-the-scene.md` when selecting takes, building or judging a cut (match on action, reactions,
  inserts, ellipsis, J/L cuts, geography, rhythm, pacing, Rule of Six, sequence evaluation).
- Read `references/change-control-and-turnover.md` when making a new version, reporting what changed, locking,
  turning over or conforming.
- Read `references/failure-modes.md` when a scene does not work and you must find why.
- Read `references/examples.md` for worked plans and re-cuts (generated drama, period live action, animation).
- Read `references/sources.md` for the evidence and label behind a claim.

## Collaboration
- **fcc-directing** chooses the coverage family and owns staging intent; editing owns the coverage plan file, the cut
  plan (§7b) and cut motivation. Disagreements inside delegation are decided by directing, both positions recorded.
- **fcc-script-supervision** owns the ledger, eyeline map and cut-pair checks; editing confirms them in the cut.
- **fcc-cinematography** owns sizes and lenses; geography findings that need a lens change go there.
- **fcc-performance** owns reaction stimuli and mechanics; **fcc-generation-planning** owns risk classes and units.
- **fcc-sound / fcc-dialogue-voice / fcc-music** receive turnovers bound to an EDL version; **fcc-color** grades per
  event; **fcc-technical-qc** verifies renders; **fcc-review** gives the independent sequence review.
