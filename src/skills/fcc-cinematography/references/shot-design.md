# Shot design: from beat to camera requirement

**Contents:** 1 Questions before a camera exists · 2 Writing the camera requirement · 3 Size and angle for the beat ·
4 Composition over time · 5 Foreground, background, occlusion · 6 Designing for the cut · 7 AI-native notes

Labels: `[VP]` verified practice, `[AP]` artistic principle, `[PK]` pretrained knowledge, `[AI]` proposed AI
adaptation, `[AR]` architectural. Source ids resolve in `sources.md`.

## 1. Questions before a camera exists
Answer these in the shot record before choosing a lens. They come from documented DP practice `[VP; S-P3-cin-01]`
and the FilmCrewCodex shot record `[AR]`:
1. **Genre and the camera's role.** A romantic comedy and a psychological thriller ask different things of the camera.
2. **Objective or subjective?** An observer (wider, set back, profile) or inside a character's feelings (closer, nearer
   the eyeline). Point of view is declared per shot (CK-07).
3. **Whose emotional viewpoint?** Usually one character per shot.
4. **What must the audience understand or feel at the end of this shot?** One sentence; it becomes `purpose`.
5. **Where do the actors look and move?** Read the blocking (positions, facing, gaze targets by world identity).
6. **Does the viewer know where we are?** Geography that a later beat depends on must be delivered first (CK-10).
7. **What is the shot's coverage role and its neighbours?** Master, single, reaction, insert; what comes before and
   after in the cut (fcc-directing coverage plan, fcc-editing).

When lost, decide and adjust: a recorded decision that turns out wrong is cheaper than an unrecorded hesitation
`[VP; S-P3-cin-01]`.

## 2. Writing the camera requirement
Template `assets/templates/camera-requirement.yaml`. Rules `[AR]` derived from ROOMS cases:
- **Content by world identity.** "CHAR-B's face, three-quarter" — never "the person on the left" (there is no frame yet)
  `[P1:15 RM-E3, RM-E5]`.
- **Part and framing.** Eyes, face, head-and-shoulders, hands, object; a size label from the production's shot-scale
  table.
- **When.** start / key (with time) / end / throughout. The decision played at 2.0 s must be readable at 2.0 s, not
  only at the first frame `[P1:15 RM-C5]`.
- **Priority.** must / should / prefer. A requirement without priority invites endless search: in ROOMS the executor kept
  searching for a camera hiding two background people until the director stopped it `[P1:15 RM-D5]`.
- **Must-be-absent and presence.** "Where everyone is" (the continuity ledger) is not "who must be seen" (this
  requirement). Off-screen people are implied or heard; forcing everyone whose place is in the field into frame
  produced crowded, then composited, frames `[P1:EXP OS-05; P1:15 RQ-25]`. The reverse error also happened: people on
  their marks missing from frames that show their place `[P1:15 RM-CS1]` — list them as visible or state why not.
- **Ranges, not points.** Lens range, height range, distance range, side of the axis. The solver needs room to work.
- **Stop condition.** Maximum candidates and what to offer when none passes: relax should-items, insert, split the
  shot, move a prop, adjust blocking, re-cover as singles, escalate. When prop placement makes the required content
  unshootable, surface it as a choice before generation `[P1:15 RM-B5]`.

