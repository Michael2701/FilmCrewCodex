# Failure modes of dialogue and voice

**Contents:** Table (failure → signature → diagnosis → correction → evidence) · Diagnostic order

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Generator voice used as dialogue | A clip's built-in speech in the cut; voice differs across shots | No voice route applied | Replace with the approved take; text and timing matched | `[P1:15 RM-S1]`, `[P1:EXP EXP-11-06]` |
| Line late or a word dropped in picture | Lips start 0.5–2.5 s after the take; a word missing in mouth movement | Provider timing; shot too short; big body move before the line | Measure per line; move picture; plan duration from the take; re-cover or regenerate with the take as input | `[P1:15 RM-S1, RM-ED4, RQ-10]` |
| One offset for a multi-line clip | One line in sync, the next early | Clip-level alignment | Per-line alignment with confidence | `[P1:15 RM-S2]` |
| Sync fix moves neighbours | Fixed line, new errors next to it | Global re-alignment on weak measurement | Change only the named item; low confidence stays | `[P1:15 RM-ED5, RQ-15]` |
| Best score chosen | Highest sync score, mouth soft, teeth smeared | Metric used as acceptance | Metric rejects only; human decides at close sizes | `[P1:EXP X-02]`, CK-24.M2 |
| Repair pass degrades the face | Sharper mouth, softer eyes; seams; flicker in motion | Full-frame lip repair or mouth composite | Do not use (project-rejected); re-time, re-cover or regenerate with the take | `[P1:EXP EXP-11-03, X-01]`, `[P1:EXP OS-14]` |
| Method adopted from one A/B | Method fails on a new shot class | Proof scope not stated | Record n, speakers, size, length; test new cases | `[P1:EXP OS-09]`, `[P1:15 RQ-28]` |
| Voice drift | Timbre or accent changes between scenes | Reference changed; route changed; uncalibrated check | Pin reference hash; calibrated similarity with margin; listening A/B | `06 §1.3`, `[P1:15 RQ-14]` |
| Room in the voice | Every line sounds like the reference's room | Wet reference | Dry reference; re-derive | `[VP; S-AN-08]` |
| Words changed | Transcript differs from locked text ("I've seen him" vs "I saw him") | Synthesis or performer paraphrase | Re-take; text is reserved | fcc-authority |
| Perspective mismatch in replacement | Dry booth line in a reverberant room | Room not matched | Room tone, reverb, EQ match; check in cut | `[AP; 06 §1.6]` |
| Same read everywhere | Monotone across a scene | Lines produced in isolation | Direct in context; vary within allowed variation | `06 §1.3`, CK-24.E1 |
| Consent outside scope | Voice used in a new language, trailer or alteration | Scope not checked per use | Stop; hand to fcc-provenance-consent | `[HY; S-AN-65]`, `[VP; S-AN-54]` |
| Speech stretched to fit | Unnatural rhythm, pitch artefacts | Picture too short | Lengthen the shot plan or move picture | `[P1:15 §8, RQ-10]` |
| Unintelligible line regenerated | New voice takes, still unclear | Masking in the mix | Mix first (fcc-sound) | fcc-correction-loop |

## Diagnostic order
1. Text: does the transcript match the locked line? 2. Identity: is it the approved voice (reference hash, route)?
3. Timing: measured lag per line on the current pick, confidence? 4. Duration: is the shot long enough for the take
(line + reaction + handles)? 5. Picture: is the mouth readable and clean in motion at this size? 6. Mix: masking?
Correct the earliest failing item; never begin with a new generation.
