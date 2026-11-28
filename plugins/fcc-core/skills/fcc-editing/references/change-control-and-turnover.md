# Change control in the edit, versions, turnover and conform

**Contents:** Versions and the EDL · Minimal diff · The "what changed" report · Low-confidence measurements · Never
speed up dialogue · Picture lock and dependencies · Turnover · Conform · Render integrity · Authority in the cut

## Versions and the EDL
Every cut is an `edl` version (`assets/templates/edl.yaml`, schema `runtime/schemas/edl.schema.json`): ordered events
referencing accepted assets by id **and** content hash, source in/out in seconds, track, transition, speed, lines and
the reason for each event. The instrument builds the timeline from it (`edit.assemble`) and renders (`edit.render`);
interchange formats (CMX EDL, AAF, OTIO) are the instrument's export, not FilmCrewCodex data. In the timeline model a
clip uses a trimmed source range inside the asset's available range; transitions use media past the cut point
`[VP; S-P3-edit-01]`. The edit-decision contract the instrument ships has no timecode, reel names or interchange
export (`14` §6) — record what is missing as `MISSING` capability, do not fake it (fcc-capabilities).

## Minimal diff
A note asks for a change to named items. The new version changes those items and nothing else.
- Change one thing per note; re-pick, re-trim or re-sync only what the note names.
- Ripple effects (later events shift on the timeline) are positions, not content: the events themselves must be
  identical. Check with a field-by-field diff of every event not listed in `changes_from_previous`.
- The reference production: fixing one line's sync moved another line on a weak (0.17) correlation — "why does everything move?"
  `[P1:15 RM-ED5]`; requirement: a fix changes only the named items and each render lists what changed
  `[P1:15 RQ-15]`; benchmark: collateral changes outside the request = 0 `[P1:15 BM-12]`.

## The "what changed" report
Every new version ships with `assets/templates/change-report.md`: requested changes (item, field, from → to, the note
it answers), unrequested changes (must be empty), evidence that the rest is unchanged, items left in place for low
confidence, and the downstream re-check list. The reference production added a "what changed since the last render" report after the
owner kept finding unexplained differences `[P1:15 §7]`.

## Low-confidence measurements
Sync offsets, onsets and other measurements carry a confidence. Below the threshold, leave the item where it is and
report it `UNKNOWN`, rather than moving it on a guess `[P1:15 RM-S2, RM-ED5]`. A multi-line clip needs per-line
alignment, not one offset per clip `[P1:15 RM-S2]`.

## Never speed up dialogue
A dialogue event stays at speed 1. If a line does not fit the planned duration, the plan is wrong: lengthen it, choose
another interval or take, or change the cut pattern (an L cut over the reaction). Speeding speech changes its pitch
and rhythm — the performance `[PK]`. The reference production made "never time-stretch speech" binding project policy `[P1:15 §8]`.
Non-dialogue speed changes (a held reaction slowed slightly, a speed ramp) are editorial choices; record them.

## Picture lock and dependencies
- `locked` mirrors the owner's recorded acceptance of the cut; the skill never declares lock itself
  (fcc-authority R-A4).
- After lock, any picture change is a change request listing what it invalidates: sound cues bound to events
  (`[P1:15 RM-S4]`: cues timed on one clip were silently wrong after a new pick), music hits, grade per event, VFX,
  captions, and their cost.
- Before lock, changes are delegated editing decisions; still list `invalidates` so sound and colour know.

## Turnover
Hand a version to sound, music, colour, VFX and captions with `assets/templates/turnover-checklist.md`: reference
render with burnt-in event ids, the interchange file from the instrument, line list with measured onsets, the change
report, and the version number every receiver binds to. Professional practice: turnovers carry QuickTimes, AAF/EDL,
WAVs and change lists; errors are broken metadata, wrong handles, outdated change lists `[PK; S-PR2-23 (snippet)]`.

## Conform
Rebuild the locked cut from the original accepted media, never proxies or review renders; compare against the locked
reference at every event boundary `[VP; S-PR2-01]` `[PK]` (`02B` R-C5-04). Errors to expect: wrong take, wrong frame,
missing repair version, speed mismatch. Fix in the conform, then re-compare.

## Render integrity
After every render compare picture and audio with the timeline and the mix; the reference production found a render that dropped 32 ms of
audio while the mix was intact `[P1:EXP OS-13; P1:15 RQ-30]` (CK-38.D3). Hand the comparison to fcc-technical-qc.

## Authority in the cut
Inside a delegation the agent selects takes, orders inside the scripted sequence, trims, places split edits and temp
sound. Reserved: picture lock, structural changes to the scripted order, cutting or changing dialogue, anything that
changes the story `[VP; S-PR2-18 (director's cut rights; final-cut holder named in the deal)]` (fcc-authority). A
disagreement with directing inside delegation is decided by fcc-directing and recorded with both positions.
