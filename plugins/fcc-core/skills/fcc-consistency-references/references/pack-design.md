# Pack design: roles, coverage, matching

**Contents:** What a pack is · Roles · Whole-person identity references · Coverage matrix · Angle and light matching
· Camera geometry and layout references · Props and wardrobe · How many references · Cross-angle consistency board

## What a pack is
A reference pack is the versioned, approved set of images (and, where a method uses them, clips) that conditions or
guides generation for named units. It descends from the look book, the art department's reference wall, costume
fittings photographs, the DP's lighting references, continuity photographs and the animation model sheet
`[AP; P1:06 §1.14]`, and from VFX on-set data acquisition: reference photography of the set, texture and look-dev
references, and grey ball / chrome ball / colour chart passes that record light and colour so later work can match the
plate `[VP-s; S-P3-consref-01]`. What is new is that references become direct model inputs with roles, and models
confuse roles `[AI; P1:06 §1.14]`. A pack is a canon asset under version control: built once, approved, then only
referenced (`[AI; P1:06 §1.1]`).

## Roles (one per reference)
| Role | Carries | Typical source | Must not carry |
|---|---|---|---|
| identity | who: face, body, hair, signature costume, scale | approved casting option, prepared turnaround | a performance (smile, pose) unless that is the shot |
| costume | wardrobe state for a story day | look sheet (fcc-character-look) | another character's items |
| prop | object identity and scale (in a hand or next to a known object) | props spec | a plain-background object with no scale `[P1:15 RM-H4]` |
| environment | set identity: materials, dressing, wear, windows | approved set renders/plates | a different angle's furniture layout |
| layout | camera geometry and positions: plate or previs render at the shot's camera spec | `render.reference` from the approved set + blocking | visible guides that can leak into the picture `[P1:15 RM-G5]` |
| lighting | key direction, quality, colour temperature, time of day | lighting plan renders, chart passes | identity |
| pose | body configuration for an action | previs pose, reference take | identity of the pose model (identity–motion coupling `[VP; S-AN-10]`) |
| motion | timing/path of an action (clip) | animatic, driving take | identity; only where the bound capability accepts it (T4 card) |
| composition | framing and balance | board, approved frame | content that contradicts the shot |
| start_frame / end_frame | the first / last moment of the shot | prepared and approved per unit | an event already done (start) |

Identity and performance are separate: frontal portraits used as identity references became "passport" poses and a
third of back-to-camera requests faced the camera `[P1:15 RM-P4]`. Keep expression neutral in identity references;
put intended expression in the start frame or the performance spec.

## Whole-person identity references
Show the whole person together — face, body, hair, wardrobe — because a face-only check passed one character played
as two different people `[P1:EXP OS-07; P1:15 RQ-27]`. Minimum set per principal (adapt to the shots): front,
three-quarter left and right, profile if seen, back if seen, full figure, close-up. Include a scale cue: the other
characters at canon height, furniture of known height, or a hand (fcc-casting-identity relations). Faces small in
frame or turned away lose identity in generation, so identity-critical units need a reference at the face size and
angle the shot uses `[HY; P1:EXP OS-16]` (thresholds are T4, project-specific).

## Coverage matrix
Rows = subjects (characters, wardrobe states, props, set, lighting setups); columns = roles × views × lighting ×
story day; cells = reference ids or `missing`/`waived`. Derive the required cells from the units: for each shot, which
subjects appear, from which camera, in which light, on which story day. Each requirement has a priority (must /
should / prefer) and the units it serves. The checker fails any `must` without an approved reference or waiver
(RP-D4).

## Angle and light matching
A reference helps most when it matches the shot it conditions: same side of the face, similar vertical angle, same key
direction relative to the set (not the camera), same time of day and colour temperature `[P1:EXP EXP-07-08]` (CK-23,
CK-34, CK-36). A differently framed reference passed in a secondary slot re-framed the shot in the reference project
`[P1:EXP EXP-07-08]`. Record `angle` (view, camera id, yaw, pitch, focal length, distance) and `lighting` (setup, key
direction, time of day, K) for every reference so matching is checkable.

## Camera geometry and layout references
Geometry belongs to visual inputs made from the approved set and camera spec — plates and previs renders with
canon-height proxies — and motion prompts describe change, not appearance `[P1:EXP EXP-07-07, EXP-07-09]`. Text and a
single reference do not bind a generator to a 3D layout; reverse angles generated from text swapped furniture sides
`[P1:EXP OS-12]`. Layout references cite the set version, camera spec and blocking version as inputs. Views through
openings are checked against the adjoining room `[P1:EXP OS-18]`.

## Props and wardrobe
Every recurring prop has one approved reference and a state in the continuity ledger; without it props swapped
identity 14 times in 32 frames `[P1:15 RM-CS3]`. Wardrobe references are per story day and state (wet, torn, stained)
from the look sheet; a reference mixing two days' costume teaches drift.

## How many references
Fewer, role-labelled, non-contradictory references beat many: five to seven references in one call mixed identities
(one character wearing another's headscarf) `[P1:EXP EXP-07-08, OS-10]`. The cap per call is a provider limit (T4) and
the "fewer is better" heuristic is `[HY]`; the durable rule is: no reference enters a call without a role and an
approval, and two references never disagree about a fact the shot shows.

## Cross-angle consistency board
Before anything is derived from a set or a character kit, review all its angles side by side (template
`assets/templates/consistency-board.md`): same furniture sides, windows, wear, wardrobe details, relative scale.
Bulk approval image by image let a defect in the master reach four shots `[P1:EXP OS-03; P1:15 RQ-23]`. Where the
method will animate the reference, a short motion test is part of the approval.
