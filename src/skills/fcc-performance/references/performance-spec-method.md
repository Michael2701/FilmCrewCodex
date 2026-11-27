# Writing the performance spec

**Contents:** Purpose and evidence · Intention and action · Subtext · Stimulus → reaction · Attention and gaze ·
Mechanics instead of adjectives · Scale and shot size · Speech rhythm and pauses · Listening · Interaction with people
and objects · Sequencing and simultaneous actions · Register and tone · Self-check

## Purpose and evidence
The spec is the director's note made executable: an actor, an animator, a generation planner and a reviewer must be
able to read the same beat the same way. In one documented AI production, behaviour was the dominant rejection class
(82 of 184 recorded decisions were behaviour rejections) and the fixes that worked moved the problem before
generation: named gaze targets and mechanics instead of adjectives `[P1:15 §2, §4.1]`. Acting craft sources on screen
performance (Weston and others) are IDENTIFIED, not read; craft claims are `[PK]` unless a source id is given.

## Intention and action
- Write `to + transitive verb + the other` ("to make him say it first", "to keep her at the door"). The actor pursues
  it; feeling follows from the pursuit `[VP; S-P3-perf-01; PK; CK-31]`.
- An emotional reading ("sarcastic") is a starting point that must be translated into what the character does to the
  other ("mock", "belittle") `[VP; S-P3-perf-01]`.
- Not intentions: "to be sad", "to look worried", "to show anger" (states, results). The validator flags them.
- Optional `action_verb` names the tactic for the beat (coax, warn, test, deflect). A beat change is often a tactic
  change; contrast tactics across beats.

## Subtext
State the gap between line and want in one sentence. It is played by timing, gaze and what the hands do, not by
commentary on the face (CK-06). The listener's reaction is where subtext lands in the cut (CK-26).

## Stimulus → reaction
- Stimulus: what the character perceives (a line id, a character's action, an object, `sound:<cue>`, or `internal`),
  and when (`at_s`).
- Reaction: the observable response and its onset (`onset_s ≥ at_s`), inside the beat. A reaction without a named
  trigger lands before the line or after the cut `[P1:15 RM-P3]`.
- Latency is character-specific (behaviour profile): some finish the current action first; some freeze.
- Withholding a reaction is a choice (`kind: withheld_by_decision`) and must be felt as withheld (CK-26 exceptions).

## Attention and gaze
- Every look: target as a world entity (`CH-ADA`, `CH-ADA.hands`, `OBJ-LETTER`, `LOC-DOOR`), interval and mode (look,
  glance, hold, avoid, search). Screen terms ("frame left") change meaning per angle and drove looks into the lens
  `[P1:15 RM-E3; CK-18.D3]`.
- Gaze shifts are motivated: a sound, a movement, a thought turning; they lead head turns, which lead body turns
  `[PK]`. Viewers follow head turns and gaze to the target (CK-18, CK-01) — so a look is also an editing cue.
- Off-screen partner close to the lens axis → generators drift to camera gaze; previs computes the gaze-to-lens angle
  and cinematography moves the camera (CK-18.D2) `[P1:15 RM-C3]`. Direct address only by a declared departure.
- Two faces in one generated frame with a precise off-frame look failed repeatedly in one configuration; re-covering
  as singles worked `[P1:EXP EXP-06-04, EXP-06-08]` (provider observation, not a craft rule).

## Mechanics instead of adjectives
Describe what moves or stays still, from → to, with timing:

| Adjective note | Observable mechanics (one possibility; choose per character) |
|---|---|
| sad | eyelids lower, gaze drops to the hands, breath out longer than in, shoulders settle |
| angry | jaw sets, mouth closes, stillness; then one sharp movement (cup down hard) |
| nervous | fingers worry an edge (cuff, cup handle), weight shifts foot to foot, swallows before speaking |
| tender | moves slower, closes distance, looks at the other's hands before the face, voice drops |
| surprised | stops mid-action, head turns before the body, inhale held |
| hiding something | reduced movement, hands stop, answers a beat early (deceivers tend toward rigidity) `[VP; S-CK-15]` |

The table is a vocabulary, not a mapping: the character's profile and the situation choose the mechanics. FACS
action units can describe faces precisely when needed `[VP-s; S-CK-17]`; they describe, they never score.
Ordinary emotional behaviour is often not facial (voice, posture, task) `[VP; S-CK-14]` — use the body.

## Scale and shot size
Facial beats need a readable face size; in a wide shot the beat becomes a body action or a spatial change
`[P1:15 RM-P2; CK-32]`. Record `scale_note` when the beat spans several sizes. Screen performance favours smaller,
specific, internally motivated expression in close-up `[PK; S-CK-53 IDENTIFIED]`.

## Speech rhythm and pauses
Delivery notes say how the line is played: tempo, volume, where it breaks, what it is doing to the other ("the question
is a statement"). Pauses are placed after a named word with a duration. Speech starting late, dropping words or
shortening after a big body move is a known generation failure — keep big moves out of line onsets or split
`[P1:15 RM-S1]`. Voice identity, line timing measurement and lip-sync belong to fcc-dialogue-voice; do not specify a
voice method here.

## Listening
For every character on screen while another speaks: where they look, what their hands and breath do, when they react
(which word lands). Synthetic scenes lack listening behaviour and default to nodding or smiling (CK-31 AI
signatures). Listening is the raw material of reaction shots (CK-26).

## Interaction with people and objects
- Object: id, hand, action (grasp, hold, release, place, pass, receive, operate), surface, times. A hand that operates
  an object it does not touch was a rejected defect `[P1:15 RM-O1]`.
- Hand-offs between people: who initiates, contact point, timing on both sides; across a cut, exit and entry times
  (with fcc-editing) `[P1:15 RM-O2]`.
- Touch and distance follow the relationship and culture (CK-33, CK-40); contact physics (weight, resistance) is part
  of the mechanics.

## Sequencing and simultaneous actions
One short shot carries one main action plus small business. Clauses packed into one generated clip are spread or
reordered `[P1:15 RM-P3]`; prescribing several complex simultaneous movements without testing is a risk
`[P1:EXP EXP-09-02]`. Sequence actions with times; if two must coincide, say why and flag the shot as high risk for
generation planning.

## Register and tone
Quote the canon register rule (source id). Stylised registers (melodrama, deadpan, slapstick) are legitimate and are
judged inside their style (CK-31 exceptions). Register is a project parameter, not a library default
`[P1:15 §8]`.

## Self-check
Schema valid; validator 0 F1; every beat with a speaking or listening character has gaze, mechanics and timing; no
emotion word stands alone; continuity in/out chained; scale notes where sizes differ.
