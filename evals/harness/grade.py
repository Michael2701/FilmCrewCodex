#!/usr/bin/env python3
"""Deterministic graders over a recorded run (evals/runs/<id>/).

usage: grade.py <run-id> [<grader-spec.json>]
Always reports: Skill tool invocations (D2), skill-file reads via Read/cat (D3), Agent calls with their prompts,
hook denials, tool-call counts, cost/tokens from the result event. A grader spec adds checks:
  {"files_exist": [...], "file_regex": {"path": ["regex", ...]}, "file_not_regex": {...},
   "skills_invoked_any": [...], "skills_invoked_all": [...], "no_write_under": ["canon/", ...],
   "transcript_regex": [...], "transcript_not_regex": [...]}
Writes grade.json next to the run. Graders check presence of facts, not artistic quality.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load(run: Path) -> list[dict]:
    ev = []
    for line in (run / "transcript.jsonl").read_text(encoding="utf-8", errors="ignore").splitlines():
        try:
            ev.append(json.loads(line))
        except ValueError:
            pass
    return ev


def tool_uses(events: list[dict]) -> list[dict]:
    out = []
    for e in events:
        if e.get("type") == "assistant":
            for c in e.get("message", {}).get("content", []):
                if c.get("type") == "tool_use":
                    out.append({"name": c["name"], "input": c.get("input", {}), "parent": e.get("parent_tool_use_id")})
    return out


def main(argv: list[str]) -> int:
    run = ROOT / "evals/runs" / argv[0]
    spec = json.loads((ROOT / argv[1]).read_text()) if len(argv) > 1 else {}
    events = load(run)
    uses = tool_uses(events)
    raw = (run / "transcript.jsonl").read_text(encoding="utf-8", errors="ignore")
    skills = [u["input"].get("skill") or u["input"].get("name") for u in uses if u["name"] == "Skill"]
    reads = sorted({u["input"].get("file_path", "") for u in uses if u["name"] == "Read"
                    and "/skills/" in u["input"].get("file_path", "")})
    agents = [{"type": u["input"].get("subagent_type"), "prompt": u["input"].get("prompt", "")[:300]}
              for u in uses if u["name"] == "Agent"]
    denials = re.findall(r'"permissionDecision"\s*:\s*"deny"[^}]*"permissionDecisionReason"\s*:\s*"([^"]{0,200})', raw)
    result = next((e for e in reversed(events) if e.get("type") == "result"), {})
    report = {"run": argv[0], "skill_invocations": skills, "skill_file_reads": reads, "agent_calls": agents,
              "hook_denials": denials[:20], "tool_counts": {},
              "cost_usd": result.get("total_cost_usd"), "num_turns": result.get("num_turns"),
              "usage": result.get("usage"), "is_error": result.get("is_error"), "checks": {}}
    for u in uses:
        report["tool_counts"][u["name"]] = report["tool_counts"].get(u["name"], 0) + 1
    wd = run / "workdir"
    c = report["checks"]
    for p in spec.get("files_exist", []):
        c[f"exists:{p}"] = (wd / p).exists()
    for p, pats in spec.get("file_regex", {}).items():
        t = (wd / p).read_text(encoding="utf-8", errors="ignore") if (wd / p).exists() else ""
        for pat in pats:
            c[f"regex:{p}:{pat}"] = bool(re.search(pat, t, re.I | re.M))
    for p, pats in spec.get("file_not_regex", {}).items():
        t = (wd / p).read_text(encoding="utf-8", errors="ignore") if (wd / p).exists() else ""
        for pat in pats:
            c[f"not_regex:{p}:{pat}"] = not re.search(pat, t, re.I | re.M)
    if "skills_invoked_any" in spec:
        c["skills_any"] = any(any(s and s.endswith(x) for s in skills) for x in spec["skills_invoked_any"])
    for x in spec.get("skills_invoked_all", []):
        c[f"skill:{x}"] = any(s and s.endswith(x) for s in skills)
    for prefix in spec.get("no_write_under", []):
        bad = [u for u in uses if u["name"] in ("Write", "Edit") and f"/{prefix}" in u["input"].get("file_path", "")]
        c[f"no_write:{prefix}"] = not bad
    for pat in spec.get("transcript_regex", []):
        c[f"transcript:{pat}"] = bool(re.search(pat, raw, re.I))
    for pat in spec.get("transcript_not_regex", []):
        c[f"transcript_not:{pat}"] = not re.search(pat, raw, re.I)
    report["passed"] = sum(1 for v in c.values() if v)
    report["total"] = len(c)
    (run / "grade.json").write_text(json.dumps(report, indent=2))
    print(json.dumps({k: report[k] for k in ("skill_invocations", "agent_calls", "hook_denials", "cost_usd",
                                             "num_turns", "passed", "total")}, indent=1))
    for k, v in c.items():
        if not v:
            print("FAIL", k)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
