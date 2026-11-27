# Timed text, accessibility and localization

**Contents:** Terms · Source text · Timed-text formats and rules (T3) · Captions and SDH · Audio description ·
Photosensitivity · Localization (subtitles, dubbing) · Voice consent scope · Checks (MDL-T, MDL-X, MDL-L) · Evidence

## Terms
- **Subtitles**: translation (or same-language) of dialogue for hearing viewers.
- **Captions / SDH** (subtitles for the deaf and hard of hearing): dialogue plus speaker identification and sound
  cues, timed and placed `[PK; S-PR2-06 (snippet)]` `[VP; S-GAP-16]`.
- **Audio description (AD)**: narration of plot-critical visuals in dialogue gaps for blind and low-vision viewers
  `[PK; S-PR2-07 (snippet)]`.
- **Timed text**: the file family carrying all of these (TTML/IMSC, broadcast CTA-608/708, others per spec).

## Source text
Timed text and AD are written from the **locked** picture, the **locked** dialogue (screenplay or as-recorded
transcript) and the final mix. A picture or mix change after authoring invalidates timing (bind the file to the picture
version, as sound cues are bound `[P1:15 RM-S4, RQ-16]`). ASR drafts need human correction, especially on names
`[AI; HY; 02B R-C7-04]`; keep a names and terms glossary (key names and phrases) `[VP; S-GAP-16]`.

## Timed-text formats and rules (T3, dated 2026-11-25)
| Rule | Value | Source |
|---|---|---|
| Interchange format (default when unspecified) | W3C IMSC 1.2 (TTML2 profiles, text and image), Recommendation 2020-08-04 | `[VP; S-PR2-47]` |
| Broadcast captions (US) | CTA-608-E (R2014), CTA-708-E (2013) | `[PK; S-PR2-48 (snippet)]` |
| Event duration | 5/6 s minimum (20 frames at 24 fps), 7 s maximum | `[VP; S-GAP-16]` |
| Lines | ≤ 2, line-break rules | `[VP; S-GAP-16]` |
| English (US) characters per line / reading speed | 42 cpl; ≤ 20 cps adult, ≤ 17 cps children's | `[VP; S-GAP-16]` |
| Timing | in on the first audio frame (±1–2 frames); out ≈ 0.5 s after audio; ≥ 2-frame gaps; close 3–11-frame gaps at 24 fps; snap to shot changes within 0.5 s | `[VP; S-GAP-16]` |
| Positioning | TTML positions in percentages, not pixels | `[VP; S-GAP-16]` |
| Credits | translator credit as the last event (that distributor) | `[VP; S-GAP-16]` |
| UK subtitles | BBC guidelines (reading rate ≈ 160–180 wpm) | `[PK; S-PR2-53 (snippet)]` |
| Provenance of timed text | C2PA 2.5 (Oct 2026) adds TTML/WebVTT embedding | `[VP; S-GAP-25]` |
Per-language values differ; use each language's own style guide.

## Captions and SDH
US caption quality standards (47 CFR §79.1(j)(2)) name four dimensions `[VP; S-P3-mdl-01]`:
- **Accuracy**: the words spoken, in the order spoken, with correct spelling, punctuation and speaker identification
  where feasible; captions convey the aural content to the same extent the audio does.
- **Synchronicity**: appear when the speech or sound begins; stay long enough to read.
- **Completeness**: from the beginning to the end of the programme.
- **Placement**: viewable; do not block important visual content; no overlap; nothing off screen.
Prerecorded programmes are presumed to be captioned offline, not in real time `[VP; S-P3-mdl-01]`. SDH conventions:
speaker IDs, sound cues for story-relevant sounds (every cue-sheet entry is a candidate), music descriptions, placement
away from burned-in text `[PK; 02B R-C7-04]`. Typical errors: missing sound cues, captions over on-screen text
`[PK; 02B R-C7-04]`.

## Audio description
- When: the recipient or a regulation requires it; scope is in the deliverables schedule.
- How: describe objectively "without personal interpretation, censorship, or comment"; present tense; let pauses pass
  when they carry mood; avoid describing over audio essential to comprehension; voice description close to the action;
  when time is short describe what is on screen, fragments allowed; read essential on-screen text and subtitled speech
  `[VP; S-P3-mdl-02]`.
- Equivalence of experience: describe, do not interpret `[PK; S-PR2-07 (snippet)]`.
- Deliverables: AD script with timecodes matching the final audio; AD mix and AD stem without programme audio
  `[PK; S-PR2-07 (snippet)]`.
- AI drafting: a vision-language draft with gap detection needs human editing; hallucinated or interpretive AD is a
  known risk `[AI; HY; 02B R-C7-04]`. A synthetic AD narrator voice is a voice identity: consent and provenance apply.

## Photosensitivity
Generated flicker and light pulsing can create flashes nobody designed; schedule a PSE check for every generated
programme, not only titles, and route it to fcc-technical-qc (ITU-R BT.1702-3) `[AI]` `[VP; S-P3-tqc-02]`.

## Localization
- **Subtitles**: translate, condense and time to shot changes per language guide; consistent names; template (pivot)
  files `[VP; S-GAP-16]` `[PK; 02B R-C7-03]`.
- **Dubbing**: translation → lip-sync adaptation → casting/directing voices → recording → mixing against the **fully
  filled M&E** `[PK; S-PR2-56 (snippet)]` `[VP; S-GAP-08]`. Errors: over-long subtitles, timing across shot changes,
  poor lip-sync, dubbing against an unfilled M&E `[PK; 02B R-C7-03]`.
- **AI dubbing** (`audio.dub`, `audio.revoice`) and **visual re-sync** (`av.lipsync`) are generation operations: paid,
  gated, consent-bound `[AR; 06 §7]`. A project may ban mouth re-sync in clips; read canon policy before proposing it
  `[P1:EXP X-01, EXP-11-08]`.

## Voice consent scope
Consent records scope: project, use, alteration type, **languages**, duration, post-mortem terms `[AR; 06 §4]`. A dub
or AD in a cloned or synthetic voice of a real person needs a consent record whose scope covers that language and use
(gate G-CONSENT; fcc-provenance-consent decides). Missing → the deliverable is `blocked`; continue with the others.
Visual dubbing of a real performer changes their performance; under performer-union terms, digital alteration beyond listed exemptions needs consent `[VP; S-AN-54]` (`06` §1.5)
(volatile; route legal questions to a human).

## Checks
| Id | Check | Class |
|---|---|---|
| MDL-T1 | Each timed-text deliverable names kind (subtitles/captions/SDH), language, format + profile, spec source | D |
| MDL-T2 | Timed text bound to the locked picture version; regenerated after a picture change | D |
| MDL-X1 | AD and SDH scope per schedule; AD script timing matches the final mix | D/J |
| MDL-L1 | Every dub/AD voice of a real person has a consent ref covering the language; synthetic voices recorded | D |
| MDL-L2 | Visual re-sync proposed only where canon policy allows it | D |

## Evidence
Roles `[PK; 02B R-C7-03, R-C7-04]`; timed text `[VP; S-PR2-47, S-GAP-16]`; caption quality `[VP; S-P3-mdl-01]`; AD
practice `[VP; S-P3-mdl-02]`; consent `06` §4 `[AR]`. Gap: the distributor AD style guide (S-PR2-07) remains snippet
only.
