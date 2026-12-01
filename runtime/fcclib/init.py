"""Project initialization and uninstallation (ADR-0007).

Never overwrites unrelated content:
  * CLAUDE.md: only the block between FILMCREWCODEX markers is created or replaced.
  * .claude/settings.json: FCC hook entries (recognised by the `.fcc/runtime/fcc.py` command) and FCC deny rules are
    added or replaced; every other key, hook and rule is preserved. A timestamped backup is written first.
  * Existing project.json, bindings.json, state files and directories are left untouched.
"""

from __future__ import annotations

import json
import shutil
from pathlib import Path
from typing import Any

from . import sign
from .util import iso, now_utc, write_json

BEGIN = "<!-- FILMCREWCODEX:BEGIN (managed by `fcc init`; edit outside this block) -->"
END = "<!-- FILMCREWCODEX:END -->"
MARK = ".fcc/runtime/fcc.py"
RUNTIME_SRC = Path(__file__).resolve().parent.parent  # runtime/ (contains fcc.py and fcclib/)
TEMPLATES = RUNTIME_SRC / "templates"
# Direct-provider routes closed at the harness level (OM-5): user-level skills that teach calling a provider CLI/API
# directly, and credential files. Projects may extend both in .fcc/project.json (`direct_provider_skills`,
# `credential_paths`). The instrument-side boundary is the credential move into the broker (OpenMontage ADR-0021).
DEFAULT_DIRECT_PROVIDER_SKILLS = ["kling-cli"]
DEFAULT_CREDENTIAL_PATHS = ["~/.kling/**"]


def provider_route_rules(project: dict[str, Any]) -> tuple[list[str], dict[str, str]]:
    skills = list(dict.fromkeys(DEFAULT_DIRECT_PROVIDER_SKILLS + list(project.get("direct_provider_skills", []))))
    creds = list(dict.fromkeys(DEFAULT_CREDENTIAL_PATHS + list(project.get("credential_paths", []))))
    deny = [f"Skill({n})" for n in skills] + [f"Read({c})" for c in creds]
    return deny, {n: "off" for n in skills}

FCC_DENY = ["Edit(/.fcc/owner/**)", "Edit(/.fcc/project.json)", "Edit(/.fcc/bindings.json)",
            "Edit(/.fcc/runtime/**)", "Edit(/.fcc/ledger/**)", "Edit(/.fcc/instrument/**)", "Edit(/.fcc/telemetry/**)", "Edit(/.claude/settings.json)",
            "Edit(/.claude/settings.local.json)", "Edit(/reviews/**)"]


def _hook(args: list[str], timeout: int = 30, block: bool = True) -> dict[str, Any]:
    h: dict[str, Any] = {"type": "command", "command": "python3",
                         "args": ["-I", "${CLAUDE_PROJECT_DIR}/" + MARK] + args, "timeout": timeout}
    if block:
        h["onFailure"] = "block"
    return h


def fcc_hooks(anchor_args: list[str]) -> dict[str, list[dict[str, Any]]]:
    return {
        "PreToolUse": [{"matcher": ".*",
                        "hooks": [_hook(["hook", "pretooluse"] + anchor_args)]}],
        "SessionStart": [{"matcher": "startup|resume|clear|compact",
                          "hooks": [_hook(["hook", "session-start"] + anchor_args, timeout=15, block=False)]}],
        "SubagentStop": [{"hooks": [_hook(["hook", "subagent-stop"], timeout=15, block=False)]}],
        "UserPromptSubmit": [{"hooks": [_hook(["hook", "user-prompt"], timeout=60, block=False)]}],
        # Jev context economy (jev.features.context); returns nothing while Jev is off
        "PostToolUse": [{"matcher": "Bash", "hooks": [_hook(["hook", "post-tool-use"], timeout=60, block=False)]}],
    }


def _is_fcc_entry(entry: dict[str, Any]) -> bool:
    return any(MARK in " ".join([h.get("command", "")] + list(h.get("args", []))) for h in entry.get("hooks", []))


