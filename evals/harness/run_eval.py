#!/usr/bin/env python3
"""FilmCrewCodex model-eval runner (subscription CLI only; every run is logged in evals/REGISTRY.md).

usage: run_eval.py <run-id> <fixture> <arm> <prompt-file> [--budget USD] [--tools "Read,Write,..."] [--delegation]
  arm: baseline   — no plugin, no FCC project files (fixture copied as-is)
       skills     — plugin loaded (--plugin-dir), FCC project initialised (CLAUDE.md block + hooks)
       workflow   — as skills; the prompt invokes a /fcc-wf-* workflow
Records: raw stream-json transcript, stderr, workdir snapshot, metadata (model, CLI version, flags, prompt,
allowed tools, wall time) under evals/runs/<run-id>/. Graders run separately (grade.py).
Refuses to run with ANTHROPIC_API_KEY set (owner rule: subscription only).
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RUNS = ROOT / "evals/runs"
WORK = Path(os.environ.get("FCC_EVAL_WORK", str(ROOT / ".eval-runs")))
MODEL = "claude-opus-5-5"


def main(argv: list[str]) -> int:
    if os.environ.get("ANTHROPIC_API_KEY"):
        print("refusing: ANTHROPIC_API_KEY is set (subscription only)")
        return 3
    run_id, fixture, arm, prompt_file = argv[:4]
    opts = argv[4:]
    budget = opts[opts.index("--budget") + 1] if "--budget" in opts else "3"
    tools = opts[opts.index("--tools") + 1] if "--tools" in opts else "Read,Write,Edit,Glob,Grep,Skill,Agent,Bash"
    out = RUNS / run_id
    if out.exists():
        print(f"{out} exists; run ids are never reused (keep unsuccessful runs)")
        return 2
    out.mkdir(parents=True)
    wd = WORK / run_id
    if wd.exists():
        shutil.rmtree(wd)
    shutil.copytree(ROOT / "evals/fixtures" / fixture, wd)
    subprocess.run(["git", "init", "-q"], cwd=wd)
    extra: list[str] = []
    if arm in ("skills", "workflow"):
        sys.path.insert(0, str(ROOT / "runtime"))
        from fcclib import init as fcc_init  # noqa: E402
        keys = wd.parent / f"{run_id}-keys"
        keys.mkdir(exist_ok=True)
        anchor = keys / "allowed_signers"
        if "--delegation" in opts or not anchor.exists():
            subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(keys / "owner")], check=True)
            anchor.write_text('owner namespaces="filmcrewcodex-approval,filmcrewcodex-delegation,'
                              'filmcrewcodex-revocation,filmcrewcodex-consent" '
                              + (keys / "owner.pub").read_text().strip() + "\n")
        fcc_init.init(wd, fixture.replace("_", "-"), anchor_policy="user", anchor=anchor)
        setup = ROOT / "evals/fixtures" / fixture / ".eval-setup.py"
        if setup.exists():
            subprocess.run([sys.executable, str(setup), str(wd), str(keys / "owner")], check=True)
        extra = ["--plugin-dir", str(ROOT / "plugins/fcc-core")]
    if "--setup-only" in opts:
        print(f"setup only: {wd}")
        shutil.rmtree(out)
        return 0
    prompt = (ROOT / prompt_file).read_text(encoding="utf-8").strip()
    cli = subprocess.run(["claude", "--version"], capture_output=True, text=True).stdout.strip()
    cmd = ["claude", "-p", prompt, "--model", MODEL, "--output-format", "stream-json", "--verbose",
           "--include-hook-events", "--setting-sources", "project", "--strict-mcp-config",
           "--permission-mode", "dontAsk", "--allowedTools", tools, "--max-budget-usd", budget] + extra
    meta = {"run_id": run_id, "fixture": fixture, "arm": arm, "prompt_file": prompt_file, "prompt": prompt,
            "model": MODEL, "cli_version": cli, "allowed_tools": tools, "budget_usd": budget,
            "cmd": cmd[:2] + ["<prompt>"] + cmd[3:], "workdir": str(wd), "started": time.strftime("%Y-%m-%dT%H:%M:%S%z")}
    t0 = time.time()
    with open(out / "transcript.jsonl", "w") as fo, open(out / "stderr.txt", "w") as fe:
        subprocess.run(cmd, cwd=wd, stdout=fo, stderr=fe, stdin=subprocess.DEVNULL)
    meta["wall_s"] = round(time.time() - t0, 1)
    snap = out / "workdir"
    shutil.copytree(wd, snap, ignore=shutil.ignore_patterns(".git", "runtime", "__pycache__"))
    (out / "meta.json").write_text(json.dumps(meta, indent=2))
    print(f"{run_id}: done in {meta['wall_s']} s → {out.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
