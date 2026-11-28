# Blocking feasibility over time

**Contents:** 1 From staging intent to data · 2 Validation depth scaled to risk · 3 What is checked · 4 Doors ·
5 Reach and object interaction · 6 Entrances, exits, presence · 7 Fixing a failed blocking · 8 Defaults and their status

## 1. From staging intent to data
Directing writes the intent (who moves where and why, what others perceive); previs turns it into
`assets/templates/blocking.yaml` and proves it can happen in the set `[P1:15 RM-D1, RQ-01; P1:EXP EXP-03-01]`. Each
actor gets: start position (mark or coordinates), facing, attention (gaze target by world identity), action,
destination, end pose, timing; each move a motivation `[P1:EXP EXP-03-01]`. Doors get states over time; every hand
contact names the object, the hand and the target point. Never fill missing directing with plausible content: a
missing mark is UNKNOWN and a question to directing `[P1:15 RM-D4, RQ-02]`.

Practice basis: blocking rehearsal with actors, DP, 1st AD and script supervisor before lighting and shooting
`[VP; S-GAP-29]`; blocking plans and shot lists prepared together `[VP-s; S-CK-37]`. Previs is the AI-native
substitute for the stand-in walk-through that the reference production lacked `[P1:15 §4.2]`.

## 2. Validation depth scaled to risk
Fix the depth **before** the first review round and run it completely, batching all findings: the reference production discovered
defects in depth order (cylinders → posed meshes → reach and force → stoop → heads at key moments), each a new round
with the director `[P1:15 RM-PR4]`. Do not make the deepest level mandatory everywhere `[P1:15 §8]`.

| Level | Checks | Use when |
|---|---|---|
| `discs` | bodies as vertical discs vs each other and set boxes, sampled over time; seats; speeds | static or simple dialogue, wide clearances |
| `discs_and_doors` | + door leaves and swept arcs, reach to every contact | any door operation, object handling |
| `posed_proxies` | + articulated proxies (bend, stoop, sit, reach poses), knees and feet, framing on proxies | tight passes, sitting at tables, pick-ups, children among adults |
| `mesh` | + mesh overlap with depth, contact crops, dressed set, soft cloth | hand contact in close shots, stunts, anything the camera sees at contact |

Sampling: every 0.1–0.2 s and densely while doors move (the reference production used 0.2 s and 0.05 s) `[P1:EXP EXP-03-04]`; key
moments (contacts, door motion, sits, stands) always included. The mock validator implements `discs_and_doors`.

## 3. What is checked (CK-09.D2, RQ-04)
- **Body vs body** over time, including paths between keys (walk-throughs between marks were the first defect of the reference production
  class) `[P1:15 RM-B2]`.
- **Body vs set**: marks inside furniture or walls, routes through tables, seats unreachable for lack of space behind
  `[P1:15 RM-B1, RM-B2]`; obstacles counted only where their height span meets the body (a high shelf does not stop a
  child).
- **Seated pose**: needs a declared seat under the body; knees clear of tables unless knee clearance is declared;
  no travel while seated or kneeling.
- **Doors**: leaf and sweep vs bodies; handle reach; door state defined at every time.
- **Reach**: shoulder-to-target distance at the contact time vs arm reach.
- **Timing plausibility**: speed between keys against the character's or project's limit; the reference production assumed walks of 1.0 and
  0.7 m/s for adult and child — project values `[P1:EXP §3.6]`.
- **Separation through the camera** (CK-09.D3) is checked by camera.verify, per shot.

## 4. Doors
Model each door as a leaf rotating about its hinge: hinge point, latch point (closed leaf), swing sign, maximum
opening, handle offset and height, and a state track `door_states`. Findings the reference production met: actors standing inside a
leaf's sweep, a leaf crossing a route, a hand leaving the handle at 83° because the actor could not follow it, and a
closing grip near the hinge needing about 720 N `[P1:15 RM-B3]`. Force is beyond the disc level: at `mesh` depth or for
any heavy door, compute torque from leaf mass and grip distance (project values) or flag the contact for a human
check. Who opens the door, from which side, with which hand, and where their body is while the leaf moves are part of
the blocking, not of the shot.

## 5. Reach and object interaction
- Every grasp, touch, place, hand-over and door operation has a world target and a hand `[P1:15 RM-O1]`.
- Placement names the target **surface** (the bag went on the stove instead of the table) `[P1:15 RM-O4]`; pick-ups are
  posed in previs (stooping figure) because they change framing.
- Hand-overs and throws across a cut carry exit and entry times so flight time is plausible `[P1:15 RM-O2]`.
- An approved compromise ("grip hidden by the body, bag visible after rising") is a shot-specific decision, not proof
  of contact `[P1:EXP EXP-03-03]`.

## 6. Entrances, exits, presence
- A character who enters has an approach or a motivated reaction; nobody appears from nowhere (supported for props,
  untested for people) `[P1:EXP EXP-03-05]`.
- Presence over time (who is in the scene, where) comes from the blocking and the ledger; who must be **seen** is a
  shot requirement. A person on a mark inside the frustum and unoccluded must be in the shot spec or explicitly
  hidden `[P1:15 RM-CS1, RQ-25]` (camera_check reports this as CK-10.D2).
- Each segment ends with a state snapshot the next one starts from `[P1:15 RM-CS6]`.

## 7. Fixing a failed blocking
1. Read the finding's origin: blocking (mark, path, timing), environment (furniture too big, door swing wrong), or
   character proportions (proxy wrong).
2. Inside the approved intent, make the smallest change: re-time a cross, shift a mark by the overlap plus touch
   tolerance, choose the other hand, open the door earlier. Record it in `decisions_applied`.
3. If the intent cannot be kept (the only route crosses a table), return options with measurements to directing
   (move the table? re-stage? split the beat?) — not a silent re-blocking `[P1:15 RM-D4]`.
4. Re-run the full declared depth, not only the failed check; dependent cameras go to `needs-recheck`.

## 8. Defaults and their status
| Value | Default in the mock | Status |
|---|---|---|
| Touch tolerance | 0.03 m overlap = touch | Mesh practice of the reference production `[P1:EXP §3.6]`, project-overridable |
| Speed flag | 2.0 m/s | `[AR]` placeholder; project sets walk/run limits |
| Seated knee forward | 0.30 × stature | `[PK]` from buttock–knee ≈ 0.35 × stature `[S-P3-pvs-01]` |
| Body disc | max(shoulder width, depth)/2 | `[AR]` simplification |
| Door handle | 0.9 × leaf width from hinge if not given | `[PK]` |
