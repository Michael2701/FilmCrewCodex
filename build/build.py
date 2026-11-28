#!/usr/bin/env python3
"""FilmCrewCodex build (ADR-0002, ADR-0007; Standard v0.2 §2, §12).

  python3 build/build.py            build plugins/fcc-core (Claude Code) + dist/agent-skills (portable)
  python3 build/build.py --check    fail if the committed plugin differs from a fresh build (CI)

Steps: foundation registry (foundation/index.json) → per skill: copy source, vendor declared foundation units into
references/foundation/ with CHECKSUMS.json, apply Claude Code front-matter transforms → crew agents → runtime → plugin
manifest + marketplace → portable distribution.
"""

from __future__ import annotations

import filecmp
import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src/skills"
FOUNDATION = ROOT / "foundation"
CREW = ROOT / "crew"
RUNTIME = ROOT / "runtime"
VERSION = (ROOT / "VERSION").read_text().strip() if (ROOT / "VERSION").exists() else "0.1.0"
PLUGIN = "fcc-core"
# Claude Code integrations: installation and the autonomous spending run need the runtime, hooks and signatures (C-05)
PORTABLE_EXCLUDE = {"fcc-init", "fcc-wf-produce-scene"}


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


class BuildError(Exception):
    pass


def front(text: str, where: str = "") -> tuple[dict, str, str]:
    import yaml  # build-time dependency only
    end = text.index("\n---", 4)
    try:
        return yaml.safe_load(text[4:end]) or {}, text[4:end], text[end + 4:]
    except yaml.YAMLError as e:
        raise BuildError(f"{where}: front matter is not valid YAML ({str(e).splitlines()[0]}); quote values that contain ': '") from e


def foundation_index() -> dict:
    units = {}
    for f in sorted(FOUNDATION.glob("*.md")):
        if f.name == "README.md":
            continue
        fm, _, _ = front(f.read_text(encoding="utf-8"))
        units[fm["id"]] = {"file": f.name, "title": fm.get("title"), "version": fm.get("version"),
                           "concepts": fm.get("concepts", []), "units": fm.get("units", []), "sha256": sha(f)}
    consumers: dict[str, list[str]] = {u: [] for u in units}
    for sk in sorted(SRC.iterdir()):
        if (sk / "SKILL.md").is_file():
            fm, _, _ = front((sk / "SKILL.md").read_text(encoding="utf-8"), sk.name)
            for u in str(fm.get("metadata", {}).get("fcc-foundation", "")).split(","):
                if u.strip() in consumers:
                    consumers[u.strip()].append(sk.name)
    for u in units:
        units[u]["consumers"] = consumers[u]
    ver = (FOUNDATION / "VERSION").read_text().strip() if (FOUNDATION / "VERSION").exists() else "0.1.0"
    return {"schema": "fcc.foundation_index@1", "version": ver, "units": units}


