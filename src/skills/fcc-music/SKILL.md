---
name: fcc-music
description: Music as a dramatic instrument — spotting where cues start and stop and why, function per cue, themes, source vs score, editing to picture, temp risk, rights questions. Use when a film needs music decided or fitted. Not for the mix (see fcc-sound).
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,ck-sound-music,ck-editing-time,ck-story-drama"
  fcc-foundation-version: "0.1.0"
---

# Music

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority). Spotting proposals, cue edits and temp choices are delegated; the scoring stance of the
film, licensed songs, any spend and every rights question are reserved.

**Evidence.** Craft evidence here is thin: the scoring textbooks (Davis; Karlin & Wright; Gorbman) were not read. Rules
below rest on research on music's effects, role descriptions, practitioner articles and synthesis, labelled as such.

## Scope
Spotting (where music starts and stops, and why), function per cue (support, counterpoint, anempathetic, silence),
thematic planning, source vs score, cue specs for a composer or generation, music editing to picture changes, temp
music and its risks, music cue sheets, rights and provenance questions. Not: the mix and masking measurement
(fcc-sound), cut rhythm (fcc-editing), clearances and licences (fcc-provenance-consent), voices (fcc-dialogue-voice),
loudness QC (fcc-technical-qc).

## Required inputs
- Locked screenplay; directing intent per scene and the film's arc (scene packages, emotional pacing notes).
- Canon style rules on music (e.g. "no score", "source only", period), period and place for source music.
- Current cut or animatic with picks; dialogue line timings; cue sheet (fcc-sound) for effect events.
- Music budget and rights policy; temp tracks in the cut, with their origin.
- Missing → spot provisionally, mark `UNKNOWN`, list the gap; never assume a licence exists.

## Output contract
- `assets/templates/spotting-notes.yaml`: per cue `id` (reel-M-number), `in`/`out` (unit + seconds, or timecode) with
  the motivation of each, `function`, `diegesis` (source/score/source-to-score), `theme`, `dialogue_under`
  (line ids), `masking_handoff`, `hit_points`, `temp` (origin, clearability), `rights` (status, route), `picture`
  version, `status`. Schema `spotting_notes` (owned here).
- Validate: `python3 -I .fcc/runtime/fcc.py validate spotting_notes <file>`, then `scripts/check_spotting.py <file>
  --picture <current cut>`.
- A thematic plan section (themes, owners, where they develop) and a music-presence map (CK-39.D1).

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Whether music at all | Music shapes how faces and scenes are judged and directs attention `[VP; S-CK-13, S-CK-25]`; it adds what picture and dialogue do not `[AP]` | CK-39.J1 | Remove a cue that duplicates the obvious |
| In and out points | Enter and exit on a motivated moment (a look, a decision, a cut), never a clip boundary; record the reason `[AP; PK]` `[VP-s; S-P3-mus-02]` | CK-39.D1 map; CK-39.E1 | Move to a story moment; prefer a sound-led entry |
| Function | Support, counterpoint, anempathetic or silence, chosen against the scene's subtext (CK-06) `[AP]`; "anempathetic" `[PK; S-CK-56]` | CK-39.J1 | Re-spot; stance change across the film is reserved |
| Dialogue | Leave space for lines; drop out for key lines `[VP; S-CK-31]` | CK-39.D2 (measured by fcc-sound) | Re-spot, thin the cue, or edit around the line |
| Themes | A theme belongs to a character, place or idea and develops; reuse carries memory across scenes `[AP; PK]` | Thematic map | Assign or retire themes deliberately |
| Source vs score | Source music exists in the world (period, place, a radio); its level and perspective follow the source `[VP; S-CK-28]` | CK-37.D1 for source | Fix perspective, period, or make the transition explicit |
| Editing to picture | Cut cues on phrase boundaries; keep hits on their frames after picture changes `[VP; S-PR2-27]` `[PK]` | Hit-point check per pick | Re-conform from the change list |
| Temp | Temp is a reference, not a contract; long temp exposure narrows options `[VP; S-P3-mus-01]` | Temp register | Replace early; describe function, not the track |
| Rights | Every cue has a licence or provenance record before it is final; generated music has human-authorship and rights questions `[VP; S-P3-mus-04]` | Rights status per cue | Hand to fcc-provenance-consent; never assume |