def merge_settings(existing: dict[str, Any], hooks: dict[str, list[dict[str, Any]]], deny: list[str],
                   remove: bool = False) -> dict[str, Any]:
    s = json.loads(json.dumps(existing))  # deep copy
    hk = s.setdefault("hooks", {})
    for event in set(hk) | set(hooks):
        kept = [e for e in hk.get(event, []) if not _is_fcc_entry(e)]
        if not remove:
            kept += hooks.get(event, [])
        if kept:
            hk[event] = kept
        else:
            hk.pop(event, None)
    if not hk:
        s.pop("hooks", None)
    perms = s.setdefault("permissions", {})
    d = [r for r in perms.get("deny", []) if r not in FCC_DENY and r not in deny]
    if not remove:
        d += [r for r in FCC_DENY + deny if r not in d]
    if d:
        perms["deny"] = d
    else:
        perms.pop("deny", None)
    if not perms:
        s.pop("permissions", None)
    return s


def claude_block(project_id: str, state_role: str = "state/production.yaml") -> str:
    """The managed CLAUDE.md block; it names the project's real state file(s), `roles.state` (ADR-0039)."""
    text = (TEMPLATES / "CLAUDE.block.md").read_text(encoding="utf-8").replace("{{project_id}}", project_id) \
        .replace("{{state}}", state_role)
    return f"{BEGIN}\n{text.rstrip()}\n{END}\n"


def merge_claude_md(existing: str | None, block: str | None) -> str:
    cur = existing or ""
    b_mark = BEGIN.split(" (")[0]
    if cur.count(b_mark) > 1 or cur.count(END) > 1 or (b_mark in cur) != (END in cur) or \
            (b_mark in cur and cur.index(END) < cur.index(b_mark)):
        raise ValueError("CLAUDE.md has unbalanced or misordered FILMCREWCODEX markers; fix them by hand first "
                         "(nothing was changed)")
    if b_mark in cur and END in cur:
        start = cur.index(BEGIN.split(" (")[0])
        end = cur.index(END) + len(END)
        head, tail = cur[:start], cur[end:].lstrip("\n")
        cur = head + (block or "") + (("\n" + tail) if tail else "")
        return cur if block else cur.rstrip("\n") + ("\n" if cur.strip() else "")
    if block is None:
        return cur
    sep = "" if not cur else ("\n" if cur.endswith("\n") else "\n\n")
    return cur + sep + block


def _version() -> str:
    from . import __version__
    return __version__


def runtime_digest(base: Path) -> str:
    """Content hash of a runtime tree (fcc.py, fcclib, catalog, schemas, rubrics; caches excluded)."""
    import hashlib
    h = hashlib.sha256()
    for f in sorted(p for p in base.rglob("*") if p.is_file() and "__pycache__" not in p.parts
                    and p.suffix != ".pyc" and "templates" not in p.relative_to(base).parts):
        h.update(f.relative_to(base).as_posix().encode() + b"\0" + f.read_bytes() + b"\0")
    return h.hexdigest()


