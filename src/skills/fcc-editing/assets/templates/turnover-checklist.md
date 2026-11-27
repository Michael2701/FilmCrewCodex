# Turnover and conform checklist — <scope> · EDL v<N> · <date>
<!-- Owner: fcc-editing (assistant-editor function). Turnover = handing a cut version to sound, music, colour, VFX
     and captions; conform = rebuilding the cut from the exact accepted assets for finishing. Every item is D-class:
     check it, do not assert it. -->

## Before turnover
- [ ] EDL validates (`python3 -I .fcc/runtime/fcc.py validate edl <file>`); fps is an exact rational.
- [ ] Every event's `asset_id` + `sha256` resolves to an **accepted** asset (`asset.inspect`); no draft, proxy,
      superseded or rejected version; `UNKNOWN` hashes = 0.
- [ ] Every `in_s`/`out_s` lies inside the asset's length; transitions have media beyond the cut point (handles).
- [ ] Dialogue events at speed 1; no time-stretched speech.
- [ ] `changes_from_previous` complete; unchanged events verified identical; change report attached.
- [ ] Picture-lock status stated honestly: `locked` only with the owner's recorded acceptance (fcc-authority).

## Package per receiving department
| Receiver | Contents | Bound to |
|---|---|---|
| Sound (fcc-sound, fcc-dialogue-voice) | reference render with burnt-in event/timecode, AAF/OTIO from the instrument, line list with measured onsets, cue sheet version | EDL version; cues invalidated by changes listed |
| Music (fcc-music) | reference render, spotting notes, hit points in seconds/frames | EDL version |
| Colour (fcc-color) | event list with asset hashes, look spec version, shot-match groups (events of one scene moment) | EDL version |
| VFX / repair (fcc-vfx-supervision) | shot list with in/out + handles, reference render, notes | EDL version |
| Captions | locked dialogue text, line timings from the cut | EDL version |

## Conform (finishing)
- [ ] Rebuild from original accepted media, never from review renders or proxies.
- [ ] Reference comparison: conformed timeline vs the locked reference render, frame by frame at every event
      boundary (wrong take, wrong frame, missing repair version).
- [ ] Any difference is a finding with event and timecode; fix in the conform, not by re-editing.

## After every render
- [ ] Rendered picture and audio compared with the timeline and the mix (sample-identical or a measured tolerance)
      `[P1:15 RQ-30]` (CK-38.D3) — hand to fcc-technical-qc.
