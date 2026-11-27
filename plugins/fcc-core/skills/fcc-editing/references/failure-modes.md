# Failure modes of editing

**Contents:** Table (failure → signature → diagnosis → correction → evidence) · Diagnostic order

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Shots solved one by one | Near-identical set-ups a few degrees apart; jump-cut feel; eyelines both picture-right | No cut pattern before shot design; no cut-pair check | Coverage plan from the cut pattern; cut-pair checks in previs; angle/size flag needs justification | `[P1:15 RM-ED1, RM-E1]`, CK-20.D1 |
| Plans with no air | Line clipped; reaction crushed; owner keeps lengthening shots | Durations written before takes; reaction space not budgeted | Durations from recorded/temp takes + reaction space (CV-D4); re-plan, never speed up | `[P1:15 RM-D2, RQ-10]`, CK-25.D2 |
| No handles | Late-starting lines cannot be put on the lips; no room for a split edit or a dissolve | Generation length = planned duration | Generation length = planned + head + tail handles (CV-D3); choose interval by measured onsets | `[P1:15 RM-ED4]`, CK-21.D1 |
| Missing reaction | A key line lands on nobody; the beat does not register | Reaction not planned; listener never covered | Mark reaction_needed; plan reaction set-ups with real off-camera timing (CV-D2) | `[P1:15 RM-P3]`, CK-26 |
| Generic generated reaction | Nodding, smiling, over-expression; reaction before its stimulus | Reaction generated without its trigger | Another interval/take; then a reaction unit with named stimulus (fcc-performance) | `[P1:15 RM-P1, RM-P3]`, CK-26.M1 |
| Retrying an impossible set-up | Same two-face off-screen gaze fails again and again | Model limitation treated as stochastic | Re-cover with the planned alternate (singles) | `[P1:15 RM-E4, RQ-11]`, `[P1:EXP EXP-06-08]` |
| Repetition at sequence level | An ending repeats an earlier set-up seconds later | Ending not designed as a distinct image | Animatic review; merge or redesign (held two-shot) | `[P1:15 RM-ED2]`, CK-20.M1 |
| Geography lost | Run of long-lens singles; viewer does not know where people are | Lens chosen for face size; no re-establishing view | Re-order/insert a wider view; else coverage plan gains a geography set-up; lens with fcc-cinematography | `[P1:15 RM-C7]`, CK-10.E1 |
| Unmotivated variety | Overhead or odd angle "to differ" from neighbours | Solver or editor optimising variety | State a motivation or drop it | `[P1:15 RM-C6]`, `[P1:EXP EXP-05-05]` |
| Fix moves everything | After a one-line sync fix other lines move; owner asks what changed | Global re-alignment on uncertain measurement | Minimal diff; low-confidence items stay; change report every version | `[P1:15 RM-ED5, RQ-15, BM-12]` |
| Dialogue sped to fit | Pitch/rhythm of a line subtly wrong | Plan duration defended against the take | Restore speed 1; fix the plan or the cut pattern | `[P1:15 §8]` policy; `[PK]` |
| Sound silently off after a re-pick | Cues land on the wrong frames after a take change | Cues not bound to picture versions | `invalidates` list per change; cues bound to EDL version | `[P1:15 RM-S4]`, CK-38.D2 |
| Uniform rhythm | Every shot at the generator's default length | Default clip length decided the cut | Cut by content; report CK-29.D3 share; trim by onsets | CK-29 [AI] |
| Individually good shots, failed scene | Every shot passed review; owner rejects the sequence | Review only at shot level | Sequence review at speed with sound; E-class checks only in the cut | `[P1:EXP EXP-05-04]`, `[P1:15 §4.1]` |
| Shot-length template as a target | Cuts trimmed to hit an ASL number | Descriptive stats used as norms | Report stats with no pass/fail | CK-29 (descriptive) `[VP-s; S-CK-35]` |
| Rule of Six as a score | Cut "rated 74 %" | Heuristic read literally | Use the ordering to argue a trade-off; no numbers | `[VP; S-CK-30]` |
| Insert from nowhere | A prop appears in an insert with no source in the scene | Insert not tied to the ledger | Establish the prop or drop the insert | `[P1:15 RM-O5]`, CK-27 |
| Handoff across a cut implausible | Object exits right, enters left; or arrives impossibly fast | Exit/entry side and time not recorded | Record exit side, entry side, time; check in previs | `[P1:15 RM-E6, RM-O2]`, CK-21.D2 |
| Self-declared lock | Cut marked "locked" without owner acceptance | Status confused with acceptance | `locked` only mirrors a recorded owner acceptance | fcc-authority R-A4, `[P1:15 RQ-21]` |
| Render not verified | Delivered file has a dropout the mix lacks | Render path trusted | Compare render with timeline and mix after every render | `[P1:EXP OS-13]`, CK-38.D3 |

## Diagnostic order when a scene does not work
1. Is the problem felt here but caused earlier ("referred pain")? Watch the preceding scene.
2. Is it the selection (take, interval) — fixable for free in the cut?
3. Is it the construction (order, cut points, split edits, reactions, air)?
4. Is material missing (coverage plan) — and was the cut pattern wrong (directing)?
5. Is a shot defective (performance, camera, continuity) — route to its owner via the correction loop.
6. Is it the scene itself (interpretation, or the script — reserved)? Escalate with evidence.
