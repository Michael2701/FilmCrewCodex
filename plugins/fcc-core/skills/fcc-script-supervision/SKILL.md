---
name: fcc-script-supervision
description: Script supervision and continuity for film scenes, including AI-generated shots. Use when tracking who is present vs in frame, prop and wardrobe states, eyelines, screen direction or line coverage. Not for cutting decisions (see fcc-editing).
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,ck-continuity-state,ck-continuity-spatial,ck-editing-construction,ck-perception-attention"
  fcc-foundation-version: "0.1.0"
---
# Script supervision and continuity

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority). This discipline **records, verifies and flags**: it never silently resolves a
contradiction and never fills missing directing with plausible content.

## Scope
Continuity breakdown by story day; the scene-state ledger (presence, positions, props and hands, looks, practicals,
doors, time of day) before and after every shot; eyelines and screen direction per shot; dialogue completeness and the
lined-script equivalent, including instrument departures (scripted vs planned vs executed shot type per beat);
continuity reports; generative continuity analysis of frames and clips (identity swaps, object permanence, state
teleports, extra/missing people, prop resets). Not: choosing the cut (fcc-editing), blocking and
camera design (fcc-directing, fcc-cinematography), reference packs (fcc-consistency-references), verdicts on whole
packets (fcc-review).

## Required inputs
- Locked screenplay with version and hash (breakdown only from a locked script; otherwise produce a draft marked so).
- Canon: characters, looks per story day, sets with openings, recurring props with references.
- Approved decisions and declared departures (dated); the previous scene's ledger `exit_state`.
- Per shot: blocking marks, camera spec, `camera.verify` output (who is inside the field), previs/frames/clips.
Missing input → produce what you can, mark the field UNKNOWN, list the gap in `open_questions`; never guess a mark.

## Output contract
- `assets/templates/continuity_breakdown.yaml` — story days, scenes, looks, props, carry-in states, canon diffs.
- `assets/templates/continuity_ledger.yaml` — schema `continuity_ledger` (shared): scene, item catalogue, per-shot
  `state_in`/`state_out`, `changes` (cause + `required_action`), `visibility` (separate from presence), eyelines,
  movement (L>R/R>L, exit/entry), evidence, `exit_state`. Units metres/degrees/seconds; `frame_of_reference` stated.
- `assets/templates/continuity_report.md` — lined script, findings, generative continuity, cut pairs, handoff.
- `scripts/check_ledger.py` — deterministic checks SS-D0…D9; `--lined` prints the lined script.

## Core decisions
| Decision | Default and why | Evaluate | If it fails |
|---|---|---|---|
| Where state comes from | The screenplay's actions and lines, never set dressing or a prompt; set config is checked against the ledger `[P1:15 RM-CS4, RQ-07]` | SS-D2 cause ids; CK-22.D1 | Fix the ledger; set dressing follows it |
| Presence vs visibility | Two records: `present` (in the space) and `visibility.seen` (must be in frame); off-screen people are implied or heard, not forced into frame `[P1:15 RQ-25; P1:EXP OS-05]` | SS-D3 | Add to `seen`, name the occluder, or route to camera/blocking |
| Start state | `state_in` is the moment *before* the shot's event; the event is a declared change `[P1:15 RM-CS2]` | SS-D2 | Correct state_in; tell generation planning |
| Hands and props | Holder + hand + state per item per shot; hero/story props carry one approved, scaled reference `[P1:15 RM-O1, RM-CS3, RM-H4]` | SS-D4, SS-D9 | Ledger fix or reference request |
| Eyelines and direction | Record per shot in world ids (target) and screen terms (L/R, L>R) only as measured results; check cut pairs `[P1:15 RM-E1–E3, RM-E6]` | SS-D6/D7; CK-18.D1, CK-16.D1 via `continuity.check_cuts` | Route to camera spec; declared departures are information |
| Instrument departures | Per beat: scripted vs planned vs executed instrument (size measured, people counted, move seen); a lost CU/insert/two-shot/move on a turn beat without a substitute or acceptance is F3 `[RETRO-2 R5]` | Departure table in the report | Back to fcc-directing as a beat problem; never closed as a per-shot fix |
| Dialogue coverage | Every line covered; speaker on screen in ≥ 1 set-up unless O.S.; a listener reaction exists | SS-D5; CK-25.D1, CK-26.E1 | Flag to editing/directing (F4 unless the line is missing) |
| Handoff | Scene `exit_state` = last `state_out`; next scene starts from it `[P1:15 RM-CS6]` | SS-D1 | Derive exit_state; question if the script is silent |
| Generated media | Whole frames over the used interval, against the ledger; rank by salience; metrics flag, people accept `[P1:15 RQ-27, RM-G6]` | CK-22.M1/E1/J1 | Route by origin (references below) |
| Contradictions | Dated binding rules: newest wins, say which; same/no date or different rank → question, stop the dependent step | fcc-authority R-A1 | `open_questions` entry with both texts |

