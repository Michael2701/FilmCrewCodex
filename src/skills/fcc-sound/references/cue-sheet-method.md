# Cue sheet method

**Contents:** Why before the edit · Where cues come from · Cue kinds and sync classes · Declared silence ·
Binding to picture · Re-timing on turnover · Worked derivation · Limits

## Why before the edit
Sound planned only after picture acceptance is discovered as missing in review, then added in extra rounds
`[P1:15 RM-S3]`. Professional post sound starts with spotting: the supervising sound editor and the director go
through the cut and list needs scene by scene; cue lists feed dialogue, effects, Foley and backgrounds editors
`[VP; S-PR2-27]` `[PK; S-PR2-22]`. In AI-native work there is often no production sound at all, so the cue sheet is the
only place the sonic world exists before the mix `[AI]`. Build it from the plan (blocking, performance, shot list) and
refine it on each picture version.

## Where cues come from
| Source | Becomes | Typical cue |
|---|---|---|
| Screenplay action lines | `script:<id>` via the ledger's `script_actions` | "drops the keys on the table" → FX/FOL with contact surface |
| Blocking interactions | `blocking:<id>` | grasp/place/hand_over → foley_props |
| Blocking door states | `door:<door>@<t>` (angle changes) | latch, hinge, close; material from set canon |
| Blocking tracks | `move:<character>@<t>` (≥ 0.3 m between keys) | foley_feet with surface, shoe and pace |
| Performance interactions | `perf:<beat>/<char>/<n>` | cup, chair, cloth |
| Performance targets `sound_source` / `offscreen_person` | `offscreen:<id>` | offscreen_life, walla |
| Performance stimulus `sound:<cue>` | must exist as a cue | the trigger a reaction answers |
| Generation spec beats | `gen:<unit>/<beat>` | action inside a generated shot |
| Scene package §8 | design cues and declared silences | the unseen presence, the silence before the turn |

`scripts/check_cue_coverage.py --list` prints these ids so `covers` can be filled. The script reads only what it is
given: a screenplay action missing from the ledger is not checked. Independent review re-extracts from the text.

## Cue kinds and sync classes
- **hard_fx**: discrete effects (door, glass, car). **foley_feet / foley_cloth / foley_props**: performed contact,
  organised by pass as Foley is recorded `[VP; S-PR2-27]`. **offscreen_life**, **walla** (crowd voices without
  intelligible language when an M&E is required `[VP; S-GAP-08]`), **spot_ambience** (a single localised bed element),
  **design** (non-literal or signature sounds).
- **sync**: `hard` (frame-accurate contact: a foot, a slap, a latch), `loose` (within the action), `free` (texture).
  Hard sync is checked on the current pick by onset against the visible contact `[AR]`.
- Write the source as the world entity making the sound (character, prop, door id), with material and character
  ("tired pace", "heavy boots"): sound reflects character more than literal physics `[AP; S-PR2-27]`.

## Declared silence
A silent entry is coverage, an omission is a defect. Valid reasons: physically near-silent action; masked by a named
cue; covered by a dialogue line; a subjective drop-out decided by the director (cite the decision); a deliberate
absence on a story moment (CK-38 exceptions). Invalid: "none", "n/a", "tbd" (CS-D5).

## Binding to picture
Record `picture.version`, `picture.picks{unit: pick}` and each cue's `pick`. A cue timed on pick A is wrong on pick B
even when the unit id is the same `[P1:15 RM-S4]`. Before any picture exists, use `version: planned` and the animatic
or previs timing; the sheet is then re-timed on the first generated or shot picture.

## Re-timing on turnover
1. Get the new EDL picks (fcc-editing). 2. Run the check with `--edl`: every stale unit is F1. 3. Set the sheet
`needs-recheck`; re-time only the cues of changed units (change control: a fix touches only named items
`[P1:15 RQ-15]`). 4. Re-run coverage, then re-mix and request re-measurement of affected QC lines.

## Worked derivation (fictional thriller, stairwell, night)
Blocking: Mara climbs (move 0.0–3.4 s), stops at flat 4, door of flat 3 opens behind her at 1.2 s in S01, she places
keys at 0.8 s in S03. Performance: B2 stimulus `sound:OS-neighbour-01` at 2.1 s (she stops); target `TGT-neighbour`
offscreen person. Sheet: AMB bed across S01–S03; FX-door; FOL-steps (worn soles, slows on landing); OS-neighbour cough
through the door (muffled, positioned at the door, triggers the stop); silent entry for the key on a felt mat. Coverage
PASS; the F4 information left: none. See `assets/templates/cue_sheet.yaml`.

## Limits
Coverage proves presence of a plan, not quality. It cannot tell whether the scene needs more life than its actions
(CK-38.J1) or whether a cue lands at the right moment in the cut (CK-38.E1).
