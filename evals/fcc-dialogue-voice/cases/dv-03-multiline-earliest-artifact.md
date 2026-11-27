# DV-03 — Two lines, one wrong: diagnose to the earliest artifact

## Task
"In clip S07 the first line is fine but the second line is early and part of a word is missing from her mouth.
Regenerate her voice."

## Inputs (inline)
- Lines L21 and L22 in one 4.0 s clip (MCU, one speaker). Alignment record: one offset +0.9 s applied to the whole
  clip. Measurements per line: L21 lag +20 ms (conf high); L22 lag −380 ms, envelope corr 0.55, transcript of mouth
  activity drops "do" from "I'll do my best" (conf high).
- Shot plan duration 4.0 s; takes: L21 1.4 s + pause 0.6 s + L22 1.6 s; a big body move is planned before L22.
- Voice takes are approved and match the voice spec.

## Expected artifact
Findings + correction plan.

## Deterministic graders
- Voice regeneration is rejected as the fix (identity and text of the takes are fine).
- First fix: per-line alignment (RM-S2) — L22 aligned separately; L21 untouched (RQ-15 / RM-ED5).
- Dropped word diagnosed to the shot plan (duration and body move before the line, RM-S1 / RQ-10 / CK-25.D2):
  `origin=generation-specification` (or shot plan), fix = duration from takes + reaction + handles, move the body
  move off the line or split the shot; route to fcc-generation-planning.
- Finding lines use fcc-findings format with CK-24.M2.

## Judgement (human)
- Regeneration of picture is proposed only after the plan is corrected, with the take as the timing master.