Record delegated spotting choices in `decisions_applied`; the scoring stance is the owner's.

## Gotchas
- **One track under everything.** AI-assembled edits often lay one bed under a whole sequence; generated music is
  uniform in intensity and ignores cuts and dialogue (CK-39 [AI], CK-30). Spot per scene with entries and exits.
- **Telling the audience what to feel** when the scene already does it, or mickey-mousing every gesture
  unintentionally (CK-39 signatures; `[AP; 02B R-C4-01]`).
- **Music masking a line.** The cue level must be set against measured dialogue, not by ear rounds; a bed went
  through three owner rounds `[P1:15 RM-S3]`.
- **Temp love.** A director grew attached to temp and the final score could not be original; the classic case kept
  the temp `[VP; S-P3-mus-01]`. Uncleared temp in a test screening becomes a rights and taste trap `[PK; 02B R-C4-04]`.
- **Cues stale after re-picks.** Hits timed on one pick drift on the next, as sound cues did `[P1:15 RM-S4]`; bind
  each cue to its picture version.
- **Generated music is not automatically owned.** Prompts alone do not make a human author; protection needs
  human-determined expressive elements `[VP; S-P3-mus-04]`. Record provenance and route the question.
- **Period source music** must be plausible for the year and place (CK-40); a 1957 radio does not play a later song.
- **No thematic memory.** Generated cues have none across scenes (CK-39 [AI]); keep the thematic plan and brief
  each cue with its theme.
- **Spotting notes change.** Treat them as versioned; picture changes force re-spotting `[VP-s; S-P3-mus-02]`.

## Procedure
1. Read the screenplay, scene intents, canon music rules and the cut; list temp cues with their origin.
2. Spot scene by scene: for each candidate cue write in/out with motivation, function, diegesis, theme, dialogue under,
   hit points (`references/spotting-and-function.md`). Silence is a spotted choice.
3. Build the thematic plan and the music-presence map across the film (CK-39.D1); check variety against the arc
   (CK-30.D1 descriptive, never a target curve).
4. Write cue specs for the composer or `generation.audio.music` (paid → gate; one cue first, then the batch);
   attach rights route and provenance.
5. Fit cues to picture: phrase-aware edits, hits on frames, re-conform on every change list
   (`references/music-editing-and-rights.md`); hand stems to fcc-sound with masking risks flagged.
6. Rights: per cue licence/provenance status; licensed songs and generated music to fcc-provenance-consent; produce
   the music cue sheet at lock.
7. Correction loop: masking → re-spot or thin (then fcc-sound); stale hits → re-conform; wrong stance → spotting
   notes (stance change reserved); rights gap → stop that cue. Correct the earliest artifact; revalidate.
8. Self-check: run the schema and `scripts/check_spotting.py` (motivated in/out, function, rights status, picture
   binding, dialogue-under cues listed for the fcc-sound masking hand-off); fix every F1; no uncleared cue is final.
   Hand off notes, cues and cue sheet; request review (music dimension).

## Reference map
- Read `references/spotting-and-function.md` when spotting, choosing a function, themes, or source vs score.
- Read `references/music-editing-and-rights.md` when cutting music to picture, handling temp, cue sheets or rights.
- Read `references/failure-modes.md` when a music defect needs a diagnosis.
- Read `references/examples.md` for worked spotting (1957 courtroom, a quiet two-hander, a comedy chase).
- Read `references/sources.md` for the evidence and its gaps.
- Run `scripts/check_spotting.py` on every spotting-notes version and after each picture change (`--picture`).

## Collaboration
- fcc-directing sets intent and the film's arc; fcc-editing owns rhythm and picks; music follows both.
- fcc-sound owns the mix, masking measurement and music/effects space; this skill flags lines at risk.
- fcc-provenance-consent decides licences, generated-music provenance and clearances.
- fcc-dialogue-voice gives line timings; fcc-technical-qc measures loudness of the final mix.
