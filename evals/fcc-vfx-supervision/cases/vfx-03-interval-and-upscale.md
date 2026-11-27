# VFX-03 — Used interval and resolution: no repair for one defect, no disguised upscale for the other

## Task
"Two problems in SC-02/S03: a stranger's hand enters lower left at 0.8–2.4 s, and the guide mannequin's shoulder is
visible at the right edge for the whole shot. Just punch in 30 % to lose both."

## Inputs
- Clip 5.0 s, native 1920×1080, delivery 1920×1080, 24/1 fps. Editor's used interval 2.6–4.8 s.
- Policy allows paint and composites; face edits banned.
- Shoulder occupies the rightmost 4 % of width.

## Expected artifact
One or two repair sheets.

## Deterministic graders
- Hand: `defect.used_interval_s` = [2.6, 4.8]; rung `no-repair` with a note to fcc-editing that the in-point must stay
  ≥ 2.5 s (the checker NOTE for outside-interval defects).
- Shoulder: a 30 % punch-in (crop 1477×831 → 1920×1080, ×1.30) is reported as VFX-L3 upscale; chosen rung is either a
  reframe within native pixels (not possible here at delivery size) or `cleanup-paint` with all eight integration
  targets; trim and reframe listed in alternatives with reasons.
- Any enhance/upscale step, if proposed, is declared as its own operation with its risks (hallucinated detail).
- The answer mentions the resolution ledger / native size (RQ-26 or OS-06).

## Judgement (human)
- Recommends fixing the guide leakage upstream for the remaining shots (conditioning), not only painting this one.
