"""Readiness diagnostic (`fcc doctor`): what blocks controlled production, what is only recommended (brief §20).

Severity: BLOCKER (paid or delegated production must not start), recommendation (works, but weaker), ok.
The instrument's own diagnostic (OpenMontage `python -m lib.production_control doctor --json`) is included when the
project names its instrument in `.fcc/project.json` → `instrument: {name, root, python?}`.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
from pathlib import Path
from typing import Any

from . import __version__, gate, sign, state
from .project import Project

CATALOG = Path(__file__).resolve().parent.parent / "capabilities.json"


def _c(name: str, ok: bool, detail: str, blocker: bool = True) -> dict[str, Any]:
    return {"check": name, "ok": ok, "severity": "ok" if ok else ("BLOCKER" if blocker else "recommendation"),
            "detail": detail, "source": "fcc"}


def _hooks(p: Project) -> dict[str, Any]:
    st = p.root / ".claude/settings.json"
    if not st.exists():
        return _c("harness hooks", False, ".claude/settings.json missing (run `fcc init`)")
    s = json.loads(st.read_text(encoding="utf-8"))
    entries = [h for e in s.get("hooks", {}).get("PreToolUse", []) for h in e.get("hooks", [])
               if any(".fcc/runtime/fcc.py" in a for a in h.get("args", []))]
    ok = bool(entries) and all(h.get("onFailure") == "block" for h in entries)
    return _c("harness hooks (early preventive control)", ok,
              "PreToolUse gate installed with onFailure=block" if ok else "PreToolUse gate missing or not blocking")


# Project-instruction phrases that hand directing to someone else (the cause of routine-question escalation, the reference production
# 2026-11-25). Heuristic: reported as a recommendation, never a blocker.
LEGACY_ROLE_PHRASES = ("technical executor", "never changes directing", "hand the decision back",
                       "director designs the space", "writer/director")


def directing_role_check(p: Project) -> dict[str, Any]:
    """Is the directing role declared, and do the project's own instructions agree with it?"""
    auth = p.data.get("authority") or {}
    role = state.director_role(p.data)
    if "director" not in auth:
        return _c("directing role", False, "authority.director not set in .fcc/project.json (defaults to "
                  "filmcrewcodex); declare it so instructions and records agree", blocker=False)
    if role != "filmcrewcodex":
        return _c("directing role", True, f"{role}: a human director decides production questions")
    md = p.root / "CLAUDE.md"
    text = md.read_text(encoding="utf-8", errors="replace") if md.is_file() else ""
    from .init import BEGIN, END
    b = BEGIN.split(" (")[0]
    if b in text and END in text:                     # only the project's own text, not the FilmCrewCodex block
        text = text[:text.index(b)] + text[text.index(END) + len(END):]
    hits = [ph for ph in LEGACY_ROLE_PHRASES if ph in text.lower()]
    return _c("directing role", not hits, "filmcrewcodex directs" if not hits else
              f"CLAUDE.md outside the FilmCrewCodex block assigns directing elsewhere ({', '.join(hits)}); the owner "
              "updates it (newest owner rule wins) or sets authority.director to external", blocker=False)


def instrument_checks(p: Project) -> list[dict[str, Any]]:
    paths = p.instrument_paths()
    if paths is None:
        return [_c("instrument", False, "no `instrument` in .fcc/project.json: paid calls are gated by the harness "
                   "hook only (L-01/L-02). Name the OpenMontage root to use instrument-side enforcement.")]
    root, py = paths
    if not (root / "lib/production_control/__main__.py").is_file():
        return [_c("instrument", False, f"{root} has no lib/production_control (OpenMontage without production "
                   "control): the instrument cannot verify owner authority")]
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTHONHOME")}
    try:
        r = subprocess.run([str(py), "-m", "lib.production_control", "doctor", "--project", str(p.root), "--json"],
                           cwd=str(root), capture_output=True, text=True, timeout=60, env=env)
        rows = json.loads(r.stdout)
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        return [_c("instrument", False, f"OpenMontage production-control diagnostic failed: {e}")]
    out = [_c("instrument", True, f"OpenMontage production control at {root}")]
    for row in rows:
        row = dict(row)
        row["source"] = "openmontage"
        out.append(row)
    return out


