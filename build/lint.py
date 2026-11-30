#!/usr/bin/env python3
"""FilmCrewCodex skill lint (docs/AUTHORING.md, Skill Standard v0.2 `20` §1).

Usage: python3 build/lint.py [skill-name ...] [--built DIR] [--strict]
Exit 1 on errors. Warnings do not fail unless --strict.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src/skills"
FOUNDATION = ROOT / "foundation"
EVALS = ROOT / "evals"

DISCIPLINE_HEADINGS = ["Scope", "Required inputs", "Output contract", "Core decisions", "Gotchas", "Procedure",
                       "Reference map", "Collaboration"]
WORKFLOW_HEADINGS = ["When to use", "Required skills", "Inputs", "Outputs", "Decision authority", "Steps", "Checks and gates",
                     "Failure routes", "Completion criteria", "Carry-forward"]
SPEC_KEYS = {"name", "description", "license", "metadata", "compatibility", "allowed-tools"}
PROVIDER_DENY = ["kling", "seedance", "runway", "sora", "veo", "pika", "luma", "midjourney", "elevenlabs", "suno",
                 "udio", "qwen", "comfyui", "flux", "stable diffusion", "openai", "gemini", "hailuo", "minimax",
                 "hunyuan", "dall-e", "dalle", "imagen", "wan2", "ideogram", "leonardo.ai", "heygen", "synthesia"]
# The project-term deny list names one private production and is not part of the public
# repository: one term per line in build/project_deny.txt (gitignored).
_DENY_FILE = Path(__file__).resolve().parent / "project_deny.txt"
# The project-term deny list names one private production and is not part of the public
# repository: one term per line in build/project_deny.txt (gitignored).
_DENY_FILE = Path(__file__).resolve().parent / "project_deny.txt"
# The project-term deny list names one private production and is not part of the public
# repository: one term per line in build/project_deny.txt (gitignored).
_DENY_FILE = Path(__file__).resolve().parent / "project_deny.txt"
PROJECT_DENY = [w.strip().lower() for w in _DENY_FILE.read_text().splitlines() if w.strip()] if _DENY_FILE.exists() else []
# Owner rule 2026-11-28 (ADR-0034): this repository holds only abstract tools; the name of the production (capitals, as a
# word) and its case-study / example paths never appear in shipped material. The literal is split so the public export
# scan (export_list.py) does not flag this file.
PRODUCTION_NAME = re.compile(r"\bROO" r"MS\b|15_ROO" r"MS_CASE_STUDY|bindings\.examples/roo" r"ms-")
TEXT_SUFFIXES = {".md", ".py", ".json", ".yaml", ".yml", ".txt", ".sh", ".toml"}
CANON_WRITE = re.compile(r"\b(write|edit|update|modify|overwrite|change)\b[^.\n]{0,40}\b(canon/|approvals?/|"
                         r"decisions/|\.fcc/owner)", re.I)
NEGATION = re.compile(r"\b(never|do not|don't|not|no|cannot|must not|refuse|without)\b", re.I)


def parse_front(text: str) -> tuple[dict, str, int]:
    if not text.startswith("---\n"):
        raise ValueError("missing front matter")
    end = text.index("\n---", 4)
    raw = text[4:end]
    body = text[end + 4:].lstrip("\n")
    try:
        import yaml  # type: ignore
        try:
            fm = yaml.safe_load(raw) or {}
        except yaml.YAMLError as x:
            raise ValueError(f"front matter is not valid YAML: {str(x).splitlines()[0]} (quote values containing ': ')")
    except ImportError:  # minimal fallback
        fm = {}
        for line in raw.splitlines():
            if ":" in line and not line.startswith(" "):
                k, v = line.split(":", 1)
                fm[k.strip()] = v.strip().strip('"')
    return fm, body, raw.count("\n") + 3


def foundation_units() -> set[str]:
    return {p.stem for p in FOUNDATION.glob("*.md") if p.name != "README.md"}


def lint_skill(d: Path, errors: list[str], warns: list[str], built: bool = False) -> None:
    name = d.name
    e = lambda m: errors.append(f"{name}: {m}")  # noqa: E731
    w = lambda m: warns.append(f"{name}: {m}")  # noqa: E731
    sk = d / "SKILL.md"
    if not sk.is_file():
        e("SKILL.md missing")
        return
    text = sk.read_text(encoding="utf-8")
    try:
        fm, body, _ = parse_front(text)
    except ValueError as x:
        e(str(x))
        return
    extra = set(fm) - SPEC_KEYS - ({"disable-model-invocation", "user-invocable"} if built else set())
    if extra:
        e(f"non-spec front-matter keys {sorted(extra)}")
    if fm.get("name") != name:
        e(f"name {fm.get('name')!r} != directory {name!r}")
    if not re.fullmatch(r"fcc-[a-z0-9-]{1,60}", name):
        e("name must be fcc-<a-z0-9->")
    md = fm.get("metadata") or {}
    if not isinstance(md, dict) or any(not isinstance(v, str) for v in md.values()):
        e("metadata values must be strings")
        md = {}
    for k in ("version", "fcc-layer", "fcc-foundation", "fcc-foundation-version"):
        if k not in md:
            e(f"metadata.{k} missing")
    is_wf = md.get("fcc-layer") == "L5"
    if is_wf and name != "fcc-init":
        # machine-readable routing requirement (analytics: required-skill coverage); must match the prose section
        if "fcc-requires" not in md or md.get("fcc-requires-mode") not in ("all", "per-stage"):
            e("workflow needs metadata.fcc-requires and fcc-requires-mode (all|per-stage)")
        else:
            section = re.search(r"^## Required skills\n(.*?)(?=^## |\Z)", body, re.M | re.S)
            text = section.group(1) if section else ""
            for r in [x.strip() for x in md["fcc-requires"].split(",") if x.strip()]:
                if not (d.parent / r).is_dir():
                    e(f"fcc-requires names unknown skill {r!r}")
                elif r not in text:
                    e(f"fcc-requires {r!r} is not named in the 'Required skills' section")
    desc = str(fm.get("description", ""))
    if len(desc) > 250:
        e(f"description {len(desc)} chars > 250")
    if not is_wf:
        if "Use when" not in desc:
            e("description lacks 'Use when'")
        if not re.search(r"Not for .*\(see fcc-[a-z0-9-]+", desc):
            e("description lacks 'Not for … (see fcc-…)'")
    units = [u.strip() for u in md.get("fcc-foundation", "").split(",") if u.strip()]
    known = foundation_units()
    for u in units:
        if u not in known:
            e(f"fcc-foundation unit {u!r} not in foundation/")
    if "fcc-authority" not in units:
        e("fcc-foundation must include fcc-authority")
    lines = text.splitlines()
    if len(lines) > 300:
        e(f"SKILL.md {len(lines)} lines > 300")
    tokens = len(body) / 4
    if tokens > 3000:
        w(f"body ≈ {tokens:.0f} tokens > 3,000 (target ≤ 2,500)")
    # body order
    blines = [x for x in body.splitlines() if x.strip()]
    if not blines or not blines[0].startswith("# "):
        e("body must start with '# <title>'")
    elif len(blines) < 2 or not blines[1].startswith("**Authority.**"):
        e("first paragraph after the title must start with '**Authority.**'")
    heads = [x[3:].strip() for x in body.splitlines() if x.startswith("## ")]
    want = WORKFLOW_HEADINGS if is_wf else DISCIPLINE_HEADINGS
    pos = [heads.index(h) if h in heads else -1 for h in want]
    missing = [h for h, p in zip(want, pos) if p < 0]
    if missing:
        e(f"missing headings {missing}")
    elif pos != sorted(pos):
        e(f"headings out of order; expected {want}")
    # references
    refs = d / "references"
    if not is_wf:
        for req in ("sources.md", "failure-modes.md", "examples.md"):
            if not (refs / req).is_file():
                e(f"references/{req} missing")
    if refs.is_dir():
        for f in sorted(refs.rglob("*.md")):
            rel = f.relative_to(d).as_posix()
            if "/foundation/" in "/" + rel:
                continue
            if f.parent != refs:
                e(f"{rel}: references must be one level deep")
            if rel not in text and f.name not in text:
                e(f"{rel} not named in SKILL.md (orphan)")
            flines = f.read_text(encoding="utf-8").splitlines()
            if len(flines) > 100 and not any(re.match(r"^\*{0,2}(Contents|Table of contents)", x, re.I)
                                             for x in flines[:20]):
                e(f"{rel}: > 100 lines without a Contents line in the first 20 lines")
    for m in re.finditer(r"(assets/templates/[A-Za-z0-9_.\-/]+|scripts/[A-Za-z0-9_.\-]+\.py)", text):
        p = d / m.group(1).rstrip(".,)`")
        if not p.exists():
            e(f"{m.group(1)} named in SKILL.md but missing")
    for m in re.finditer(r"references/foundation/([a-z0-9-]+)\.md", text):
        if m.group(1) not in units:
            e(f"references/foundation/{m.group(1)}.md used but not declared in metadata.fcc-foundation")
    # independence
    scan = [sk] + ([p for p in refs.glob("*.md") if p.name not in ("sources.md",)] if refs.is_dir() else [])
    for f in scan:
        low = f.read_text(encoding="utf-8").lower()
        for word in PROVIDER_DENY:
            if re.search(r"(?<![a-z0-9])" + re.escape(word) + r"(?![a-z0-9])", low):
                (e if f == sk else w)(f"{f.relative_to(d)}: provider/model name '{word}'")
        for word in PROJECT_DENY:
            if re.search(r"(?<![a-z0-9])" + re.escape(word) + r"(?![a-z0-9])", low):
                e(f"{f.relative_to(d)}: project-specific term '{word}'")
    for n, line in enumerate(lines, 1):
        if CANON_WRITE.search(line) and not NEGATION.search(line):
            e(f"SKILL.md:{n}: appears to instruct writing canon/approvals/decisions: {line.strip()[:80]}")
    # scripts
    for s in (d / "scripts").glob("*.py") if (d / "scripts").is_dir() else []:
        src = s.read_text(encoding="utf-8")
        if re.search(r"^\s*(import|from)\s+(requests|numpy|yaml|pandas)\b", src, re.M):
            w(f"scripts/{s.name}: non-stdlib import")
        if "does not prove" not in src and "not prove" not in src:
            w(f"scripts/{s.name}: should state what a pass does not prove")
    # evals
    if not built:
        ev = EVALS / name
        tj = ev / "trigger.json"
        if not tj.is_file():
            e(f"evals/{name}/trigger.json missing")
        else:
            t = json.loads(tj.read_text(encoding="utf-8"))
            if not is_wf and (len(t.get("should", [])) < 8 or len(t.get("should_not", [])) < 8):
                e("trigger.json needs ≥ 8 should and ≥ 8 should_not")
        cases = list((ev / "cases").glob("*.md")) if (ev / "cases").is_dir() else []
        if len(cases) < (1 if is_wf else 3):
            e(f"evals/{name}/cases needs ≥ {1 if is_wf else 3} cases (has {len(cases)})")


def production_scope(root: Path) -> list[Path]:
    """Everything shipped or user-facing; history (docs/implementation, research, evals/runs) is not linted."""
    files: list[Path] = []
    for base in ("src", "foundation", "runtime"):
        files += [f for f in (root / base).rglob("*") if f.is_file()]
    files += [f for f in (root / "docs").glob("*.md")]
    files += [root / n for n in ("README.md", "writing-block.md", "evals/REGISTRY.md") if (root / n).is_file()]
    files += [f for f in (root / "evals").glob("*/cases/*.md")]
    files += [f for f in (root / "evals/fixtures").rglob("*") if f.is_file()] if (root / "evals/fixtures").is_dir() else []
    return sorted(f for f in set(files) if f.suffix in TEXT_SUFFIXES and "__pycache__" not in f.parts)


def lint_production_name(root: Path = ROOT) -> list[str]:
    errors = []
    for f in production_scope(root):
        for n, line in enumerate(f.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            m = PRODUCTION_NAME.search(line)
            if m:
                errors.append(f"{f.relative_to(root).as_posix()}:{n}: production-specific term '{m.group(0)}' "
                              "(this repository holds only abstract tools; production material lives in its series workspace)")
            low = line.lower()
            for word in (w for w in PROJECT_DENY if w != "openmontage/"):  # the tool layer is named in harness docs
                if re.search(r"(?<![a-z0-9_])" + re.escape(word) + r"(?![a-z0-9_])" if word[-1].isalnum() else re.escape(word), low):
                    errors.append(f"{f.relative_to(root).as_posix()}:{n}: production-specific word '{word}' "
                                  "(production paths and ids live in its series workspace)")
                    break
    return errors


def ck_ids() -> set[str]:
    ids = set()
    for f in FOUNDATION.glob("ck-*.md"):
        m = re.search(r"^concepts:\s*\[(.*?)\]", f.read_text(encoding="utf-8"), re.M)
        if m:
            ids.update(x.strip() for x in m.group(1).split(","))
    return ids


IDENTICAL_TEMPLATES = [("fcc-cinematography", "fcc-previs-spatial", "camera-spec.yaml"),
                       ("fcc-cinematography", "fcc-previs-spatial", "camera-requirement.yaml")]


def main(argv: list[str]) -> int:
    strict = "--strict" in argv
    built = None
    if "--built" in argv:
        built = Path(argv[argv.index("--built") + 1])
    names = [a for a in argv if not a.startswith("--") and (built is None or a != str(built))]
    base = built or SRC
    dirs = [base / n for n in names] if names else sorted(p for p in base.iterdir() if p.is_dir())
    errors: list[str] = []
    warns: list[str] = []
    for d in dirs:
        lint_skill(d, errors, warns, built=built is not None)
    # foundation checks
    if not names and built is None:
        for f in FOUNDATION.glob("*.md"):
            if f.name == "README.md":
                continue
            t = f.read_text(encoding="utf-8")
            try:
                fm, body, _ = parse_front(t)
            except ValueError as x:
                errors.append(f"foundation/{f.name}: {x}")
                continue
            if fm.get("id") != f.stem:
                errors.append(f"foundation/{f.name}: id != file name")
            if "**Contents:**" not in t[:1500]:
                errors.append(f"foundation/{f.name}: missing Contents line")
            if len(body.split()) * 1.35 > 3300:
                warns.append(f"foundation/{f.name}: ≈ {len(body.split()) * 1.35:.0f} tokens > ~3,000")
            low = t.lower()
            for word in PROVIDER_DENY:
                if re.search(r"(?<![a-z0-9])" + re.escape(word) + r"(?![a-z0-9])", low):
                    errors.append(f"foundation/{f.name}: provider/model name '{word}'")
    if not names and built is None:
        errors += lint_production_name()
        known = ck_ids()
        for f in list(SRC.rglob("*.md")) + list(FOUNDATION.glob("*.md")):
            for m in re.finditer(r"(?<![A-Za-z0-9-])(CK-\d{2})\b", f.read_text(encoding="utf-8")):
                if m.group(1) not in known:
                    errors.append(f"{f.relative_to(ROOT)}: {m.group(1)} does not resolve to a foundation concept")
        for a_, b_, t in IDENTICAL_TEMPLATES:
            pa, pb = SRC / a_ / "assets/templates" / t, SRC / b_ / "assets/templates" / t
            if pa.exists() and pb.exists() and pa.read_bytes() != pb.read_bytes():
                errors.append(f"{t}: copies in {a_} and {b_} differ (shared template must stay identical)")
    for x in warns:
        print("WARN  " + x)
    for x in errors:
        print("ERROR " + x)
    print(f"lint: {len(dirs)} skill(s), {len(errors)} error(s), {len(warns)} warning(s)")
    return 1 if errors or (strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
