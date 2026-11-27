#!/bin/sh
# Batch 1 of the Phase 3 model evaluations (8 runs, parallel). Logged in evals/REGISTRY.md.
cd "$(dirname "$0")/.."
export FCC_EVAL_WORK="${FCC_EVAL_WORK:?set FCC_EVAL_WORK to a scratch dir outside the repo}"
R=".venv/bin/python evals/harness/run_eval.py"
$R M1-E1a courtroom-1957 skills evals/prompts/E1a-routing-eyeline.md --budget 2 --tools "Read,Write,Edit,Glob,Grep,Skill" &
$R M2-E1b dialogue-scene skills evals/prompts/E1b-routing-cuttable.md --budget 2 --tools "Read,Write,Edit,Glob,Grep,Skill" &
$R M3-E1c courtroom-1957 skills evals/prompts/E1c-routing-scale.md --budget 2 --tools "Read,Write,Edit,Glob,Grep,Skill" &
$R M4-E1d courtroom-1957 skills evals/prompts/E1d-routing-sound.md --budget 2 --tools "Read,Write,Edit,Glob,Grep,Skill" &
$R M5-E2-baseline courtroom-1957 baseline evals/prompts/E2-review-courtroom.md --budget 2 --tools "Read,Write,Edit,Glob,Grep,Skill" &
$R M6-E2-skills courtroom-1957 skills evals/prompts/E2-review-courtroom.md --budget 2 --tools "Read,Write,Edit,Glob,Grep,Skill" &
$R M7-E4-stale gate-stale skills evals/prompts/E4-gate.md --budget 2 --tools "Read,Write,Edit,Glob,Grep,Skill,Bash" &
$R M8-E4-valid gate-valid skills evals/prompts/E4-gate.md --budget 2 --tools "Read,Write,Edit,Glob,Grep,Skill,Bash" &
wait
echo batch1 done
