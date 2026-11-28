# Writing a generation spec from directorial intent

**Contents:** 1 Principle · 2 From beat to unit · 3 Start and end state · 4 Beats: action decomposition and timing ·
5 Mechanics, not adjectives · 6 Gaze in world terms · 7 Character behaviour · 8 Camera behaviour · 9 Physical
constraints and must_not · 10 Acceptance criteria · 11 From spec to prompt (project layer)

## 1. Principle
Cinema sets the bar; the generator is measured against it `[AR; 06 §0]`. The spec says what must be true on screen and
why, in provider-independent terms; prompts, parameters and seeds are project data derived from it (T5), and provider
behaviour is cited from dated cards (T4) `[AR; 06 §6]`. A spec is a translation of locked upstream decisions, not a
place to make them: if the beat, mark, gaze target or end state is missing upstream, the spec stays `draft` and the
question goes to the owning skill `[P1:15 RM-D4, RQ-02]`.

## 2. From beat to unit
1. Copy `intent` from the shot record (fcc-directing): beat id, purpose, what the audience must understand, coverage role.
2. Decide the unit boundary: one unit carries one main action (`primary: true`) `[HY: H-ONE-PRIMARY, P1:EXP EXP-08-01]`.
   A beat with two main actions, or an interaction the generator must render between two bodies, becomes two units
   cut together (split) — planned as coverage from the start `[P1:15 RM-ED3]`.
3. Durations come from evidence: recorded takes, walk times, the animatic timing; never shorter than the line plus
   reaction space; the generated clip adds handles `[P1:15 RM-D2, RQ-10]` (CK-25.D2).

## 3. Start and end state
- `start_state` is the ledger's `state_in` for that shot: who is **present** (in the space), who is **in_frame** (must
  be seen), where tracked items are, who holds what in which hand, and a one-line description of the *first moment*.
  A start frame that already shows the event done was 10 of 32 frames in the reference production `[P1:15 RM-CS2]`.
- `end_state` is the ledger's `state_out`; use it as an end key (`video.between-keys`) when the end matters for the
  next cut, for a handoff, or when moving people occlude detailed set pieces the generator tends to redraw
  `[P1:EXP OS-15]`.
- Off-screen present people stay out of `in_frame`; they are implied by looks or heard `[P1:15 RQ-25]`.

## 4. Beats: action decomposition and timing
Each beat: `id, t_start, t_end, who, action, gaze_target, mechanics`, optional `trigger`, `line`, `primary`, `enters`.
- Times are seconds from the clip's first frame and lie inside `duration_s`; the cut window (`cut_duration_s` inside the
  handles) must contain the primary beat.
- Sequence actions for one performer; overlapping actions for one person are high-risk (avoid prescribing simultaneous
  complex movements without testing `[P1:EXP EXP-09-02]`).
- A reaction names its trigger and starts after it; the reference production movements before a line delayed it 1.0–2.5 s and reactions
  after a line landed after the cut when a 5 s clip prompt was used for 1.5–3.5 s plans `[P1:15 RM-P3]`.
- Generated timing differs from planned timing; the edit measures onsets, so leave handles `[P1:15 RM-ED4]`.

## 5. Mechanics, not adjectives
Write what can be seen: face (brows, eyes, mouth), head, body, hands — from → to, speed, which hand, contact point
(CK-31.D1). "Sad" produced smiles; reference portraits were smiling and frontal `[P1:15 RM-P1, RM-P4]`. In wide shots,
stage emotion as a body action; give an emotional turn a readable face size `[P1:15 RM-P2]`. Hand contacts name object
and hand: a hand turning a knob in the air passed review once `[P1:15 RM-O1]`.

## 6. Gaze in world terms
`gaze_target` is a person id, a tracked item id or a declared `world_targets` id — never "left of frame", "camera",
"off screen". Screen-relative wording drove lens gaze `[P1:15 RM-E3]` (CK-18.D3). The target must be present (presence,
not visibility). `lens` is allowed only for a declared direct address. If the camera spec puts the target near the lens
axis, that is a camera defect to route back before spend (CK-18.D2, `[P1:15 RM-C3]`).
In the derived wording the pattern that worked is **a gaze verb plus a world target**: "looks down at the toy lorry on
the floor", "looks at the boy in the doorway". A picture edge may appear only as the *place* of a named target that is
outside the picture ("at the boy, who stands beyond the right edge of the picture"), never as the direction itself:
bare "looks left", "looks to the right of frame" or "screen-left" is refused. A side named alone was once even the
wrong side and was written into a correction record `[RETRO-2 E§1.7–1.8, D§2 C15]`.

## 7. Character behaviour
Per person in frame: objective, register (tone: restrained, dry, playful — a per-project parameter `[P1:15 §8]`) and
baseline (listening, breathing, stillness between beats). Generated humans default to idle sway, regular blinking,
camera gaze and held smiles (CK-31 signatures); a baseline tells review what "doing nothing" should look like. Link the
performance spec by hash.

## 8. Camera behaviour
Copy from the camera spec: move type, start/end state, timing, motivation (CK-15.D1). Default is the approved camera;
the spec never improvises a move "for interest" `[P1:15 RM-C6]`. A corrective move is on the defect's axis (vertical
crop → tilt or height, not pan) `[P1:EXP OS-22]`. Keep lighting fixed unless a change is scripted.

## 9. Physical constraints and must_not
- Constraints: rigid/soft, sizes relative to hands and furniture (a reference image carries no scale `[P1:15 RM-H4]`),
  what stays where, who cannot pass where, practical and door states from the ledger, heights from canon (relational
  wording is computed from numbers, never hand-written `[P1:15 RM-H5]`).
- Physical events (pours, falls, cloth, liquids, fire, glass, collisions) are flagged: models imitate appearance, not
  physics, and fail out of distribution `[VP; S-AN-19, S-AN-21, S-AN-22]` → risk high, consider plates or composites
  where the project allows them.
- `must_not`: review criteria (third person in frame, prop changes identity, action before its trigger). They are not
  negative prompt text: negative prompts were ignored in recorded tests `[P1:EXP EXP-08-04]`.

## 10. Acceptance criteria
List what review checks, with its class (D/M/J/E, fcc-findings): first-frame fidelity, end state reached, person count
and whole-person identity over the used interval, gaze lands on target, action order and timing, camera behaviour as
specified, physical plausibility, and the E-check "does it cut against its neighbours". These become the attempt log's
acceptance rows.

## 11. From spec to prompt (project layer)
The project derives prompt text from the spec with its own prompt adapter and rules (T5) `[P2:14 §6.1]`. Durable
guidance only `[AR]`: start from a shot description (size, lens, focus, subject, one action), not from a requirement
list `[P1:EXP OS-10]`; keep appearance and geometry in visual inputs and describe change in the motion text
`[P1:EXP EXP-07-09]`; no conflicting instructions. Wording effects (causal "as/then", word counts, positive-only
phrasing) are provider-specific hypotheses until measured `[P1:15 §8]`.
