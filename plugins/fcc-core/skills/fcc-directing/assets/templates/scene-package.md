# Scene package — <SCENE-ID> <slug>

<!-- One package per scene. Each section is OWNED by the skill named in its heading; only the owner writes it, the
others comment through findings or change requests. FIXED = structure and field names (do not rename);
VARIABLE = content. Positions and gaze in WORLD terms (named marks, furniture, openings, characters), never screen
terms. Units: seconds, metres, degrees, millimetres. Unknown = UNKNOWN + an open question; never a guess. -->

## §0 Header  `[owner: fcc-directing]`
| Field | Value |
|---|---|
| scene_id | SC-__ |
| package_version | v1 (increment on every change; list changes in §11) |
| source_versions | screenplay: __ (status: locked?) · canon: __ · spatial model: __ · ledger: __ |
| delegation | DLG-__ (scope covers this scene? yes/no) |
| register / tone | quote the canon style rule or decision (id, date) |
| status | draft · in-review · reviewed · locked (G1) |
| winning rules | where two dated rules conflicted: which won (R-A1), which was retired |

## §1 Scene interpretation  `[owner: fcc-directing]`
- **Dramatic question:** <the yes/no question the scene raises and answers or leaves open>
- **Turn (value before → after):** <e.g. trust → suspicion>; **turning point:** beat B__
- **What the scene causes** (CK-04.D2): <the next scene's situation that depends on this one>
- **Narrative POV:** whose knowledge the audience shares (CK-07); what the audience knows that a character does not
- **Objectives** (per character: wants · obstacle · tactic range):

| Character | Scene objective (to + verb) | Obstacle | Tactics available |
|---|---|---|---|
| CH-__ | | | |

**Beats**

| Beat | Lines / action | Event (what changes) | Audience must UNDERSTAND | Audience must FEEL | Visible correlate (CK-03.D1) | Carried by |
|---|---|---|---|---|---|---|
| B1 | L01–L03 | | | | action / object / spatial change, or "dialogue-carried by decision D-__" | face / body / staging / sound |

## §1a Visual strategy  `[owner: fcc-directing]`
<!-- Filled from §1 BEFORE any set-up is listed (§7a) or any camera is specified (§5). It makes the scene's visual arc a
decision: an instrument that is lost later (a close-up, an insert, a move, a two-shot) is then visible as a change to
this block, not as a side effect of a per-shot fix. Every entry is tied to a beat. Variety is motivated, never
arbitrary; repetition needs a reason too. -->
- **Narrative POV and eye height:** whose point of view the camera keeps (CK-07), on whose side of the space, at whose
  eye height in which pose (a child's turn beats at the child's eye height unless a motive is recorded).
- **Scale arc:** the beat that gets the closest size (normally the turning point); for each carrier's turn beat, does
  its size escalate from that person's previous shot? If not, why.
- **Shared frame vs singles per relationship beat:** where two people share a frame (intimacy, alliance) and where
  they are cut apart (separation, isolation); a change of this pattern is a story event.

| Beat | Planned instrument (insert · POV · OTS/dirty single · reveal · motivated move · depth staging · held still · other) | What it does for the beat | Carrier |
|---|---|---|---|

- **Departures from the craft defaults:** a generated shot beyond the defaults of generation planning (more than two
  people, hand work in a wide shot, a person in a mirror) — each with the card that qualified that exact configuration
  (fcc-generation-planning `references/provider-notes.md` §6). No card → stay inside the defaults with a substitute.
  Removing a scripted person, object or action from the story (not covering it differently) is a reserved decision; every scripted element stays visible, implied or heard.

| Shot | Beat | Beyond the defaults how | Card id · date | Substitute if no card |
|---|---|---|---|---|

- **Repetition with a reason:** each repeated set-up, and each run of the same size on a carrier's turn beat, with its
  purpose (return, echo, anchor) — or it is changed.

