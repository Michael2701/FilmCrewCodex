# Dialogue editing, replacement and intelligibility

**Contents:** Dialogue edit · Replacement (ADR analogue) · Reason codes · Matching · Intelligibility · Off-screen and
overlapping lines

## Dialogue edit
The dialogue editor makes production dialogue seamless, intelligible and consistent: choose and assemble the best
takes and alternates, remove noise and clicks, fill gaps with room tone, split tracks for the mix, and mark lines for
replacement `[PK; S-PR2-73 IDENTIFIED; S-PR2-27]`. Performance first: prefer the original performance over a
replacement where possible `[PK; AP]`. In AI-native work: alt-take search by transcript, per-line checks of text and
identity, room tone recorded or matched per space `[AI]`.
- Fills: every gap between lines carries room tone of that space; a jump in noise floor at an edit is a defect
  (CK-38.D1 applied to dialogue).
- Checkerboarding: alternate characters or perspectives across tracks so the mix can treat them separately.
- Deliver dialogue stems with line ids and picks to fcc-sound.

## Replacement (ADR analogue)
Four routes: (a) a human re-performs; (b) speech-to-speech keeps a human performance in the canon voice; (c) synthesis
in the canon voice; (d) re-sync of picture to new audio `[AI; 06 §1.6]`. Route (d) is governed by the project's
lip-sync method decision (`references/timing-and-lipsync.md`). Every replacement keeps the locked text; a script change
made "in ADR" is a writing change and goes to the writer and director (reserved) `[AP; 06 §1.6]`. Generated audio that
came with a clip and is replaced must match the line's text and timing `[P1:EXP EXP-11-06]`.

## Reason codes
`noise` (unusable production sound) · `performance` (read wrong for the scene, director's call) · `technical`
(dropout, clipping, wrong voice route) · `identity` (voice drifted from spec) · `line_change` (reserved: needs the
approved script change first) · `censorship/version` (alternate versions for deliverables).

## Matching
The replacement must match perspective, room, energy and sync of the original, or the audience hears the cut
`[AP; 06 §1.6]`: same distance and room (reverb, EQ, room-tone bed), same energy (a shouted scene is not replaced with a
calm read), same timing (onset, pauses). Check line-level (similarity, transcript, room match by spectral comparison
`[HY]`) and judge invisibility in the cut on playback (E).

## Intelligibility
- Text check: transcript vs locked text per line; every differing word listed.
- Listening on the target playback in the mix context (J): most intelligibility failures are masking (fcc-sound) or
  over-processing, not the voice. Fix order: dialogue edit/cleanup → mix (carve, duck) → new take.
- Over-aggressive enhancement creates artefacts and is itself a failure `[HY; 02B R-C3-03]`.

## Off-screen and overlapping lines
Lines marked O.S./V.O. or kept off screen by decision need no lip-sync but need perspective (room, direction) and a
listener reaction in coverage (CK-26). Overlaps are planned in the performance spec; measure each line separately.
