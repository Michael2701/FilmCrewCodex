"""Project configuration: manifest (`.fcc/project.json`) and capability bindings (`.fcc/bindings.json`)."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .util import glob_match

PROJECT_FILE = Path(".fcc/project.json")
BINDINGS_FILE = Path(".fcc/bindings.json")

DEFAULT_PROTECTED = [
    ".fcc/owner/**", ".fcc/project.json", ".fcc/bindings.json", ".fcc/runtime/**", ".fcc/ledger/**",
    ".claude/settings.json", ".claude/settings.local.json", ".claude/agents/**", ".fcc/review-packets/**",
    ".fcc/install.json", ".fcc/drafts/*.sig", ".fcc/instrument/**", ".fcc/telemetry/**", ".fcc/jev/**",
]
CONFIG_FILES = (".fcc/bindings.json", ".fcc/project.json")


class ConfigError(Exception):
    pass


@dataclass
class Project:
    root: Path
    data: dict[str, Any]
    bindings: dict[str, Any]

    @property
    def id(self) -> str:
        return str(self.data["project_id"])

    def role(self, name: str, default: Any = None) -> Any:
        return self.data.get("roles", {}).get(name, default)

    @property
    def owner_store(self) -> Path:
        return self.root / self.data.get("owner_store", ".fcc/owner")

    @property
    def ledger_dir(self) -> Path:
        return self.root / ".fcc/ledger"

    @property
    def gate_log(self) -> Path:
        return self.root / self.data.get("gate_log", "state/gates.jsonl")

    @property
    def locks_dir(self) -> Path:
        return self.root / self.data.get("locks_dir", "state/locks")

    @property
    def reviews_dir(self) -> Path:
        return self.root / (self.role("reviews") or "reviews").rstrip("/")

    @property
    def packets_dir(self) -> Path:
        return self.root / ".fcc/review-packets"

    @property
    def protected(self) -> list[str]:
        return DEFAULT_PROTECTED + list(self.data.get("protected", []))

    @property
    def author_notes(self) -> list[str]:
        return list(self.data.get("author_notes", ["notes/**"]))

    def rel(self, path: str | Path, cwd: Path | None = None) -> str | None:
        """Project-relative POSIX path, or None if outside the project."""
        p = Path(path)
        if not p.is_absolute():
            p = (cwd or self.root) / p
        try:
            return p.resolve().relative_to(self.root.resolve()).as_posix()
        except ValueError:
            return None

    def is_protected(self, rel: str) -> bool:
        return any(glob_match(g, rel) for g in self.protected)

    def is_author_note(self, rel: str) -> bool:
        return any(glob_match(g, rel) for g in self.author_notes)

    def instrument_paths(self) -> tuple[Path, Path] | None:
        """(instrument root, its python) from `instrument: {root, python?}`; relative paths are relative to the
        project root (the reference production lives inside the OpenMontage tree: root "../../..")."""
        import os
        inst = self.data.get("instrument") or {}
        if not isinstance(inst, dict) or not inst.get("root"):
            return None
        root = (self.root / os.path.expanduser(str(inst["root"]))).resolve()
        py = os.path.expanduser(str(inst.get("python") or root / ".venv/bin/python"))
        return root, (Path(py) if os.path.isabs(py) else (self.root / py))

    def capabilities(self) -> dict[str, dict[str, Any]]:
        return dict(self.bindings.get("capabilities", {}))


def find_root(start: Path) -> Path | None:
    p = start.resolve()
    for cand in [p] + list(p.parents):
        if (cand / PROJECT_FILE).is_file() or (cand / ".fcc").is_dir():
            return cand
    return None


def load(root: Path) -> Project:
    pf, bf = root / PROJECT_FILE, root / BINDINGS_FILE
    try:
        data = json.loads(pf.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ConfigError(f"{PROJECT_FILE}: {e}") from e
    if not isinstance(data, dict) or data.get("schema") != "fcc.project@1" or not data.get("project_id"):
        raise ConfigError(f"{PROJECT_FILE}: schema must be fcc.project@1 with project_id")
    try:
        bindings = json.loads(bf.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ConfigError(f"{BINDINGS_FILE}: {e}") from e
    if not isinstance(bindings, dict) or bindings.get("schema") != "fcc.bindings@1":
        raise ConfigError(f"{BINDINGS_FILE}: schema must be fcc.bindings@1")
    for name, cap in bindings.get("capabilities", {}).items():
        if not isinstance(cap, dict) or cap.get("cost_class") not in ("free", "paid", "external"):
            raise ConfigError(f"binding {name}: cost_class must be free|paid|external")
        ents = cap.get("entries")
        if ents is not None and not (isinstance(ents, list) and ents and all(isinstance(x, dict) for x in ents)):
            raise ConfigError(f"binding {name}: entries must be a non-empty list of objects")
        variants = [{**{k: v for k, v in cap.items() if k != "entries"}, **x} for x in ents] if ents else [cap]
        for var in variants:
            if var["cost_class"] != "paid":
                continue
            e = var.get("entry")
            ok_list = lambda v: isinstance(v, list) and v and all(isinstance(x, str) and x for x in v)  # noqa: E731
            instrument_only = isinstance(e, dict) and isinstance(e.get("instrument"), str) and e["instrument"] \
                and not e.get("program") and not e.get("mcp_tool")
            if not isinstance(e, dict) or not (ok_list(e.get("program")) or ok_list(e.get("mcp_tool"))
                                               or instrument_only):
                raise ConfigError(f"binding {name}: paid capability needs entry.program or entry.mcp_tool as a "
                                  "non-empty list of strings, or entry.instrument (enforced only inside the "
                                  "instrument; a malformed paid binding would be ungated)")
            if e.get("program") and not isinstance(var.get("unit"), str):
                raise ConfigError(f"binding {name}: paid capability needs a unit template")
    for key in ("forbidden_programs", "forbidden_mcp_tools"):
        if not isinstance(bindings.get(key, []), list):
            raise ConfigError(f"bindings.{key} must be a list")
    return Project(root, data, bindings)