## §2 Staging intent and background action  `[owner: fcc-directing]`
**Per beat** (feasibility is §4's job; this section says *why*):

| Beat | Character | Where (named mark / object) | Facing / attention (world target) | Move (from → to) | Motive (approach, avoid, claim, task, react) | Priority must/should/prefer |
|---|---|---|---|---|---|---|

- **Centre of interest per beat** (CK-01): what the audience looks at when the beat lands; what must not compete.

- **Entrances / exits:** who, through which opening, approach established how (seen, heard, looked at), state after.
- **Doors and practicals as story action:** door id · doer · reason · state before → after · beat. A door is never
  operated "for the camera".
- **Props in hand:** prop id · hand · picked up / set down where (named surface) · beat.
- **Presence vs visibility** (CK-10.D2, RQ-25): present in the room (ledger) vs must be seen in each beat. Off-screen
  presence is implied by sound or looks.
- **Background action:** who, what task, density, timing relative to principals, rule "never pulls attention during
  B__" (CK-01), what may not appear (unscripted hazards, extra people).
- **Stop conditions:** for every must-see requirement, when to stop searching and which fallback (insert, split, move
  prop) is acceptable.

## §3 Performance spec  `[owner: fcc-performance]`
- File: the scene's `performance.yaml` (schema `performance_spec`, template in fcc-performance), version __,
  `check_performance_spec.py` result __.
- Directing input (from §1): per beat per character, intention and stimulus. Mechanics, gaze targets, timing and
  continuity live in the spec, not here.

## §4 Marks and blocking  `[owner: fcc-previs-spatial]`
- Blocking spec ref (marks, routes, timings, door states), axis convention, units.
- `blocking.validate` report: date, depth (bodies over time, doors, reach), findings open / closed. UNKNOWN on any
  blocking item blocks G1.

## §5 Camera specs  `[owner: fcc-cinematography]`
| Shot | camera_spec ref | Required content (from §2/§7) | Height / angle motive | Lens and frame size (computed) | `camera.verify` result |
|---|---|---|---|---|---|

## §6 Continuity ledger and eyeline map  `[owner: fcc-script-supervision]`
- Ledger ref: state in / out per shot (presence, positions, props and hands, doors, practicals, wardrobe).
- Eyeline map: per look, eye point → named world target; near-lens flags (CK-18.D2); screen direction per cut.

## §7 Coverage and cut motivation
Machine-readable form: the scene's `coverage_plan` file (template in fcc-editing). This section states the reasons.
### §7a Coverage strategy  `[owner: fcc-directing]`
- Family: master + coverage · planned pieces · long take · other; why for this scene (beat need, risk, cost class).
- Set-ups:

| Set-up | Role (master/two/single/over/reaction/insert/cutaway) | Beats covered | Why this set-up exists | Risk class | Fallback |
|---|---|---|---|---|---|

### §7b Cut plan and cuttability  `[owner: fcc-editing]`
| Cut | From → to | Cut point (action/line) | Motivation | Overlap / handle (s) | Reaction available? | Notes |
|---|---|---|---|---|---|---|
- Durations: each shot ≥ line + reaction space (CK-25.D2); source of timing (recorded take, walk, estimate).
- Animatic reviewed: yes/no, date, findings.

## §8 Sound intent  `[owner: fcc-directing → detail fcc-sound, fcc-dialogue-voice]`
- Off-screen sources that carry presence or attention; sound-producing actions; silence as a choice; overlaps.

## §9 Department briefs  `[owner: fcc-directing]`
One block per department: **Goal** (beat-level intent) · **Decisions they make** · **Constraints** (canon, decisions,
priorities) · **Deliverable and check** · **Due before** (gate).
- Cinematography: …
- Previs-spatial: …
- Performance: …
- Script supervision: …
- Editing: …
- Production design / props: …
- Sound / dialogue-voice: …
- Generation planning (when generating): which beats are high-risk, which set-ups are pre-split.

## §10 Shot index  `[owner: fcc-directing; fields filled by each owner]`
| Shot | Beat | Coverage role | Before-state → event | Required content | Performance ref | Camera ref | Ledger in/out | Duration (s) | Status |
|---|---|---|---|---|---|---|---|---|---|

## §11 Decisions, questions, change requests  `[owner: fcc-directing]`
- decisions_applied: `DD-__ | unit | decision | authority DLG-__ | why | alternatives and positions`
- open_questions: `Q-__ | question | decision owner | blocking units | since`
- change requests: `CR-__ | what | invalidates`
- changes since previous version: minimal diff

## §12 Self-check and lock  `[owner: fcc-directing]`
- [ ] Every beat: event, understand, feel, visible correlate (CK-03.D1)
- [ ] §1a filled before §7a: POV and eye height, scale arc, shared vs singles, instruments per beat, every shot inside
      the craft defaults or carded, a reason for every repeated set-up or same-size run on a turn beat
- [ ] Every shot: beat, coverage role, before-state separate from event (CK-03.D2, CK-04.D2)
- [ ] No screen-relative positions or gaze; every look names a world target (CK-18.D3)
- [ ] §4 feasibility PASS, no UNKNOWN on blocking items (CK-09.D2)
- [ ] Every requirement has a priority and a stop condition
- [ ] Durations ≥ line + reaction space; reactions available where the beat needs them (CK-25.D1/D2)
- [ ] §3 performance spec validator PASS
- [ ] Independent review requested; result: PASS / FAIL / UNKNOWN (never self-certified)