## 3. Size and angle for the beat
Options with reasons, not bans (the owner's own QA spec: "do not turn artistic recommendations into a mechanical set
of bans") `[P1:EXP EXP-05-02]`.

| Need of the beat | Usual choice | Why / caution |
|---|---|---|
| Orientation, who is where | wide / master, re-establish after big moves | `[VP; S-CK-28]`; viewers need clear screen locations more than a full map `[VP; S-CK-01]` |
| Interaction, bodies in relation | medium, two-shot | shared space is the point `[AP; PK]` |
| Emotional turn, a decision in the eyes | MCU / CU, saved for the important moments | closest sizes lose force when frequent `[AP; PK]`; a face too small cannot read `[P1:15 RM-P2]` |
| Emotion in a wide | stage it as body action | facial adjectives do not reach small faces `[P1:15 RM-P2]` |
| A meaningful object | insert, sized against a hand or furniture | a reference image carries no scale `[P1:15 RM-H4]` |
| Power, vulnerability | height and angle relative to the subject's eyes | meanings are not fixed: a high angle can mean protection, not weakness `[VP; S-CK-28]` |

Size is *computed*: frame height at the subject's depth (F2) against the shot-scale table (CK-12.D1). Paired singles of
an equal relationship match size and angle (CK-19.D1); a declared asymmetry is recorded.

## 4. Composition over time
- Lead room toward the gaze or motion; eyes usually in the upper part of the frame for singles; avoid tangents and
  joint cuts; frames within frames; the aspect ratio shapes the sense of space `[VP; S-CK-28; AP; PK]`.
- The rule of thirds is a habit, not evidence: `[OQ]` no inspected study shows it improves viewer response in film.
- Composition holds for the whole shot: re-check at every key moment and through any move (CK-11.D2, CK-15.D3).
- Centred frontality and short-siding are legitimate when declared (CK-11 exceptions).
- Centre of interest across the cut: put the next shot's subject near where attention already is (CK-11.E1).

## 5. Foreground, background, occlusion
- **Depth planes are a decision.** Deep staging gives characters and space equal weight; shallow focus isolates
  `[VP; S-CK-28]`. Check the focus claim with F8 and a stated circle of confusion (CK-14.D5).
- **Everything is an occluder.** Walls, door leaves, other bodies, a jar on a shelf: a small prop covered a child's face
  `[P1:15 RM-C5]`. List foreground elements in the spec notes; camera.verify tests the line of sight.
- **Over-the-shoulder shots:** the shoulder belongs to a named character in a known pose; it is content, so the
  requirement lists it (part: upper_body, priority should) and the ledger has them present.
- **Separation.** Principals stacked on one line of sight, or 0.09 of the frame apart, read as one shape
  `[P1:15 RM-B4]`. Minimum separation is project-set (CK-09.D3).
- **Views through openings** must show the adjoining space the set model puts there `[P1:EXP OS-18]`.
- **Backgrounds carry geography.** A long lens on a blank wall removes it `[P1:15 RM-C7]`.

## 6. Designing for the cut
- Shots are solved together, not one by one: nearly identical set-ups 3° apart cut as jumps `[P1:15 RM-ED1]`; the
  angle/size change is a heuristic flag with editorial justification, never an automatic reject (CK-20.D1).
- Keep set-ups of one segment on one side of the axis or record the crossing technique (CK-17.D3); each look names
  its target so eyelines meet across the cut (CK-18.D1) `[P1:15 RM-E1]`.
- A moving action covered from opposite sides swaps screen direction `[P1:15 RM-E2]`.
- Interactions too complex for one frame are planned as cuttable singles from the start `[P1:15 RM-ED3]`; when an
  eyeline cannot be generated with two faces in frame, re-cover as singles rather than retry `[P1:15 RM-E4]`.
- An ending deserves its own image: a repeated set-up six seconds apart was merged into one held two-shot
  `[P1:15 RM-ED2]`.

## 7. AI-native notes
- The camera spec is the source of truth; prompts are derived from it (fcc-generation-planning) `[AI; P1:15 RQ-01]`.
- Generators do not take lens, height or light as reliable controls `[HY; 02B R-C1 cluster]`; geometry comes from
  previs renders or plates, and the generated frame is checked against the previs frame `[AI]`.
- Provider limits (people per frame, partial figures, minimum distance, gaze control) are consulted from dated
  capability cards at design time and the shot is re-covered rather than retried `[P1:15 RQ-11]`. They are never
  written into this skill as craft rules `[P1:15 RM-PR5]`.