def build_skill(src: Path, dest: Path, target: str, index: dict) -> None:
    shutil.copytree(src, dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    text = (src / "SKILL.md").read_text(encoding="utf-8")
    fm, raw, body = front(text, src.name)
    md = fm.get("metadata", {})
    units = [u.strip() for u in str(md.get("fcc-foundation", "")).split(",") if u.strip()]
    cited = set()
    for f in src.rglob("*.md"):
        cited.update(re.findall(r"(?<![A-Za-z0-9-])CK-(\d{2})\b", f.read_text(encoding="utf-8")))
    for uid, u in index["units"].items():  # every cited concept's cluster is reachable inside the skill (audit C-19)
        if any(f"CK-{n}" in u.get("concepts", []) for n in cited) and uid not in units:
            units.append(uid)
    fdir = dest / "references/foundation"
    fdir.mkdir(parents=True, exist_ok=True)
    sums = {}
    for u in units:
        f = FOUNDATION / index["units"][u]["file"]
        shutil.copy2(f, fdir / f.name)
        sums[f.name] = sha(f)
    (fdir / "CHECKSUMS.json").write_text(json.dumps({"foundation_version": index["version"], "files": sums},
                                                     indent=2, sort_keys=True) + "\n")
    if target == "claude" and md.get("fcc-invocation") == "explicit":
        raw = raw.rstrip("\n") + "\ndisable-model-invocation: true\n"
    if target == "portable":  # ${CLAUDE_SKILL_DIR} is a Claude Code substitution
        body = body.replace("${CLAUDE_SKILL_DIR}/", "<this skill's directory>/")
    (dest / "SKILL.md").write_text(f"---\n{raw.strip()}\n---{body}", encoding="utf-8")


def build_agent(spec: Path, dest_dir: Path) -> None:
    import yaml
    s = yaml.safe_load(spec.read_text(encoding="utf-8"))
    tools = {"file.read": "Read", "file.search": "Glob, Grep"}
    tl = ", ".join(tools[t] for t in s["tools_by_capability"])
    fm = (f"---\nname: {s['id']}\ndescription: {s['purpose']} Delegate with exactly 'Review packet: <id>'.\n"
          f"tools: {tl}\nskills:\n" + "".join(f"  - {k}\n" for k in s["skills"]) + f"model: {s.get('model', 'inherit')}\n---\n\n")
    (dest_dir / f"{s['id']}.md").write_text(fm + s["prompt"].strip() + "\n", encoding="utf-8")


LEGAL_SRC = ROOT / "research/06_AI_NATIVE_FILMMAKING.md"
LEGAL_DST = SRC / "fcc-provenance-consent/references/legal-status-snapshot.md"


def legal_snapshot() -> None:
    """Single maintained copy stays research/06 §4; the skill ships a generated, dated snapshot (audit B-16)."""
    text = LEGAL_SRC.read_text(encoding="utf-8")
    start = text.index("## 4. Legal")
    end = text.index("\n## 5.", start)
    body = text[start:end].strip().replace("## 4. ", "## ", 1)
    LEGAL_DST.write_text(
        "# Legal, labour and ethics status — GENERATED SNAPSHOT (do not edit)\n\n"
        "> **VOLATILE.** Generated by `build/build.py` from `research/06_AI_NATIVE_FILMMAKING.md` §4, the single maintained "
        "copy. Status dates are in the table. Not legal advice: a human with legal responsibility re-verifies every row "
        "before any release decision. Source ids resolve in the research source catalog.\n\n" + body + "\n",
        encoding="utf-8")


def rubrics() -> None:
    """Review rubrics travel inside review packets (audit A-13): generated copy in runtime/rubrics/."""
    src = SRC / "fcc-review/references"
    dst = RUNTIME / "rubrics"
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir()
    for f in sorted(src.glob("rubric-*.md")) + [src / "protocol.md"]:
        shutil.copy2(f, dst / f.name)


def tree_sha(d: Path) -> str:
    """Content hash of a built skill or agent: every file's relative path and bytes, in sorted order."""
    h = hashlib.sha256()
    for f in sorted(p for p in d.rglob("*") if p.is_file()):
        h.update(f.relative_to(d).as_posix().encode() + b"\0" + f.read_bytes() + b"\0")
    return h.hexdigest()


def skills_manifest(out_plugin: Path) -> dict:
    """Stable identity and version of every skill as the agent loads it (analytics: version attribution, routing
    requirements). Hashes are over the built skill (SKILL.md + references incl. vendored foundation)."""
    import yaml
    skills = {}
    for d in sorted((out_plugin / "skills").iterdir()):
        text = (d / "SKILL.md").read_text(encoding="utf-8")
        md = (yaml.safe_load(text[4:text.index("\n---", 4)]) or {}).get("metadata") or {}
        req = [x.strip() for x in str(md.get("fcc-requires", "")).split(",") if x.strip()]
        skills[d.name] = {"version": md.get("version"), "layer": md.get("fcc-layer"),
                          "kind": "workflow" if md.get("fcc-layer") == "L5" else "skill",
                          "foundation_version": md.get("fcc-foundation-version"), "sha256": tree_sha(d),
                          "requires": req, "requires_mode": md.get("fcc-requires-mode")}
    agents = {f.stem: sha(f) for f in sorted((out_plugin / "agents").glob("*.md"))}
    lib = hashlib.sha256(json.dumps({"skills": {k: v["sha256"] for k, v in skills.items()}, "agents": agents},
                                    sort_keys=True).encode()).hexdigest()
    return {"schema": "fcc.skills_manifest@1", "fcc_version": VERSION, "library_sha256": lib,
            "skills": skills, "agents": agents}


def build(out_plugin: Path, out_dist: Path, write_sources: bool = True) -> None:
    if write_sources:
        legal_snapshot()
        rubrics()
    index = foundation_index()
    if write_sources:
        (FOUNDATION / "index.json").write_text(json.dumps(index, indent=2, sort_keys=True) + "\n")
    for d in (out_plugin, out_dist):
        if d.exists():
            shutil.rmtree(d)
    (out_plugin / ".claude-plugin").mkdir(parents=True)
    skills = sorted(p for p in SRC.iterdir() if (p / "SKILL.md").is_file())
    for sk in skills:
        build_skill(sk, out_plugin / "skills" / sk.name, "claude", index)
        if sk.name not in PORTABLE_EXCLUDE:
            build_skill(sk, out_dist / "skills" / sk.name, "portable", index)
    (out_plugin / "agents").mkdir()
    for spec in sorted(CREW.glob("*.yaml")):
        build_agent(spec, out_plugin / "agents")
    rt = out_plugin / "runtime"
    rt.mkdir()
    man = json.dumps(skills_manifest(out_plugin), indent=1, sort_keys=True) + "\n"
    if write_sources:
        (RUNTIME / "skills_manifest.json").write_text(man)
    (rt / "skills_manifest.json").write_text(man)
    shutil.copy2(RUNTIME / "fcc.py", rt / "fcc.py")
    for sub in ("fcclib", "templates", "schemas", "rubrics"):
        if (RUNTIME / sub).is_dir():
            shutil.copytree(RUNTIME / sub, rt / sub, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    shutil.copy2(RUNTIME / "capabilities.json", rt / "capabilities.json")
    shutil.copy2(ROOT / "VERSION", rt / "VERSION")          # the one version (fcclib reads it beside the runtime)
    (out_plugin / "docs").mkdir()
    for d in ("INSTALL.md", "OPERATING_GUIDE.md", "INTEGRATION.md", "KNOWN_LIMITATIONS.md"):
        shutil.copy2(ROOT / "docs" / d, out_plugin / "docs" / d)
    manifest = {"name": PLUGIN, "version": VERSION,
                "description": "FilmCrewCodex: professional filmmaking skills, explicit production workflows, an "
                               "independent reviewer agent and deterministic production controls for AI-assisted cinema.",
                "author": {"name": "FilmCrewCodex"},
                "keywords": ["film", "cinema", "production", "screenwriting", "cinematography", "editing"]}
    (out_plugin / ".claude-plugin/plugin.json").write_text(json.dumps(manifest, indent=2) + "\n")
    (out_plugin / "README.md").write_text(
        f"# {PLUGIN} {VERSION} — FilmCrewCodex\n\n"
        "Professional filmmaking competence for Claude Code: 24 discipline skills (directing, cinematography, "
        "performance, script supervision, previs, production design, editing, sound, colour, VFX, producing, "
        "generation planning, review, technical QC and more), 13 explicit production workflows (`/fcc-init`, "
        "`/fcc-wf-scene-prep`, `/fcc-wf-produce-scene`, …), the independent `fcc-reviewer` agent, and a stdlib-only "
        "runtime that gates paid generation on signed owner authority, locked inputs, budget, retries and consent.\n\n"
        "Install: `claude plugin marketplace add <path-or-repo>` then `claude plugin install fcc-core@filmcrewcodex`. "
        "Then type `/fcc-init` in a film project. The plugin activates no hooks until a project is initialised.\n\n"
        "Built from `src/`, `foundation/`, `crew/`, `runtime/` by `build/build.py` — do not edit here. "
        "Documentation: docs/INSTALL.md, docs/OPERATING_GUIDE.md, docs/INTEGRATION.md, docs/KNOWN_LIMITATIONS.md. "
        "Licence: Apache-2.0 (see LICENSE).\n")
    (out_dist / "README.md").write_text(
        f"# FilmCrewCodex portable Agent Skills {VERSION}\n\nSpec-valid skills (name, description, metadata) with "
        "the shared foundation vendored into each skill's references/foundation/. Copy `skills/*` into your client's "
        "skills directory (e.g. `.agents/skills/` or `.claude/skills/`). Included: the 24 professional skills and 11 "
        "stage procedures (fcc-wf-*). Not included: `fcc-init` and `fcc-wf-produce-scene`, which require the Claude "
        "Code runtime. Steps that call `.fcc/runtime/fcc.py` (gates, locks, review packets, validators) need the "
        "FilmCrewCodex runtime; without it, authorization, budget and blind-review rules are advisory only, and "
        "schema checks must be done by hand. `fcc-model-qualification` must only be used when explicitly requested.\n")
    mp = {"name": "filmcrewcodex", "owner": {"name": "FilmCrewCodex"},
          "description": "FilmCrewCodex: professional filmmaking skills, workflows and production controls for AI-assisted cinema.",
          "plugins": [{"name": PLUGIN, "source": f"./plugins/{PLUGIN}", "version": VERSION,
                       "description": manifest["description"]}]}
    if write_sources:
        (ROOT / ".claude-plugin").mkdir(exist_ok=True)
        (ROOT / ".claude-plugin/marketplace.json").write_text(json.dumps(mp, indent=2) + "\n")
    else:
        (out_plugin.parent / "marketplace.json").write_text(json.dumps(mp, indent=2) + "\n")


def tree_equal(a: Path, b: Path) -> list[str]:
    diffs = []
    fa = {p.relative_to(a) for p in a.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    fb = {p.relative_to(b) for p in b.rglob("*") if p.is_file() and "__pycache__" not in p.parts}
    for x in sorted(fa ^ fb):
        diffs.append(f"only in one tree: {x}")
    for x in sorted(fa & fb):
        if not filecmp.cmp(a / x, b / x, shallow=False):
            diffs.append(f"differs: {x}")
    return diffs


def main(argv: list[str]) -> int:
    if "--check" in argv:
        with tempfile.TemporaryDirectory() as t:
            build(Path(t) / "plugin", Path(t) / "dist", write_sources=False)
            diffs = tree_equal(Path(t) / "plugin", ROOT / "plugins" / PLUGIN)
            if (Path(t) / "marketplace.json").read_text() != (ROOT / ".claude-plugin/marketplace.json").read_text():
                diffs.append("differs: .claude-plugin/marketplace.json")
        print("\n".join(diffs) or "plugins/fcc-core matches a fresh build")
        return 1 if diffs else 0
    try:
        build(ROOT / "plugins" / PLUGIN, ROOT / "dist/agent-skills")
    except BuildError as e:
        print(f"build failed: {e}")
        return 1
    n = len(list((ROOT / "plugins" / PLUGIN / "skills").iterdir()))
    print(f"built {PLUGIN} {VERSION}: {n} skills, agents, runtime → plugins/{PLUGIN}; portable → dist/agent-skills")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
