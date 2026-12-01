# Lined script, dialogue completeness and continuity reports

**Contents:** 1 The lined script and its generated equivalent · 2 Dialogue completeness · 3 Who is on screen for a line ·
4 Notes for the editor · 5 Continuity reports by stage · 6 Script changes · 7 Instrument departures

## 1. The lined script and its generated equivalent
On a shoot the supervisor draws a vertical line down the script page for each set-up, from where its coverage starts
to where it stops, labelled with the slate number; a straight line means the speaker is on camera, a wavy line means
the dialogue is spoken off screen in that set-up `[VP; S-P3-ss-03, S-P3-ss-01]`. Conventions for edge cases (out of
focus, partly blocked) vary by supervisor `[VP-s; S-P3-ss-04]`. The editor reads coverage at a glance:
if a character has only wavy lines in a scene, no set-up shows them speaking.

`[AI]` In FilmCrewCodex the lined script is a **view of the ledger**, not a separate document: `shots[].covers.lines`
says which set-up covers which lines and actions, `visibility.seen` says who is on screen. `check_ledger.py --lined`
prints the matrix (`|` straight line: speaker on screen; `~` wavy: covered, speaker not on screen; `.` not covered).
One canonical record avoids the drift between script, shot list and prompts that the reference production fixed by generating everything
from one record per plan `[P1:15 §7, RQ-01]`.

## 2. Dialogue completeness
- Every line is covered by at least one set-up (CK-25.D1). A missing line is F1 against the screenplay: the scene
  cannot be cut as written.
- Every action that changes state is covered (`covers.actions`).
- The supervisor's traditional duty "no dialogue overlooked" `[VP; S-PR1-21:SS]` includes changed lines: any spoken
  deviation from the locked text (generated or recorded audio) is a finding against rank 3 (approved dialogue), routed
  to the owner if it must stay — the agent never accepts a dialogue change itself (fcc-authority).
- Durations: a plan shorter than its line plus reaction space is an editing/generation finding (CK-25.D2,
  `[P1:15 RM-D2]`), reported here, decided by fcc-editing.

## 3. Who is on screen for a line
For each line, record per covering shot whether the speaker is seen, partial, heard only. Defaults:
- Speaker on screen in at least one set-up unless the line is O.S./V.O. or a decision keeps it off — otherwise F4: the
  editor has no on-screen option (the fcc-findings example: "Look at me." off screen in every set-up).
- A listener is seen in at least one covering set-up (a reaction is available, CK-26) — F4 if not.
- In generated dialogue shots, the face of a speaking person needs a usable size and a visible mouth; a speaker who
  faces away cannot be lip-synced. Record it; fcc-generation-planning and the dialogue skills decide the method.

## 4. Notes for the editor
The continuity report's handoff section (`assets/templates/continuity_report.md`) lists: which set-ups cover which lines
and actions, overlaps available for match cuts (CK-21.D1), accepted mismatches with their decision ids, exit/entry sides
of moving people and objects (CK-21.D2), measured action onsets where generated timing differs from plan
`[P1:15 RM-ED4]`. Traditional equivalents: the editor's daily log and shot detail log (slate, take, time, lens, shot
description, comments) `[VP; S-P3-ss-02]`.

## 5. Continuity reports by stage
| Stage | Inputs | Main checks |
|---|---|---|
| plan | screenplay, breakdown, ledger | SS-D0…D9, script-to-canon diff |
| previs | camera.verify, blocking.validate, previs stills | presence vs field (SS-D3), eyelines/direction on geometry (CK-16/17/18 .D), handoff sides |
| frames | approved start-frame candidates | before-state, presence, holders, looks, practicals; whole frame |
| clips | generated clips (used interval) | state changes happen as declared, no teleports or resets, identity over time |
| cut | assembled sequence | E-checks: does a mismatch show at the cut (CK-22.E1, CK-23.E1, CK-18.E1) |

A report records inputs with hashes, the script verdict, findings, generative-continuity table, cut pairs, departures
honoured, questions and the exit state. It never states acceptance.

## 6. Script changes
Traditionally the supervisor notes every change from the screenplay by actors or director and passes changes that
affect later days to the AD team `[VP; S-P3-ss-01]`. Here: record the deviation as a finding with the line id; a change
to approved dialogue is reserved to the owner; a change to action/business inside delegation is recorded by directing
in `decisions_applied` and the ledger is updated with a new version.

## 7. Instrument departures
The lined script also records *how* each beat is covered. Per beat, three columns side by side:
- **scripted**: the shot type the screenplay or cut list names (CU, ECU, insert, two-shot, wide, a move, who is seen);
- **planned**: the instrument in the scene package (§1a visual strategy, §10 shot index, the coverage plan);
- **executed**: what the picked frame or clip actually shows — the size measured (CK-12.D1), people counted, the move
  seen — never the plan's label.
A lost close-up or extreme close-up, insert, two-shot, wide, move or scripted person is an **instrument departure**.
Each one needs, in the record, either a declared substitute that still carries the beat's need (fcc-cinematography
`shot-design.md` §3) or a recorded acceptance by the directing role. A substitute inside the craft defaults needs no card; a
shot beyond the defaults cites its card id. A scripted person covered off screen stays in the ledger as present, not seen. A departure on a **turn beat** (a carrier's turning point) without a substitute or
acceptance is F3 and goes back to fcc-directing as a beat problem ("what now carries this beat?"), not as a local fix
of one shot. In one production 10 departures across two segments, including 4 of 6 scripted detail shots, were each
accepted unit by unit, and the cut lost its range of scale `[RETRO-2 C§2, R5]`.
This discipline owns the check (it records and flags); directing decides the replacement.
