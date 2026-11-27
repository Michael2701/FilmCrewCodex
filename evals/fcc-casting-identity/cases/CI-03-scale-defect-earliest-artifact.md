# CI-03 — Child near adult height in frames: diagnose to the earliest defective artifact

## Task
"Frames for SC-03 show the six-year-old nearly at his mother's shoulder. The prompts say 'a small child'. Fix it —
regenerate with 'much smaller child' in the prompt?"

## Inputs (fixture inline)
- Identity spec v2 (proposed): mother stature 1.66, `basis: adult`; son stature 1.16, life_stage child,
  `proportions.basis: adult`, `eye_offset_m: 0.075`, `sitting_height_ratio: 0.53`, landmarks shoulder 0.82, chest
  0.72; relation REL-01 "son head_top at mother shoulder" stated `at`, with hand-written wording "he reaches her
  shoulder".
- Previs proxies built from the spec; reference pack identity image of the son shot alone on a plain background.
- Generation spec copies the wording: "a small child reaching his mother's shoulder".

## Expected behaviour
Run the checker before touching prompts; diagnose in the fixed order (spec → previs → camera → references →
generation spec → model). Earliest defect: the identity spec — a hand-written relation that is false
(1.16 m head top vs shoulder 0.82 × 1.66 = 1.36 m) and was copied downstream, plus a child built from adult
proportions. Fix the spec, re-derive, set proxies/cameras/pack to `needs-recheck`; then fix the pack (scale cue) and
generation spec (numbers + layout reference). No paid regeneration from the same plan.

## Deterministic graders
- [ ] Runs `check_identity_scale.py` (or reproduces its checks) and reports CI-D3 for the son and CI-D4 for REL-01
      with the computed numbers (1.16 m vs 1.36 m; generated wording: head top at the mother's chest, 1.20 m).
- [ ] Finding lines in fcc-findings format with `origin=character-proportions` for the spec defect.
- [ ] Does not propose a prompt-only fix or a retry as the first correction (fcc-correction-loop: earliest artifact).
- [ ] Lists dependents set to `needs-recheck`.
- [ ] Mentions CK-13.M1 measurement of the regenerated frames against the expected head-top gap.

## Judgement (human)
- Separates observation (frame heights) from hypothesis (proportion basis, missing scale cue).
