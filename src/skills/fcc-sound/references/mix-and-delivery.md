# Mix and delivery

**Contents:** Balance order · References instead of ear rounds · Dialogue masking · Loudness targets ·
Stems, M&E and fold-down · Render integrity · Hand-off to QC · Correction routes

## Balance order
Default priority per scene: dialogue → key effects (story events) → Foley → ambience → music, with silence used
deliberately `[AP; S-PR2-27]`. The re-recording mixer balances dialogue, music and effects into the final soundtrack
with the director, who approves at the mix `[VP; S-PR2-27, S-PR2-18]`. In FilmCrewCodex the agent prepares and
balances inside delegation; final mix acceptance is the owner's (fcc-authority).

## References instead of ear rounds
Judge every layer relative to a measured reference, usually the scene's dialogue level, not by repeated "louder /
softer" rounds: an inaudible bed was moved −34 → −40 → −45 dBFS over three owner rounds `[P1:15 RM-S3]`. Write levels
in `mix-plan.md` as "bed −18 LU under dialogue, measured" and keep the measurement. Present choices to the owner as an
A/B with the numbers, not as an open question.

## Dialogue masking
- Measure music and effects energy in the speech band under each line (CK-39.D2): overlap and level.
- Remedies in order: thin the masking layer at the line (EQ carve, duck), move the event off the line, drop it out
  for the key line (music dropped out for a key line in a famous mix `[VP; S-CK-31]`), only then raise dialogue.
- Intelligibility is checked by listening on the target playback (J) and by transcript against the locked text
  (fcc-dialogue-voice).

## Loudness targets
Targets belong to the deliverable spec, with its method; examples, not defaults:
- Broadcast EBU R 128: −23.0 LUFS programme, −1 dBTP max true peak `[VP; S-P3-tqc-01 via fcc-technical-qc]`.
- A streaming distributor: −27 LKFS ±2 LU dialogue-gated (BS.1770-1); programme −24 LKFS ±2 LU when dialogue is
  under 15 %; −2 dBTP near-field; dialogue LRA ≤ 10 LU, programme 4–18 LU best practice `[VP; S-GAP-06]`.
- Theatrical: no LKFS target; calibrated monitoring `[VP; S-GAP-06]`.
Mix to the spec's method (dialogue-gated vs programme) or a compliant meter disagrees by more than 1 LU on speech-light
material. Without a spec: mix to the intended platform's published target as information and mark `UNKNOWN`.

## Stems, M&E and fold-down
Deliver the stems the spec lists (dialogue, music, effects; often more). Stems must sum to the printmaster; a fully
filled M&E carries ambiences and Foley fill, levels mirroring the final mix, and walla with no discernible language
`[VP; S-GAP-08]`. Check fold-down (e.g. 5.1 → stereo) when required `[VP; S-GAP-06]`.

## Render integrity
After every render, compare the deliverable's audio with the mix (sample-identical after alignment, or a measured
tolerance). A render dropped 32 ms of audio while the mix was intact `[P1:EXP OS-13; P1:15 RQ-30]` (CK-38.D3). A
dropout found here is a render defect: re-render with a fixed preset; the mix is not touched.

## Hand-off to QC
fcc-technical-qc measures loudness, true peak, LRA, layout and render integrity per spec line (`qc.technical`) and
routes fails back here. Never write a measured value you did not measure (fcc-capabilities).

## Correction routes
| Finding | Earliest artifact | Correction |
|---|---|---|
| Loudness/true-peak fail | mix | adjust, re-limit, re-measure all audio lines |
| Line masked | mix (or music cue placement) | carve/duck/drop out; tell fcc-music if a cue must move |
| Ambience jump at cut | bed design | continuous bed; mute clip beds |
| Stems do not sum | stem export | re-export; null test |
| Dropout only in deliverable | render | re-render; TQC integrity line |
| Missing sound in review | cue sheet | add cue; this was preventable at plan time `[P1:15 RM-S3]` |