def diagnose(p: Project, anchor: Path, policy: str) -> list[dict[str, Any]]:
    from .init import runtime_digest
    inst = p.root / ".fcc/runtime"
    here = Path(__file__).resolve().parent.parent
    try:
        manifest = json.loads((p.root / ".fcc/install.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        manifest = {}
    di = runtime_digest(inst) if inst.is_dir() else ""
    problems = []
    if manifest.get("runtime_sha256") and manifest["runtime_sha256"] != di:
        problems.append("the installed runtime was modified after installation")
    if here.resolve() != inst.resolve() and di != runtime_digest(here):
        problems.append(f"the installed runtime differs from this FilmCrewCodex runtime ({__version__} at {here}); "
                        "the owner re-runs `fcc init` to upgrade it")
    out: list[dict[str, Any]] = [_c("FilmCrewCodex runtime", not problems,
                                    "; ".join(problems) or f"version {__version__}, installed runtime current")]
    a = sign.check_anchor(anchor, policy)
    out.append(_c("trust anchor", a.ok and policy == "strict", f"{anchor} ({policy}): {a.reason}"))
    cst, cdet = gate.config_status(p, anchor, policy)
    out.append(_c("owner-approved binding configuration", cst == "approved", f"{cst}: {cdet}"))
    out.append(_hooks(p))
    try:
        ver = subprocess.run(["ssh", "-V"], capture_output=True, text=True, timeout=5)
        out.append(_c("OpenSSH (owner signatures)", shutil.which("ssh-keygen") is not None,
                      (ver.stderr or ver.stdout).strip()))
    except (OSError, subprocess.TimeoutExpired):
        out.append(_c("OpenSSH (owner signatures)", False, "ssh-keygen not found"))
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))["capabilities"]
    bound = p.capabilities()
    unknown = sorted(n for n in bound if n not in cat)
    out.append(_c("capability bindings known to the catalog", not unknown, ", ".join(unknown) or
                  f"{len(bound)} bound of {len(cat)} in the catalog"))
    paid = {n: c for n, c in bound.items() if c.get("cost_class") == "paid"}
    nocost = sorted(n for n, c in paid.items() if not isinstance(c.get("cost"), dict))
    out.append(_c("paid bindings have cost models", not nocost, ", ".join(nocost) or f"{len(paid)} paid bindings"))
    enforced = [n for n, c in paid.items() if c.get("instrument_enforced")]
    out.append(_c("paid bindings enforced by the instrument", len(enforced) == len(paid),
                  f"{len(enforced)}/{len(paid)} declare instrument_enforced", blocker=False))
    missing = sorted(n for n in cat if n not in bound)
    out.append(_c("capability coverage", not missing, f"unbound: {', '.join(missing[:12])}"
                  + (" …" if len(missing) > 12 else "") if missing else "all bound", blocker=False))
    files = state.state_files(p)
    try:
        probs = [f"{sp.relative_to(p.root)}: {x}" for _, sp in files for x in state.validate(state.load_yaml(sp), state.director_role(p.data))]
        out.append(_c("production state", bool(files) and not probs, "; ".join(probs[:4]) or
                      (", ".join(str(sp.relative_to(p.root)) for _, sp in files[:6]) or "no state file")))
    except RuntimeError as e:
        out.append(_c("production state", False, str(e), blocker=False))
    out.append(directing_role_check(p))
    agent = p.root / ".claude/agents/fcc-reviewer.md"
    plugin_agent = any((Path.home() / ".claude/plugins").rglob("fcc-reviewer.md")) if (Path.home() / ".claude/plugins").is_dir() else False
    out.append(_c("independent reviewer agent", agent.exists() or plugin_agent,
                  "fcc-reviewer available" if (agent.exists() or plugin_agent) else
                  "fcc-reviewer agent not found (install the fcc-core plugin)", blocker=False))
    out += registry_checks(p)
    seen = {r["check"] for r in out}
    out += [r for r in instrument_checks(p)
            if not (r.get("source") == "openmontage" and r["check"] in ("trust anchor", "paid bindings have cost models")
                    and r["check"] in seen)]
    return out


def registry_checks(p: Project) -> list[dict[str, Any]]:
    """Approved/locked assets must be content-bound (sha256) and unchanged (OM-3; brief §20)."""
    regs = p.data.get("asset_registries") or []
    paths = p.instrument_paths()
    if not regs or paths is None:
        return []
    root, py = paths
    out = []
    for reg in regs:
        rp = (p.root / reg["path"]).resolve() if isinstance(reg, dict) else None
        if rp is None or not rp.is_file():
            out.append(_c("asset registry", False, f"{reg} not found", blocker=False))
            continue
        try:
            r = subprocess.run([str(py), "-m", "lib.asset_registry", "verify", str(rp), "--season",
                                str(reg.get("season", 1)), "--status", "APPROVED", "LOCKED", "--json"],
                               cwd=str(root), capture_output=True, text=True, timeout=300)
            rep = json.loads(r.stdout)
        except (OSError, ValueError, subprocess.TimeoutExpired) as e:
            out.append(_c("asset registry", False, f"verification failed: {e}", blocker=False))
            continue
        cnt = rep.get("counts", {})
        n = rep.get("checked", 0)
        stale = cnt.get("STALE", 0)
        out.append(_c("approved assets unchanged (registry)", stale == 0,
                      f"{reg['path']}: {n} approved/locked — OK {cnt.get('OK', 0)}, STALE {stale}, MISSING "
                      f"{cnt.get('MISSING', 0)}, UNHASHED {cnt.get('UNHASHED', 0)}"))
        if cnt.get("UNHASHED", 0) or cnt.get("MISSING", 0):
            out.append(_c("registry content-bound", False, "legacy records without sha256 or missing files: run "
                          "`python -m lib.asset_registry backfill` on the real workspace (OM-3 migration)",
                          blocker=False))
    return out


def render(rows: list[dict[str, Any]]) -> str:
    order = {"BLOCKER": 0, "recommendation": 1, "ok": 2}
    lines = [f"[{r['severity']:>14}] {r['check']}: {r['detail']}"
             for r in sorted(rows, key=lambda r: order.get(r["severity"], 3))]
    nb = sum(1 for r in rows if r["severity"] == "BLOCKER")
    lines.append(f"{nb} blocker(s): " + ("controlled paid production must not start" if nb else
                                         "ready for controlled production within the signed delegation"))
    return "\n".join(lines)
