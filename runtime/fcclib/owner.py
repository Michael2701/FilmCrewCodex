"""Owner-side commands (ADR-0004).

`draft` commands may be run by anyone, including the agent: a draft is only a proposal in `.fcc/drafts/`.
`sign` is the human step: it requires an interactive terminal (`/dev/tty`), a typed confirmation, and the passphrase
of the owner key. The agent's tool processes have no terminal and do not know the passphrase.
"""

from __future__ import annotations

import datetime as _dt
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

from . import records, sign
from .project import Project
from .util import iso, now_utc, sha256_file, write_json

DEFAULT_KEY = Path.home() / ".config/filmcrewcodex/owner_ed25519"


def _new_id(prefix: str) -> str:
    return f"{prefix}-{now_utc().strftime('%Y%m%dT%H%M%S')}"


def draft_approval(project: Project, unit: str, kind: str, artifacts: list[str], statement: str,
                   authorizes: list[str], identities: list[str] | None, principal: str,
                   expires_days: int | None, budget: dict[str, Any] | None = None) -> Path:
    arts = []
    for a in artifacts:
        rel = project.rel(a)
        if rel is None or not (project.root / rel).is_file():
            raise ValueError(f"artifact {a} is not a file inside the project")
        arts.append({"path": rel, "sha256": sha256_file(project.root / rel)})
    rec: dict[str, Any] = {"type": "approval", "schema": "fcc.approval@1", "id": _new_id("APR"),
                           "project_id": project.id, "principal": principal, "issued_at": iso(now_utc()),
                           "subject": {"unit": unit, "kind": kind}, "artifacts": arts,
                           "authorizes": authorizes, "statement": statement}
    if identities is not None:
        rec["identities"] = identities
    if expires_days:
        rec["expires_at"] = iso(now_utc() + _dt.timedelta(days=expires_days))
    if budget:
        rec["budget"] = budget
        rec["retry_limit"] = budget.pop("retry_limit", 1)
    return _write_draft(project, rec)


def draft_delegation(project: Project, units: list[str], operations: list[str], budget_limit: float,
                     budget_unit: str, retry_limit: int, reference_lock: str, days: int, statement: str,
                     principal: str, constraints: list[str], reserved: list[str], require_review: bool,
                     completion: str) -> Path:
    rec = {"type": "delegation", "schema": "fcc.delegation@1", "id": _new_id("DLG"), "project_id": project.id,
           "principal": principal, "issued_at": iso(now_utc()),
           "expires_at": iso(now_utc() + _dt.timedelta(days=days)), "delegate": "FilmCrewCodex production agent",
           "scope": {"units": units}, "creative_constraints": constraints, "permitted_operations": operations,
           "budget": {"unit": budget_unit, "limit": budget_limit}, "retry_limit": retry_limit,
           "reference_lock": reference_lock, "require_review": require_review,
           "reserved_decisions": reserved or ["story", "screenplay and dialogue", "character identity", "canon",
                                              "creative brief and protected decisions", "budget increase",
                                              "scope extension", "consent and rights", "purchases", "publication",
                                              "final acceptance"],
           "completion": completion, "revocation": "owner signs a revocation record or the expiry passes",
           "statement": statement}
    return _write_draft(project, rec)


def draft_revocation(project: Project, revokes: list[str], statement: str, principal: str) -> Path:
    rec = {"type": "revocation", "schema": "fcc.revocation@1", "id": _new_id("REV"), "project_id": project.id,
           "principal": principal, "issued_at": iso(now_utc()), "revokes": revokes, "statement": statement}
    return _write_draft(project, rec)


def draft_consent(project: Project, identity: str, person: str, uses: list[str], days: int | None,
                  statement: str, principal: str, evidence: str) -> Path:
    rec: dict[str, Any] = {"type": "consent", "schema": "fcc.consent@1", "id": _new_id("CNS"),
                           "project_id": project.id, "principal": principal, "issued_at": iso(now_utc()),
                           "identity": identity, "person": person, "uses": uses, "evidence_ref": evidence,
                           "statement": statement}
    if days:
        rec["expires_at"] = iso(now_utc() + _dt.timedelta(days=days))
    return _write_draft(project, rec)


