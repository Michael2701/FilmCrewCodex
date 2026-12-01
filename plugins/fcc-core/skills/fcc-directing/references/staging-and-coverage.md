# Staging intent, background action and coverage strategy

**Contents:** Staging from intention · Distance, orientation, height · Motivated movement · Entrances and exits ·
Doors and practicals as story action · Props in hand · Presence vs visibility · Background action · Handing staging
to previs · Coverage strategy with the cut in mind · Requirement priority and stop conditions · Camera motivation ·
AI-native coverage

## Staging from intention
Block from the characters' intentions first, then place the camera `[PK; CK-09]`. Practice examples: a private
blocking rehearsal with actors, DP, 1st AD and script supervisor, then lighting from that staging `[VP; S-GAP-29]`;
asking for every move "why does she start here and go there?" — the question an actor would ask
`[VP; S-P3-dir-01]`. DGA training teaches blocking plans and shot lists together `[VP-s; S-CK-37]`.

Per beat answer: who is where (named mark, furniture, opening), facing what (world target), doing what task, and why
that position serves the beat (power, intimacy, concealment, access to an object, an exit).

## Distance, orientation, height
- Distance and orientation are relationship; approach and withdrawal make status and intimacy changes legible
  (CK-33). Culture and period set the baseline distance (CK-40).
- Who holds the centre, who is higher (standing over a seated person), who has their back to whom: each is a
  decision. Height relationships come from canon heights and pose, never from wording (CK-13).
- Theatrical cheating (closer, more open to the lens than in life) is legitimate if declared and still feasible
  (CK-33 exceptions).

## Motivated movement
Each move has a motive: approach, avoid, claim space, perform a task, react to a stimulus. "Parked" actors and moves
"for the camera" read as staged `[PK; CK-09]`. A move can also reset the axis of action (CK-17); tell
fcc-script-supervision.

## Entrances and exits
An entering character needs an established approach (seen, heard, looked at) or a motivated reaction from those
present; appearing from nowhere reads as a mistake (supported for props, not yet tested for people)
`[P1:EXP EXP-03-05]`. Plan clean entrances and exits so the edit has in and out points (CK-09.E1).

## Doors and practicals as story action
A door is operated by someone, for a reason, at a beat, with a state before and after. It belongs in §2 as story
action and in the ledger as state. Previs checks sweep, reach and the side of the hinge; the reference production found actors inside
door sweeps and a door closed from the hinge side that would need several hundred newtons `[P1:15 RM-B3]`. Do not
fix such a finding by moving the door (canon) — re-stage the person or change who operates it. Practical states
(lit, open, running) are per-shot data `[P1:15 RM-CS5]`.

## Props in hand
Name the prop, the hand, where it is picked up and set down (a named surface), and the beat. Unscripted hazard or
attention props (flame, weapons) appear only where scripted `[P1:15 RM-O3, RM-O4]`. When prop placement makes the
required content unshootable, surface the choice — move the prop, accept an insert, or split the shot — before any
generation `[P1:15 RM-B5]`.

## Presence vs visibility
Keep "where everyone is" (ledger) separate from "who must be seen" (shot requirement). Turning presence into
visibility forced crowded group frames and assembly hacks in the old season `[P1:EXP OS-05; RQ-25]`; the reverse —
people on their marks missing from frames that show their place — was also a defect `[P1:15 RM-CS1]`. The camera spec
states required content; previs checks that everyone inside the frustum and unoccluded is accounted for (CK-10.D2).

## Background action
Background people perform tasks with their own logic and timing (a neighbour washing up, a clerk filing), at a
density and tempo that do not compete with the beat (CK-01). Specify: who, task, path, timing relative to principals,
and the beats during which they must not move or must leave frame. Every background person is in the ledger. Extra or
missing people are a frequent generation failure `[P1:15 RM-G1]`: keep background minimal where the method is
weak, and record that as a coverage choice inside the craft defaults `[P1:15 RM-PR5; owner 2026-12-01]`.

## Handing staging to previs
Staging intent goes to fcc-previs-spatial as data: marks, routes, timings, door states, hands. Wait for
`blocking.validate` (bodies over time, doors, reach, clearance) and agree the validation depth before the first round
so findings come in one batch `[P1:15 RQ-04, RM-PR4]`. Scale depth to risk: a static two-hander needs less than a
four-person scene with doors (`15` §8 warning). Without a spatial model, physical checks are UNKNOWN, never PASS.

## Coverage strategy with the cut in mind
1. Start from the cut: which beats need a reaction, an insert, a geography reset, a clean entrance or exit (CK-25,
   CK-26, CK-27, CK-10).
2. Choose the family: master + coverage, planned pieces ("cutting in the camera"), long take, multi-camera
   `[PK; CK-25]`. A director who knows how the scene will cut does not need every actor from every angle, and every
   shot should be specific `[VP; S-P3-dir-01]`.
3. Fill the visual strategy (scene package §1a) first, then list set-ups with a role and the beats each covers; every
   set-up has a reason to exist (CK-25.J1); variety is not a reason `[P1:15 RM-C6]`, and neither is safety: a set-up
   repeated for a different beat, or the same size held across a carrier's turn, records its reason (return, echo,
   anchor) or changes `[RETRO-2 C§2.6, R8]`.
4. Mark intended cut points and overlaps (CK-21); stay on one side of the axis unless a crossing is declared (CK-17).
5. Durations from evidence: recorded take or walk time, ≥ line + reaction space; handles for generated shots
   `[P1:15 RM-D2, RM-ED4, RQ-10]`.
6. Ask fcc-editing for a cuttability pass (§7b) and an animatic review before spend `[P1:EXP EXP-05-03]`.

## Requirement priority and stop conditions
Each requirement is `must`, `should` or `prefer`, with a stop condition. An executor that kept searching for a camera
hiding two background people was told to stop and accept the frame `[P1:15 RM-D5]`. Without priorities, search and
optimisation run forever.

## Camera motivation
Camera height follows the subject's eye line unless a motive is stated (a high angle that makes characters look
observed is a motive `[VP; S-P3-dir-01]`); a default-height camera looking down on a kneeling person at the emotional
hinge was a defect `[P1:15 RM-C4]`. Long-lens singles against blank walls lose geography `[P1:15 RM-C7]`. The
numbers belong to fcc-cinematography; the motive belongs here.

## AI-native coverage
Each generated angle is cheap; consistency between angles is the bottleneck (CK-25 AI note). Plan interactions that
the method cannot render reliably in one frame as cuttable singles from the start (throw / catch, look / look back)
`[P1:15 RM-ED3, RM-E4]`. When a set-up fails repeatedly with a correct spec, re-cover rather than retry
`[P1:15 RQ-11]`. These are method choices recorded with their scope, not changes of interpretation.