def install_runtime(root: Path) -> str:
    """Copy the runtime into .fcc/runtime atomically (stage, then swap). Safe when invoked from that same copy."""
    dest = root / ".fcc/runtime"
    if dest.exists() and dest.resolve() == RUNTIME_SRC.resolve():
        return "runtime left in place (init was run from the project's own copy; upgrade from the plugin's runtime)"
    stage = root / ".fcc/runtime.new"
    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True)
    shutil.copy2(RUNTIME_SRC / "fcc.py", stage / "fcc.py")
    shutil.copytree(RUNTIME_SRC / "fcclib", stage / "fcclib", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(TEMPLATES, stage / "templates")
    shutil.copy2(RUNTIME_SRC / "capabilities.json", stage / "capabilities.json")
    for v in (RUNTIME_SRC / "VERSION", RUNTIME_SRC.parent / "VERSION"):     # the one version: a copy beside fcclib
        if v.is_file():
            shutil.copy2(v, stage / "VERSION")
            break
    if (RUNTIME_SRC / "skills_manifest.json").is_file():
        shutil.copy2(RUNTIME_SRC / "skills_manifest.json", stage / "skills_manifest.json")
    for sub in ("schemas", "rubrics"):
        if (RUNTIME_SRC / sub).is_dir():
            shutil.copytree(RUNTIME_SRC / sub, stage / sub)
    old = root / ".fcc/runtime.old"
    if old.exists():
        shutil.rmtree(old)
    if dest.exists():
        dest.rename(old)
    stage.rename(dest)
    if old.exists():
        shutil.rmtree(old)
    return "runtime installed in .fcc/runtime/"


def init(root: Path, project_id: str, anchor_policy: str = "strict", anchor: Path | None = None,
         extra_deny: list[str] | None = None, sandbox: bool = False, project_json: Path | None = None,
         bindings_json: Path | None = None) -> list[str]:
    root = root.resolve()
    log: list[str] = []
    st0 = root / ".claude/settings.json"
    if st0.exists():  # validate before writing anything, so a failure leaves the project unchanged (audit A-20)
        try:
            json.loads(st0.read_text(encoding="utf-8"))
        except ValueError as e:
            raise ValueError(f".claude/settings.json is not valid JSON ({e}); fix it first — nothing was changed")
    cm0 = root / "CLAUDE.md"
    if cm0.exists():
        merge_claude_md(cm0.read_text(encoding="utf-8"), "")  # raises on broken markers before any write
    if sign.STRICT_ANCHOR.exists() and anchor_policy != "strict":
        log.append(f"{sign.STRICT_ANCHOR} exists: anchor policy forced to strict (downgrade refused)")
        anchor_policy, anchor = "strict", None
    anchor_args = ["--anchor-policy", anchor_policy]
    if anchor is not None:
        anchor_args += ["--anchor", str(anchor)]
    log.append(install_runtime(root))
    pj = root / ".fcc/project.json"
    if project_json is not None:
        data = json.loads(Path(project_json).read_text(encoding="utf-8"))
        if data.get("schema") != "fcc.project@1":
            raise ValueError("--project-json must be an fcc.project@1 file")
        write_json(pj, data)
        log.append(f"adopted .fcc/project.json from {project_json}")
    if not pj.exists():
        data = json.loads((TEMPLATES / "project.json").read_text(encoding="utf-8"))
        data["project_id"] = project_id
        write_json(pj, data)
        log.append("created .fcc/project.json (edit roles to match your repository)")
    bj = root / ".fcc/bindings.json"
    if bindings_json is not None:
        data = json.loads(Path(bindings_json).read_text(encoding="utf-8"))
        if data.get("schema") != "fcc.bindings@1":
            raise ValueError("--bindings must be an fcc.bindings@1 file")
        write_json(bj, data)
        log.append(f"adopted .fcc/bindings.json from {bindings_json}")
    if not bj.exists():
        shutil.copy2(TEMPLATES / "bindings.json", bj)
        log.append("created .fcc/bindings.json (no paid capabilities bound yet)")
    for sub in ("approvals", "delegations", "revocations", "consent"):
        (root / ".fcc/owner" / sub).mkdir(parents=True, exist_ok=True)
    (root / ".fcc/ledger").mkdir(parents=True, exist_ok=True)
    (root / ".fcc/drafts").mkdir(parents=True, exist_ok=True)
    for d in ("state/locks", "reviews", "changes"):  # runtime-required only; content folders follow the roles
        (root / d).mkdir(parents=True, exist_ok=True)
    try:
        state_role = str(json.loads(pj.read_text(encoding="utf-8")).get("roles", {}).get("state")
                         or "state/production.yaml")
    except (OSError, ValueError, AttributeError):
        state_role = "state/production.yaml"
    sp = root / state_role
    inside = not Path(state_role).is_absolute() and ".." not in Path(state_role).parts
    if inside and "*" not in state_role and not sp.exists():   # a per-scope pattern gets no root stub
        sp.parent.mkdir(parents=True, exist_ok=True)
        sp.write_text((TEMPLATES / "production.yaml").read_text(encoding="utf-8").replace("{{project_id}}", project_id),
                      encoding="utf-8")
        log.append(f"created {state_role}")
    cm = root / "CLAUDE.md"
    cm.write_text(merge_claude_md(cm.read_text(encoding="utf-8") if cm.exists() else None,
                                  claude_block(project_id, state_role)), encoding="utf-8")
    log.append("CLAUDE.md FilmCrewCodex block written (other content untouched)")
    st = root / ".claude/settings.json"
    existing: dict[str, Any] = {}
    if st.exists():
        existing = json.loads(st.read_text(encoding="utf-8"))
        bk = root / ".fcc/backup" / f"settings.json.{now_utc().strftime('%Y%m%dT%H%M%S')}"
        bk.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(st, bk)
        log.append(f"backup of .claude/settings.json at {bk.relative_to(root)}")
    deny = list(extra_deny or [])
    try:  # protect the project's canon/decisions/screenplay globs with permission rules too (audit C-20)
        prot = json.loads(pj.read_text(encoding="utf-8")).get("protected", [])
        deny += [f"Edit(/{g.rstrip('/')})" for g in prot if isinstance(g, str) and g]
    except (OSError, ValueError):
        pass
    try:
        route_deny, overrides = provider_route_rules(json.loads(pj.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        route_deny, overrides = provider_route_rules({})
    deny += route_deny
    manifest_p = root / ".fcc/install.json"
    prior = json.loads(manifest_p.read_text(encoding="utf-8")) if manifest_p.exists() else {}
    pre_existing = set(existing.get("permissions", {}).get("deny", [])) - set(prior.get("added_deny", []))
    added = [r for r in FCC_DENY + deny if r not in pre_existing]
    merged = merge_settings(existing, fcc_hooks(anchor_args), deny)
    prior_over = set(prior.get("added_skill_overrides", []))
    so = merged.setdefault("skillOverrides", {})
    added_over = sorted(n for n in overrides if n not in so or n in prior_over)
    for n in added_over:
        so[n] = overrides[n]
    log.append("direct-provider routes closed for the agent: " + ", ".join(route_deny)
               + "; skillOverrides off: " + ", ".join(sorted(overrides)))
    first_install = None
    try:
        first_install = json.loads(manifest_p.read_text(encoding="utf-8")).get("installed_at")
    except (OSError, ValueError, AttributeError):
        pass
    write_json(manifest_p, {"schema": "fcc.install@1", "added_deny": added, "anchor_policy": anchor_policy,
                            "installed_at": first_install or iso(now_utc()),   # first installation; kept on re-init
                            "added_skill_overrides": added_over,
                            "runtime_version": _version(),
                            "runtime_sha256": runtime_digest(root / ".fcc/runtime")})
    if sandbox:
        sb = merged.setdefault("sandbox", {})
        sb["enabled"] = True
        fs = sb.setdefault("filesystem", {})
        dw = fs.setdefault("denyWrite", [])
        for pth in ["./.fcc/owner", "./.fcc/ledger", "./.fcc/runtime", "./.fcc/telemetry", "./.fcc/instrument", "./.fcc/project.json", "./.fcc/bindings.json",
                    "./reviews", "./.claude"]:
            if pth not in dw:
                dw.append(pth)
        log.append("sandbox enabled with denyWrite on FilmCrewCodex control paths")
    write_json(st, merged)
    log.append(f".claude/settings.json merged (anchor policy {anchor_policy})")
    log.append("NEXT (owner, in a terminal): review .fcc/bindings.json and .fcc/project.json, then approve them: "
               "python3 -I .fcc/runtime/fcc.py owner draft-approval --unit CONFIG --kind config "
               "--artifact .fcc/bindings.json --artifact .fcc/project.json --statement \"binding configuration approved\" "
               "&& python3 -I .fcc/runtime/fcc.py owner sign .fcc/drafts/<APR-…>.json  (paid operations need it)")
    return log


def uninstall(root: Path) -> list[str]:
    root = root.resolve()
    log = []
    cm = root / "CLAUDE.md"
    if cm.exists():
        cm.write_text(merge_claude_md(cm.read_text(encoding="utf-8"), None), encoding="utf-8")
        log.append("FilmCrewCodex block removed from CLAUDE.md")
    st = root / ".claude/settings.json"
    if st.exists():
        manifest_p = root / ".fcc/install.json"
        man = json.loads(manifest_p.read_text(encoding="utf-8")) if manifest_p.exists() else {}
        added = man.get("added_deny") if manifest_p.exists() else None
        cur = json.loads(st.read_text(encoding="utf-8"))
        so = cur.get("skillOverrides")
        if isinstance(so, dict):
            for n in man.get("added_skill_overrides", []):
                so.pop(n, None)
            if not so:
                cur.pop("skillOverrides", None)
        keep = [r for r in cur.get("permissions", {}).get("deny", []) if added is not None and r not in added]
        merged = merge_settings(cur, {}, list(added or []), remove=True)
        if keep:  # user-owned rules that happen to equal FCC rules are restored (audit C-03)
            merged.setdefault("permissions", {})["deny"] = merged.get("permissions", {}).get("deny", []) + \
                [r for r in keep if r not in merged.get("permissions", {}).get("deny", [])]
        write_json(st, merged)
        log.append("FilmCrewCodex hooks and deny rules removed from .claude/settings.json")
    rt = root / ".fcc/runtime"
    if rt.exists():
        shutil.rmtree(rt)
        log.append("removed .fcc/runtime (records, state, reviews and ledgers kept)")
    return log
