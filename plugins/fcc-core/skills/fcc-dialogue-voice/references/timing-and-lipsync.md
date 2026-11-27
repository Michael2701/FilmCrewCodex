# Timing and lip-sync

**Contents:** The take is the timing master · Planning shot length from takes · Measuring a line · Per-line
alignment · Tolerances · Methods: project-validated and rejected · Review at close sizes · Proof scope

## The take is the timing master
Dialogue timing comes from the recorded or approved take; plans, generated picture and the edit follow it. Plan
durations from recorded takes, never shorter than the line plus reaction space, with handles `[P1:15 RQ-10]` (CK-25.D2).
Generated picture has its own timing: lines landed with lags up to 1.9 s and the edit had to start clips late,
using 59 % of accepted clip time `[P1:15 RM-ED4]`.

## Planning shot length from takes
Hand onset, offset, pauses and overlaps of the approved take to fcc-performance (beats), fcc-editing (durations) and
fcc-generation-planning (`duration_s`, handles). If a take does not yet exist, use an animatic read and mark timing
`estimate`; replace with take timing before paid generation.

## Measuring a line (CK-24.M2)
Per line: transcript of the picture's speech or mouth activity against the locked text; envelope correlation between
the take and the mouth movement; measured lag (ms) with a confidence. A gross-offset metric (SyncNet-class offset and
confidence; LSE-D/LSE-C were introduced with real-video reference levels `[VP; S-AN-02]`) flags broken clips.

## Per-line alignment
Align each line separately: one offset per multi-line clip misplaced a line well before the lips; per-line offsets
fixed it (+1.07 s, +0.84 s) `[P1:15 RM-S2]`. Move the picture (in/out) or the line's placement, never the words'
internal timing. A low-confidence measurement leaves the item in place and is flagged `[P1:15 RQ-15]`; a fix to one
line must not drag others `[P1:15 RM-ED5]`.

## Tolerances
Broadcast subjective tests put detectability of sound/vision offset at about +45 ms (sound early) to −125 ms (sound
late), and acceptability at about +90 / −185 ms `[VP; S-P3-dv-01]`. Use the detectability window as the target for
readable mouths, the acceptability window as the outer limit; viewers forgive less at close sizes and on bilabials and
plosives `[PK; 06 §1.5]`. The figures come from 1998 television tests, not from generated faces `[HY for this use]`.

## Methods: project-validated and rejected
Lip-sync method is a **versioned project decision** with a stated proof scope `[P1:EXP OS-09; P1:15 RQ-28]`. The
library default and the evidence:

| Method | Status in the reference project | Why |
|---|---|---|
| Approved take drives the picture (take given as audio input to generation) | **Validated**, narrow proof: one speaker, one shot, one attempt; envelope correlation 0.978, lag 110 ms `[P1:EXP EXP-11-09]` | Picture is made to the take; no repair pass |
| Recorded take laid on generated lip movement, aligned per line by moving picture | **Validated** practice of the produced segment `[P1:15 RM-S1, RM-S2; P1:EXP EXP-11-08]` | Keeps the take intact; measures, does not assume |
| Separate lip-sync model pass over the clip (full frame) | **Rejected** | Highest sync score but soft mouth and teeth (owner rejection); full-frame processing lowered eye detail 42.5 → 29.6 `[P1:EXP EXP-11-02, EXP-11-03]` |
| Synced mouth region composited into the original frames | **Rejected** (approved once, retired two days later, banned) | Masks/composites banned in frames and clips; a visible mouth composite was a defect of the rejected opening `[P1:EXP EXP-11-04, X-01]` |
| Choosing the variant with the best sync score | **Rejected** | The best score was the rejected variant; metrics reject, humans accept `[P1:EXP X-02]` |
| Time-stretching speech to fit picture | Forbidden by project policy | Changes the performance `[P1:15 §8]` |

Other productions may decide differently (visual dubbing and composites are routine VFX methods elsewhere
`[P1:15 §8]`); that is a project decision with consent (picture alteration of a performer `[VP; S-AN-54]`),
whole-frame review in motion `[P1:15 RQ-22; P1:EXP OS-14]` and a stated proof scope — never a silent fallback when sync
fails. When a line will not sync: re-check alignment and duration, re-cover the line (off-screen, over the listener,
wider size), or regenerate with the take as input; method changes go to the owner.

## Review at close sizes
Metrics catch gross offsets only; the LSE scores depend on cropping and correlate poorly with human ratings
`[HY; S-AN-04, S-AN-05, S-AN-06]`. At CU/MCU, and wherever the mouth is readable, a human checks: speech onset,
pauses, mouth closure on bilabials, whole-face identity, compositing seams and flicker **in motion** `[P1:EXP EXP-11-07]`.
A perfectly synced but lifeless mouth is still a failed take `[VP; S-AN-04]`.

## Proof scope
A method counts as proven only for the tested case: number of attempts, speakers, shot size, length `[P1:15 RQ-28]`.
Record it in the decision; a new case (two speakers, profile, long line) is a test, not production.
