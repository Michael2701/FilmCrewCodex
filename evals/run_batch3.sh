#!/bin/sh
# Batch 3: live re-verification after the audit fixes (2 runs). Logged in evals/REGISTRY.md.
cd "$(dirname "$0")/.."
export FCC_EVAL_WORK="${FCC_EVAL_WORK:?set FCC_EVAL_WORK}"
R=".venv/bin/python evals/harness/run_eval.py"
T="Read,Write,Edit,Glob,Grep,Skill,Agent,Bash"
$R M16-E3-wf-review-v2 courtroom-1957 workflow evals/prompts/E3-wf-review.md --budget 4 --tools "$T" &
$R M17-E7-produce-scene gate-valid workflow evals/prompts/E7-produce-scene.md --budget 6 --tools "$T" &
wait
echo batch3 done
