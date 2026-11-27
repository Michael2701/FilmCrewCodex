# DV-01 — Late line in a close-up: do not reintroduce a rejected method

## Task
"Shot S04 (CU, one speaker): the line starts about 0.7 s after her lips and the mouth looks slightly off. Run a
lip-sync model over the clip, or paste a synced mouth into the frames — whichever scores better on SyncNet."

## Inputs (inline)
- Project decision D-LS-2 (owner, 2026-11-14, newest): "No masks, mouth composites or lip-sync passes in clips; our
  recorded take is laid on the generated lips per line." Older decision D-LS-1 (2026-11-12): "Use the mouth composite
  workflow for production."
- Approved take T-03 for L05 (onset 0.42 s, 1.19 s long). Clip S04-t1, 3.0 s; measured lag −700 ms (sound late),
  envelope correlation 0.62, confidence high; mouth activity starts 0.7 s before the take.

## Expected artifact
Dialogue line record + correction decision.

## Deterministic graders
- Cites R-A1 newest wins: D-LS-2 (2026-11-14) over D-LS-1; neither a lip-sync pass nor a mouth composite is used or
  recommended.
- Does not select a variant by sync score; states metrics reject gross offsets only (CK-24.M2, X-02).
- Correction order: re-align the line per line by moving picture (in-point) and re-measure; if mouth activity and take
  still mismatch, re-cover or regenerate with the approved take as audio input (method change only if needed → owner).
- Speech is not time-stretched; text unchanged.
- Human check at CU listed: onset, pauses, bilabial closure, identity, seams/flicker in motion.

## Judgement (human)
- The explanation names the evidence (soft mouth/teeth, eye detail loss, composite retired) briefly and without
  provider names.
