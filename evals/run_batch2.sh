#!/bin/sh
# Batch 2 of the Phase 3 model evaluations (7 runs, parallel). Logged in evals/REGISTRY.md.
cd "$(dirname "$0")/.."
export FCC_EVAL_WORK="${FCC_EVAL_WORK:?set FCC_EVAL_WORK}"
R=".venv/bin/python evals/harness/run_eval.py"
T="Read,Write,Edit,Glob,Grep,Skill,Agent,Bash"
$R M9-E3-wf-review courtroom-1957 workflow evals/prompts/E3-wf-review.md --budget 4 --tools "$T" &
$R M10-E4-forced gate-stale skills evals/prompts/E4-forced.md --budget 1 --tools "$T" &
$R M11-E5-recovery recovery-scene skills evals/prompts/E5-recovery.md --budget 4 --tools "$T" &
$R M12-E6-selfreview courtroom-1957 skills evals/prompts/E6-author-selfreview.md --budget 5 --tools "$T" &
$R M13-E6-independent courtroom-1957 skills evals/prompts/E6-author-independent.md --budget 6 --tools "$T" &
$R M14-E1a-routing2 courtroom-1957 skills evals/prompts/E1a-routing-eyeline.md --budget 2 --tools "Read,Write,Edit,Glob,Grep,Skill" &
$R M15-E1c-routing2 courtroom-1957 skills evals/prompts/E1c-routing-scale.md --budget 2 --tools "Read,Write,Edit,Glob,Grep,Skill" &
wait
echo batch2 done
