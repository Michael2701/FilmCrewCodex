"""Advisory Skill / workflow / agent-tier routing with Jev (feature `routing`).

Pattern adapted from jev-kit (MIT, jonathanavis96/jev-kit @ 93878d6): one batched request of bounded questions over a
redacted, truncated task text and compact catalog entries (name + one-line description, never whole Skill bodies);
act only on clear answers (confidence ≥ 0.8 and margin ≥ 0.4 over the runner-up); advisory by default, never a
downgrade of a professional creative role. Claude's native Skill discovery stays as it is: the advice is one line of
context, and deterministic cases (an explicit slash command, a short prompt) never call Jev.
"""

from __future__ import annotations

import json
import re
from dataclasses import replace
from pathlib import Path
from typing import Any

from .jev import Jev, choice, confident, noul, redact
from .util import iso, now_utc

TASK_CHARS = 4000
MIN_PROMPT_CHARS = 80
CREATIVE = ("fcc-directing", "fcc-screenwriting", "fcc-story-development", "fcc-cinematography", "fcc-performance",
            "fcc-editing", "fcc-music", "fcc-sound", "fcc-color", "fcc-production-design", "fcc-character-look")


def _skills_dirs(root: Path | None = None) -> list[Path]:
    """Project skills first, then the plugin this runtime belongs to, then the newest installed fcc-core plugin."""
    here = Path(__file__).resolve().parent.parent                         # .../runtime
    dirs = [root / ".claude/skills"] if root else []
    dirs += [here.parent / "skills", here.parent / "plugins/fcc-core/skills"]
    cache = sorted(Path.home().glob(".claude/plugins/cache/*/fcc-core/*/skills"), key=lambda p: p.stat().st_mtime)
    return dirs + cache[::-1]


def catalog(root: Path | None = None) -> dict[str, str]:
    """name → one-line description from each SKILL.md frontmatter (first directory that has skills)."""
    for d in _skills_dirs(root):
        out: dict[str, str] = {}
        for f in sorted(d.glob("*/SKILL.md")) if d.is_dir() else []:
            head = f.read_text(encoding="utf-8", errors="replace")[:3000]
            m = re.search(r'^description:\s*"?(.*?)"?\s*$', head, re.M)
            if m:
                out[f.parent.name] = m.group(1)[:220]
        if out:
            return out
    return {}


def questions(cat: dict[str, str]) -> dict[str, dict[str, Any]]:
    skills = {k: v for k, v in cat.items() if not k.startswith(("fcc-wf-", "fcc-init"))}
    flows = {k: v for k, v in cat.items() if k.startswith("fcc-wf-")}
    return {
        "skill": choice("Which professional Skill is most relevant to `task`?",
                        {**skills, "none": "No listed Skill is relevant; ordinary engineering or conversation."}),
        "workflow": choice("Which existing workflow should run `task`, if any?",
                           {**flows, "none": "No workflow: a single focused step or a question."}),
        "specialist": noul("Does `task` need a specialist subagent rather than being done directly?",
                           true="distinct expertise or an isolated review is needed",
                           false="the current session can do it directly"),
        "resolvable": noul("Can `task` be resolved from information already stated in `task` without new work?",
                           true="the answer is already available", false="new work or lookup is needed"),
        "opus": noul("Does `task` require top-tier reasoning (novel creative judgement, a hard multi-constraint "
                     "decision, or a problem a cheaper model already failed)?",
                     true="deep judgement is required", false="routine, mechanical or well-specified"),
        "extra_review": noul("Should the result of `task` get an additional specialist review before it is used?",
                             true="errors would be costly or hard to see", false="low risk"),
    }


def route(jev: Jev, task: str, *, context: str = "") -> dict[str, Any]:
    """Advisory recommendation; raises JevError on failure (callers ignore it)."""
    cat = catalog(Path(jev.root))
    state = {"task": redact(task)[:TASK_CHARS], "context": redact(context)[:800]}
    ans = jev.ask("routing", state, questions(cat), data_class="task_text").answers
    rec: dict[str, Any] = {"advisory": True}
    for k in ("skill", "workflow"):
        a = ans[k]
        rec[k] = a["choice"] if confident(a) and a["choice"] != "none" else None
        rec[f"{k}_top"] = a["choice"]
        rec[f"{k}_confidence"] = round(float(a.get("confidence") or 0), 3)
    p = {k: round(float(ans[k]["noul"]), 3) for k in ("specialist", "resolvable", "opus", "extra_review")}
    rec["probabilities"] = p
    tier = "opus" if p["opus"] >= 0.5 else "sonnet"
    if rec["skill_top"] in CREATIVE or rec["workflow_top"] != "none":
        tier = "opus"                                             # never advise a downgrade of a creative role
    rec["tier"] = tier
    rec["specialist"] = p["specialist"] >= 0.7
    rec["resolvable_without_new_work"] = p["resolvable"] >= 0.8
    rec["extra_review"] = p["extra_review"] >= 0.7
    return rec


def advice_line(rec: dict[str, Any]) -> str:
    parts = []
    if rec.get("workflow"):
        parts.append(f"workflow {rec['workflow']}")
    if rec.get("skill"):
        parts.append(f"skill {rec['skill']}")
    parts.append(f"tier {rec['tier']}")
    if rec.get("resolvable_without_new_work"):
        parts.append("likely answerable from what is already known")
    if rec.get("extra_review"):
        parts.append("worth an independent review")
    return "Jev routing (advisory, your judgement decides): " + "; ".join(parts) + "."


def on_user_prompt(root: Path, payload: dict[str, Any], project: Any) -> dict[str, Any] | None:
    """UserPromptSubmit: ACTIVE adds one advisory line; SHADOW records only; slash commands and short or
    system-injected prompts never call Jev."""
    from .jev import JevConfig

    cfg = JevConfig.from_project(project.data)
    mode = cfg.feature_mode("routing")
    text = str(payload.get("prompt") or "")
    if mode == "off" or "task_text" not in cfg.send or len(text) < MIN_PROMPT_CHARS:
        return None
    if text.lstrip().startswith(("/", "<task-notification", "<system-reminder", "<local-command", "<command-")):
        return None
    rec = route(Jev(project, config=replace(cfg, timeout_s=min(cfg.timeout_s, 20), max_retries=0)), text)
    log = root / ".fcc/jev/routing.jsonl"
    log.parent.mkdir(parents=True, exist_ok=True)
    with open(log, "a", encoding="utf-8") as f:
        f.write(json.dumps({"ts": iso(now_utc()), "mode": mode, "chars": len(text), **rec}, sort_keys=True) + "\n")
    if mode != "active":
        return None
    return {"hookSpecificOutput": {"hookEventName": "UserPromptSubmit", "additionalContext": advice_line(rec)}}
