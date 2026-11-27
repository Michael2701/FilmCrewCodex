# Worked examples

**Contents:** 1 Generated dialogue scene in a small-apartment drama (evidence case, generic wording) · 2 Bookshop
scene, coverage plan before generation (fictional) · 3 Period courtroom drama, re-cut with minimal diff (fictional) ·
4 Animated short, animatic as the edit (fictional)

## 1. Small-apartment drama, two-person emotional hinge (evidence case)
**Situation.** A kitchen scene of a contemporary drama; the emotional hinge is a question and a short answer between
an adult kneeling by a bed and an adult standing. Set-ups had been solved one at a time.
**What the editor's pre-generation review found** (all from the record): a near-duplicate pair of set-ups 3° apart at
similar size (`[P1:15 RM-ED1]`); the ending repeating an earlier set-up 6 s later (`[P1:15 RM-ED2]`); a two-face
off-screen gaze that had failed 8 of 8 (`[P1:15 RM-E4]`); four plans shorter than their lines (`[P1:15 RM-D2]`).
**Decisions (delegated editing, recorded in `decisions_applied`).**
- Drop the near-duplicate; the second angle becomes a reaction with a clear size change.
- Merge the repeated ending into one held two-shot of 8.28 s — the director's call on the editor's note.
- Plan the two-face gaze as singles from the start (alternate becomes primary); each single was accepted at the first
  attempt `[P1:EXP EXP-06-08]`.
- Durations rebuilt from recorded takes + reaction space; generation length + handles.
**In the cut.** Lines landed up to 1.9 s late; clips were entered 0.5–1.9 s in to put the take on the lips
`[P1:15 RM-ED4]`. A later sync fix moved a neighbouring line on a 0.17 correlation; the fix was reverted and the
change report introduced `[P1:15 RM-ED5]`.
**Findings written.** `F1 | SC/B4 004.8 | two faces + off-screen gaze: 0/8 | CV-D5 (RQ-11) | origin=model-limitation |
fix=re-cover as singles 8A/8B` · `F1 | SC/B2 S03 | planned 3.8 s < take 3.87 s + space 1.0 s | CV-D4 | origin=editing |
fix=plan 4.9 s`.

## 2. "The Wet Atlas" — bookshop, winter 1950s (fictional, generated production)
**Brief.** A customer enters out of the rain, asks for an atlas, the shopkeeper finds it; an assistant offers another
copy from the back room. Beats B1 (arrival, refuge), B2 (handoff, decision to stay). The plan is the template
`assets/templates/coverage_plan.yaml`.
**Editor's choices.** Master 1A for the door and counter (the entrance is position-dependent, CK-10); reaction 1B on
the shopkeeper's recognition with an L cut under L01's tail; the handoff 2A is high-risk (two-person object
interaction) so 2C (the customer's single) is planned as alternate and also carries her reaction to the off-screen
offer; insert 2B for the title — the action cut 2A→2B needs 0.6 s overlap.
**Checker.** `check_coverage.py` → PASS with two F4: L03's duration is an estimate; re-derive from a temp read before
generation. **Not proven:** that 2A frames both hands, that the eyeline to the back-room door works across 2C, that
the scene cuts — the animatic decides.

## 3. "Verdict at Assizes" — 1890s courtroom drama, 35 mm, live action (fictional)
**Situation.** Fine cut v6; the director's note N-31: "Hold on the widow after the verdict; it's rushed."
**Minimal diff.** Only event V1:44 (widow's reaction) changes: out point +1.10 s; the bailiff's line (A1:45) is now an
L cut 0.6 s over her face. Nothing else is re-picked or re-synced; the unchanged diff of 212 events is identical.
**Change report.** Requested: V1:44 trimmed (out_s 12.30 → 13.40), A1:45 split (l). Unrequested: none. Downstream:
music hit M-7 moves 1.10 s (fcc-music), room-tone cue C-44 extends (fcc-sound), grade unaffected, captions retimed for
L45. **What was refused:** a producer suggestion to speed the judge's line to recover the second — dialogue stays at
speed 1; the second came from trimming the gallery cutaway two events earlier (a separate, recorded change).

## 4. "Lanterns for Moth" — 7-minute stop-motion-styled animated short (fictional)
**Method.** The edit comes first: a radio play of the dialogue, then a storyboard animatic cut to it, then shots are
produced against the animatic's timing, as animation editors work `[VP; S-P3-edit-03]`. The coverage plan has one
set-up per shot with handles of 4 frames at head and tail on dialogue shots and a 5 % production margin.
**Finding during the animatic review.** Scene 3's chase reverses screen direction between shots 3.4 and 3.5 (moth
flies right, then enters from the right) — F1 against CK-16.D2 in the plan, corrected in the board before any shot is
animated; cost: one board redraw instead of a re-animated shot.
**Sequence note.** The editor slows scene 5 below what feels natural on boards, because finished animation reads
faster `[VP; S-P3-edit-03]` — a calibration of this production, recorded in the plan, not a rule.