def _write_draft(project: Project, rec: dict[str, Any]) -> Path:
    probs = records.validate_structure(rec["type"], rec)
    if probs:
        raise ValueError("; ".join(probs))
    p = project.root / ".fcc/drafts" / f"{rec['id']}.json"
    write_json(p, rec)
    return p


def summarize(rec: dict[str, Any]) -> str:
    keep = {k: v for k, v in rec.items() if k not in ("schema",)}
    return json.dumps(keep, indent=2, ensure_ascii=False)


def sign_draft(project: Project, draft: Path, key: Path = DEFAULT_KEY, tty_path: str = "/dev/tty") -> Path:
    """Human-only: confirm on the terminal, then sign with the passphrase-protected owner key."""
    rec = json.loads(draft.read_text(encoding="utf-8"))
    kind = rec.get("type")
    if kind not in records.KINDS:
        raise ValueError("draft has no valid type")
    probs = records.validate_structure(kind, rec)
    if probs:
        raise ValueError("; ".join(probs))
    if rec.get("project_id") != project.id:
        raise ValueError("draft is for another project")
    if not key.is_file():
        raise ValueError(f"owner key {key} not found (run `fcc owner setup`)")
    if not sign.key_is_encrypted(key):
        raise ValueError("owner key has no passphrase; FilmCrewCodex refuses to sign with an unprotected key")
    try:
        # separate read and write handles: a terminal is not seekable, so a text-mode "r+" open fails on /dev/tty
        tty_in = open(tty_path, "r", encoding="utf-8")
        tty = open(tty_path, "w", encoding="utf-8")
    except (OSError, ValueError) as e:
        raise PermissionError("signing requires an interactive terminal operated by the owner "
                              f"({tty_path} unavailable: {e}); run this command yourself in a terminal") from e
    with tty_in, tty:
        tty.write("\n=== FilmCrewCodex owner signature ===\n" + summarize(rec) + "\n")
        if kind == "approval":
            for a in rec["artifacts"]:
                cur = project.root / a["path"]
                same = cur.is_file() and sha256_file(cur) == a["sha256"]
                tty.write(f"  {a['path']}: {'matches the file on disk' if same else 'DIFFERS FROM THE FILE ON DISK'}\n")
        tty.write(f"\nType the record id ({rec['id']}) to sign it, anything else to abort: ")
        tty.flush()
        answer = tty_in.readline().strip()
        if answer != rec["id"]:
            raise PermissionError("aborted by the owner")
    dest_dir = project.owner_store / records.DIRS[kind]
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / f"{rec['id']}.json"
    shutil.copy2(draft, dest)
    try:
        sign.sign_file(dest, key, kind)  # ssh-keygen asks for the passphrase on the terminal
    except Exception:
        dest.unlink(missing_ok=True)
        raise
    draft.unlink()
    return dest


def setup(key: Path = DEFAULT_KEY, principal: str = "owner") -> str:
    """Create the owner key (interactive passphrase) and the allowed_signers line to install as root."""
    if not sys.stdin.isatty():
        raise PermissionError("owner setup must be run by the owner in an interactive terminal")
    key.parent.mkdir(parents=True, exist_ok=True)
    os.chmod(key.parent, 0o700)
    if not key.exists():
        subprocess.run(["ssh-keygen", "-t", "ed25519", "-C", f"filmcrewcodex-{principal}", "-f", str(key)], check=True)
    if not sign.key_is_encrypted(key):
        raise ValueError("the key was created without a passphrase; delete it and run setup again with a passphrase")
    pub = Path(str(key) + ".pub").read_text().strip()
    line = f'{principal} namespaces="filmcrewcodex-approval,filmcrewcodex-delegation,filmcrewcodex-revocation,' \
           f'filmcrewcodex-consent" {pub}\n'
    out = key.parent / "allowed_signers"
    out.write_text(line)
    return (f"Owner key: {key} (passphrase-protected; never add it to ssh-agent).\n"
            f"Trust anchor candidate: {out}\nInstall it root-owned so the agent cannot change it:\n"
            f"  sudo install -D -m 0644 -o root -g root {out} {sign.STRICT_ANCHOR}\n")


def principal_ok(p: str) -> bool:
    return bool(re.fullmatch(r"[A-Za-z0-9._@-]+", p))
