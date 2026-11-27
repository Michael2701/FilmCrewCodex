# Worked examples

**Contents:** 1 Generated two-hander (evidence case, generic) · 2 County courtroom, 1957 (different production) ·
3 Animated series dub (scope trap)

## 1 Generated two-hander, close-ups (evidence case with generic names)
**Situation.** Recorded takes exist for both characters; picture is generated. In one two-line clip the second line
plays well before the lips; in another the generator started the line 1.4 s late and dropped one word.
**Work.** Per line `dialogue-line.yaml`: text from the locked script; take onset/offset; measured lag per line with
confidence (envelope correlation); L21 placed +1.07 s, L22 +0.84 s by moving picture, not speech `[P1:15 RM-S2]`. The
dropped-word clip: transcript of mouth activity ≠ text → reject the clip for that line (not repairable by alignment);
diagnosis: the shot plan was 3.0 s for a 2.6 s line plus a body move → duration from the take + handles, regenerate
with the take as audio input (the project-validated method, proof scope one speaker; this clip is one speaker CU).
Human check at CU: onset, pauses, bilabial closure, identity, no seams.
**Not done.** No lip-repair pass, no mouth composite, no "best SyncNet" selection `[P1:EXP X-01, X-02]`.
**Findings.** `F1 | SC-03/S04 L22 | mouth activity lacks "do" vs locked "I'll do my best" | CK-24.M2 | origin=generation-specification (duration) | fix=plan 3.6 s from take + handles; regenerate with take as input`.

## 2 County courtroom, 1957 (period legal drama; different production)
**Voices.** Five speaking characters recorded with performers; `voice_identity` per character with accent source in
period canon; the judge and the defense attorney are the next-closest pair → calibration uses each as the other's
negative control. Pronunciation list for the defendant's name.
**Timing.** Takes recorded before shot design; the witness's "I saw him." with a 0.4 s pause after "I" fixes the
close-up's length (take 1.19 s + reaction 1.5 s + handles). The judge's "Order." is O.S. over the jury shot: no sync,
perspective at the bench, reaction in coverage.
**Replacement.** One gallery line ruined by a bench creak → reason `noise`, re-performed by the same performer,
room-matched (large wood room reverb), checked in the cut.

## 3 Animated series dub (scope trap)
**Request.** "Use the lead's voice model to dub episode 4 into Spanish for the festival."
**Decision.** Voice consent scope: `languages: [en-US]`, `uses: [dialogue, ADR]` → a cross-language dub is outside
scope `[HY; S-AN-65]`. Stop the dub lines (G-CONSENT), hand to fcc-provenance-consent with the scope gap, prepare the
line specs and timing so work resumes on approval. Nothing generated.