Decisions you make inside delegation (record in `decisions_applied`): story-day boundaries with stated basis, item
salience, accepting a non-salient mismatch for a better take *only* when an approved decision allows it.

## Gotchas
- Merging presence and visibility either drops seated people from frames that show their chair, or forces every
  present person into frame and creates crowded generations `[P1:15 RM-CS1, OS-05]`.
- Screen words ("front left burner", "looks right of frame") change meaning per set-up and drive lens gaze; name world
  ids `[P1:15 RM-E3, RM-E5]`.
- A frame described by its content shows the event already done; describe the first moment `[P1:15 RM-CS2]`.
- Generated shots share no timeline: food, drink, cigarettes, wet hair and burners reset between independently
  generated shots — continuous-state actions need explicit per-shot states `[VP; S-P3-ss-02] [AI; 06 §1.17]`.
- An unscripted attention or hazard prop (a lit match, a weapon) is an F1 against the script, not a style note
  `[P1:15 RM-O3]`.
- Face-only identity checks pass two different people; check age, build, costume and face on the whole frame
  `[P1:15 RQ-27, OS-07]`.
- Reviewing crops hides scale, grounding and edge defects that whole-frame review sees `[P1:15 RQ-22]`.
- Uniform pixel strictness wastes budget: viewers miss most non-salient changes; rank by attention and story
  `[CK-22; S-CK-01]`.
- A checker you wrote against markup you wrote certifies itself; independent review re-extracts from the script
  `[P1:15 RM-PR1]`.

## Procedure
1. **Breakdown.** From the locked script, build story days, scenes, looks, props, carry-in states; run a script-to-canon
   diff and record each difference as resolved-by-date or a question (`references/ledger-method.md`).
2. **Ledger.** Per scene: catalogue items; write `entry_state` from the previous `exit_state`; for each shot in story
   order write `covers`, `state_in`, the declared `changes` (cause + required action), `state_out`, `visibility`
   (from `camera.verify`), eyelines and movement.
3. **Check.** `python3 -I ${CLAUDE_SKILL_DIR}/scripts/check_ledger.py <ledger> --lined`; fix ledger-internal findings yourself; route the
   rest by origin (step 6). Run `continuity.check_cuts` on cut pairs where bound; otherwise mark `.D` checks UNKNOWN.
4. **Hand forward.** Give generation planning each unit's start/end states and presence lists; give editing the lined
   script and coverage gaps; give consistency-references the hero/story items lacking references.
5. **Review media.** For frames/clips: whole frame, full resolution, used interval; compare with the ledger; classify
   with `references/generative-continuity.md`; fill the instrument-departure table
   (`references/lined-script-and-coverage.md` §7); write the continuity report.
6. **Correct.** Diagnose the earliest defective artifact (fcc-correction-loop): ledger error → fix ledger, bump
   version, dependents to `needs-recheck`; plan error → change request to its owner; spec omission → generation
   planning; stochastic artefact → regeneration within the retry policy. Revalidate with the same check.
7. **Self-check, then hand off:** VERDICT PASS or every finding routed; `exit_state` written; questions listed with
   both texts; report filed with the inputs' hashes.

## Reference map
- Read `references/ledger-method.md` when building the breakdown or a ledger, or deciding story days and states.
- Read `references/lined-script-and-coverage.md` when checking dialogue completeness, writing editor notes or
  comparing scripted, planned and executed instruments per beat.
- Read `references/eyelines-and-direction.md` when recording looks, movement or checking cut pairs.
- Read `references/generative-continuity.md` when reviewing generated frames or clips.
- Read `references/failure-modes.md` when a continuity defect needs diagnosis and correction.
- Read `references/examples.md` for worked ledgers (a period drama and a generated dialogue scene).
- Read `references/sources.md` for evidence behind each rule.
- Foundation: `references/foundation/ck-continuity-state.md` (CK-20…24), `references/foundation/ck-continuity-spatial.md`
  (CK-16…19), `references/foundation/fcc-findings.md`, `references/foundation/fcc-correction-loop.md`.

## Collaboration
- **fcc-directing** owns beats and blocking intent; you flag when the script or plan is silent or contradictory.
- **fcc-cinematography / previs** own camera specs and `camera.verify`; you consume who is in the field.
- **fcc-generation-planning** consumes `state_in`/`state_out`, presence and visibility per unit; it never edits the ledger.
- **fcc-consistency-references** supplies approved references for hero/story items and looks.
- **fcc-editing** consumes the lined script and coverage gaps; it decides what the cut needs.
- **fcc-review** re-extracts independently; its findings on continuity cite your check ids.
