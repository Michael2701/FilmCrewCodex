# Ledger method: breakdown, story days, states, handoff

**Contents:** 1 What the discipline does · 2 Continuity breakdown by story day · 3 Building a scene ledger · 4 Field
rules · 5 Changes and required actions · 6 Presence vs visibility · 7 Handoff between scenes and segments · 8 Depth
scaled to risk · 9 Contradictions

## 1. What the discipline does
The script supervisor makes sure that a film shot out of order can be edited so that it makes sense `[VP; S-PR1-21:SS]`.
Traditional deliverables: a continuity breakdown and script timing in preparation; on the shoot, take notes (duration,
actor positions, screen direction of movement, important actions, lens), continuity logs and photos, eyeline watching,
notes of every change from the script; at wrap each day, continuity logs and the lined pages for editorial, and a
daily progress report `[VP; S-P3-ss-01, S-P3-ss-02]`. Authority is none over content: the supervisor informs and the
director decides whether to fix `[VP; S-PR1-21:SS]`.

For generated production `[AI]`, the same records become *data that drives generation and review*: the ledger tells
generation planning what the first and last frame must contain, and tells review what each frame must match. Shots are
generated independently, so nothing carries over unless the ledger carries it.

## 2. Continuity breakdown by story day
- Work out story chronology and the time of day for each scene; label story days D1, N1, D2… Where one day ends is
  sometimes open to interpretation: write the `basis` and raise unclear boundaries with the writer/director instead of
  deciding silently `[VP-s; S-P3-ss-04]`. Costume, hair and make-up depend on these labels.
- Per scene: set, time of day, page count in eighths, one-line synopsis, characters (including present-off-screen),
  looks, props, practicals, doors, state carried in from earlier scenes, state changes, estimated timing, risk flags
  (`assets/templates/continuity_breakdown.yaml`; one-line synopsis and page-count forms after S-P3-ss-02).
- Run a **script-to-canon diff** before breakdown: the script says "peeling wallpaper", canon says painted walls → a
  question or a newest-wins resolution, never a quiet pick `[P1:15 OS-19, RQ-31]`.
- Continuous actions that are hard to match — smoking, drinking, eating — get explicit states per shot
  `[VP; S-P3-ss-02]`.

## 3. Building a scene ledger
1. `sources`: the screenplay version and hash; canon files; the previous ledger.
2. `characters` and `items` (catalogue with kind, salience, reference with hash, scale note).
3. `entry_state` = previous scene's `exit_state` (cite it in `entry_from`); if no source says where someone is, that is
   an `open_questions` entry, not a default `[P1:15 RM-CS6]`.
4. For each shot in story order: `covers` (line and action ids), `state_in`, `changes`, `state_out`, `visibility`,
   `eyelines`, `movement`, `evidence`.
5. `exit_state` = last `state_out`.
6. Run `scripts/check_ledger.py`. Ledger-internal findings are yours to fix; others route by origin.

## 4. Field rules
| Field | Rule | Why |
|---|---|---|
| ids | World ids for people, items, openings, surfaces (`T1.top`, `SH-2`) | camera-relative words change meaning per set-up `[P1:15 RM-E5]` |
| `present` | true = in the scene's space, on or off screen; `where` for off-plan places | presence ≠ visibility `[P1:15 RQ-25]` |
| `mark`, `xy_m`, `pose`, `facing` | From the blocking spec; `facing` is a world id | positions are checked against geometry, not prose `[P1:15 RM-D1]` |
| `holder`, `hand`, `location` | Held → holder + hand; not held → location; never both null for a prop | hand-to-object contact is checkable `[P1:15 RM-O1]` |
| `state` | Practicals (on/off/lit), doors (open/closed/ajar + angle), consumables (full/half/empty), effects | undefined burner states produced wrong burners `[P1:15 RM-CS5]` |
| `looks` | Canon look id + variable state (jacket off, wet hair, wound) per story day | wardrobe and make-up progress with story time `[CK-22]` |
| `time_of_day` | Constant within a continuous scene unless scripted | light says when (CK-23) |
| `salience` | hero (story turns on it), story (handled or noticed), background | rank findings by attention, not pixels `[CK-22; S-CK-01]` |

## 5. Changes and required actions
Every difference between `state_in` and `state_out` is one `changes` entry: entity, field, from, to, **cause** (script
action id, line id or decision id), `at_s`, and **required_action** — what staging, props, the generation spec or the
edit must do so the change happens on screen ("CH-B enters through DR-front at 0.8 s, door closes by 2.4 s"). A change
of `present` also explains the new mark/pose/facing; a change of `holder` explains hand and location. A change with no
script cause is a finding: either the ledger is wrong or the plan invented action; if the script really lacks the
action, ask — do not invent it `[P1:15 RM-D4, RQ-02]`.

## 6. Presence vs visibility
Two different questions `[P1:15 RQ-25, OS-05]`:
- *Where is everyone?* → `state.people[].present/mark/where` (ledger).
- *Who must be seen?* → `visibility.seen/partial/heard_only` (shot requirement, set with directing and camera).
`in_camera_field` is measured by `camera.verify` (`fcc-capabilities`). A present person inside the field who is
neither seen, partial nor occluded will "vanish" — the defect that cost the reference production 28 picked frames before anyone noticed
the empty chairs `[P1:15 RM-CS1]`. The opposite error — every person whose place is in the field must be visible —
forced 3–4-person generations and collage frames in the old season `[P1:15 OS-05]`. An off-screen person can be implied
by a look or heard (`heard_only`). Where `camera.verify` is not bound, the check is UNKNOWN, not PASS `[P1:15 RQ-02]`.

## 7. Handoff between scenes and segments
Close every scene with `exit_state`; the next scene's ledger starts from it, and a production segment closes with a
state snapshot the next segment starts from `[P1:15 RM-CS6, RQ-07]`. A gap ("no source says where they are") is a
question for directing before shot design starts.

## 8. Depth scaled to risk
Not every scene needs every field at full depth `[P1:15 §8]`. Default depth: all present people, all held items, all
items that change, every practical and door that is in any shot's field. Add positions in metres when geometry checks
run. Define the depth once per scene before the first review round; do not add depth round by round
`[P1:15 RM-PR4]`.

## 9. Contradictions
Script vs set dressing, plan vs canon, two dated decisions: apply newest-wins among dated binding rules at the same
authority level and say which won (fcc-authority R-A1, `[P1:15 RQ-34]`); otherwise stop the dependent step and write
an `open_questions` entry quoting both texts with dates. Never resolve by editing one side to match the other.
