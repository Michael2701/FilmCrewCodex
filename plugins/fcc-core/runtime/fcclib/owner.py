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


REVIEWED_KINDS = ("reference_frame", "inputs")   # approvals that lock paid-generation inputs (G-REF-FRAME)


def review_status(project: Project, unit: str, artifacts: list[dict[str, Any]]) -> tuple[bool, str]:
    """Whether a captured independent review PASS covers exactly these artifact hashes (the G-REVIEW test). The owner
    signs inputs only after it (owner 2026-11-27: a review failing after the signature costs a second signature)."""
    from .gate import _review_pass                   # late import: gate imports the record modules this one uses
    return _review_pass(project, unit, artifacts)


def draft_approval(project: Project, unit: str | None, kind: str, artifacts: list[str], statement: str,
                   authorizes: list[str], identities: list[str] | None, principal: str,
                   expires_days: int | None, budget: dict[str, Any] | None = None,
                   unit_artifacts: list[tuple[str, str]] | None = None) -> Path:
    """Single-unit approval (`unit` + `artifacts`) or, given only `unit_artifacts` [(unit, path)], one approval that
    covers several units, each with its own files (ADR-0031)."""
    def entry(a: str) -> dict[str, Any]:
        rel = project.rel(a)
        if rel is None or not (project.root / rel).is_file():
            raise ValueError(f"artifact {a} is not a file inside the project")
        return {"path": rel, "sha256": sha256_file(project.root / rel)}

    if unit_artifacts:
        if unit or artifacts:
            raise ValueError("a multi-unit approval takes only --unit-artifact UNIT PATH (no --unit / --artifact)")
        units = list(dict.fromkeys(u for u, _ in unit_artifacts))
        arts = [{**entry(a), "unit": u} for u, a in unit_artifacts]
        subject: dict[str, Any] = {"units": units, "kind": kind}
    else:
        if not unit:
            raise ValueError("an approval needs --unit (with --artifact) or --unit-artifact UNIT PATH")
        units = [unit]
        arts = [entry(a) for a in artifacts]
        subject = {"unit": unit, "kind": kind}
    if kind in REVIEWED_KINDS:
        if identities is None:                       # G-CONSENT reads them from the newest approval of the unit
            raise ValueError("an approval of generation inputs must declare identities (--identities '' when the "
                             "frames show no real person): without them the consent gate refuses every paid step")
        missing = []
        for u in units:
            ok, why = review_status(project, u, records.approval_artifacts({"subject": subject, "artifacts": arts}, u))
            if not ok:
                missing.append(why if len(units) == 1 else f"{u}: {why}")
        if missing:
            raise ValueError(f"no owner approval of unreviewed inputs: {' '.join(missing)} Run the independent review "
                             "(/fcc-wf-review) on exactly these files first; draft the approval after its PASS.")
    rec: dict[str, Any] = {"type": "approval", "schema": "fcc.approval@1", "id": _new_id("APR"),
                           "project_id": project.id, "principal": principal, "issued_at": iso(now_utc()),
                           "subject": subject, "artifacts": arts,
                           "authorizes": authorizes, "statement": statement}
    if identities is not None:
        rec["identities"] = identities
    if expires_days:
        rec["expires_at"] = iso(now_utc() + _dt.timedelta(days=expires_days))
    if budget:
        rec["budget"] = budget
        rec["retry_limit"] = budget.pop("retry_limit", 1)
    return _write_draft(project, rec)


# ADR-0039 (C2): numbers in a delegation's plain-words statement come from its fields, never from free text — a signed
# record once said "max 2 retries" in its statement and `retry_limit: 5` in its fields. Free text that restates a
# budget, retry, attempt, unit or expiry number is refused. Creative numbers ("2 characters", "3 takes") are not: only
# budget/credit/retry/attempt/limit, day/expiry and budget-unit words count (0.7.1).
_RESTATE_RE = re.compile(
    r"(?i)(\d[\d.,]*\s*(?:[\w-]+\s+){0,2}?(?:re-?tr\w*|attempt\w*|tr(?:y|ies)\b|credits?\b|budget\w*|days?\b"
    r"|hours?\b|weeks?\b|limit\w*|max\w*|usd\b|eur\b|\$|€))"
    r"|((?:re-?tr\w*|attempt\w*|tr(?:y|ies)\b|budget\w*|credits?\b|limit\w*|max\w*|expir\w*|valid\w*|until\b|within\b"
    r"|up to\b|at most\b)\W+(?:[\w-]+\W+){0,2}?\d)")


def _restates(text: str, budget_units: list[str]) -> str | None:
    m = _RESTATE_RE.search(text or "")
    if m:
        return m.group(0)
    for u in budget_units:
        m = re.search(rf"\d[\d.,]*\s*{re.escape(u)}\b", text or "")
        if m:
            return m.group(0)
    return None


def _num(x: float) -> str:
    return f"{x:g}"


def delegation_statement(rec: dict[str, Any], caps: dict[str, dict[str, Any]], note: str = "") -> str:
    """The plain-words statement, generated from the record's own fields (and the bound per-capability caps)."""
    budgets = records.budgets_of(rec)
    bl = "; ".join(f"{_num(b['limit'])} {b['unit']}" + (f" for {', '.join(b['operations'])}" if b["operations"] else
                                                        " for every permitted operation") for b in budgets)
    caps_lower = [f"{op} {caps[op]['retry_limit']}" for op in rec["permitted_operations"]
                  if isinstance(caps.get(op, {}).get("retry_limit"), int) and caps[op]["retry_limit"] < rec["retry_limit"]]
    text = (f"Delegation {rec['id']}: the production agent may run {', '.join(rec['permitted_operations']) or 'no operations'}"
            f" on units {', '.join(rec['scope']['units'])}. Budget: {bl}. Retry limit: {rec['retry_limit']} paid "
            f"attempts per unit and operation"
            + (f" (lower where the owner-approved bindings cap a capability: {', '.join(caps_lower)})" if caps_lower else "")
            + f". Reference lock: {rec['reference_lock']}"
            + (" (the owner approves the inputs)" if rec["reference_lock"] == "owner" else " (the agent locks reviewed inputs)")
            + (". An independent review PASS is required before every paid step" if rec.get("require_review") else "")
            + f". Valid from {rec['issued_at']} until {rec['expires_at']}."
            + (f" Completion: {rec['completion']}." if rec.get("completion") else "")
            + " Reserved to the owner: " + ", ".join(rec["reserved_decisions"]) + ".")
    return text + (f" Owner's note: {note.strip()}" if note and note.strip() else "")


def draft_delegation(project: Project, units: list[str], operations: list[str], budgets: list[dict[str, Any]],
                     retry_limit: int, reference_lock: str, days: int, note: str,
                     principal: str, constraints: list[str], reserved: list[str], require_review: bool,
                     completion: str) -> Path:
    """One delegation may carry several budgets (ADR-0039: one delegation per segment) — each {unit, limit,
    operations?}, the form both gate layers already accept (records.budgets_of). The retry limit is one number per
    unit and operation: the record schema has no per-operation field, and per-capability caps belong in the
    owner-approved bindings (`capabilities.<name>.retry_limit`), which both gates apply as the lower bound."""
    if not units:
        raise ValueError("a delegation needs --units (unit patterns, e.g. 'SEG/*')")
    if not operations:
        raise ValueError("a delegation needs --operations (capability names the gate checks)")
    if not budgets:
        raise ValueError("a delegation needs at least one --budget LIMIT UNIT [OPERATION ...]")
    if not (isinstance(days, int) and days >= 1):
        raise ValueError("a delegation needs --days N (its validity in days; the expiry is part of the record)")
    if not (isinstance(retry_limit, int) and retry_limit >= 1):
        raise ValueError("--retry-limit must be a whole number >= 1")
    clean: list[dict[str, Any]] = []
    for b in budgets:
        ops = b.get("operations") or None
        if ops:
            extra = [o for o in ops if o not in operations]
            if extra:
                raise ValueError(f"budget {b.get('limit')} {b.get('unit')} names operations outside --operations: "
                                 + ", ".join(extra))
        clean.append({"unit": b.get("unit"), "limit": b.get("limit"), **({"operations": list(ops)} if ops else {})})
    for i, a in enumerate(clean):
        for c in clean[i + 1:]:
            if a["unit"] == c["unit"] and (not a.get("operations") or not c.get("operations")
                                           or set(a["operations"]) & set(c["operations"])):
                raise ValueError(f"two budgets in {a['unit']} cover the same operation; the gates could not tell "
                                 "which one to spend from (give them disjoint operations or merge them)")
    caps = project.capabilities()
    for op in operations:
        cap = caps.get(op)
        if not cap or "budget" not in cap.get("requires", ["budget"]):
            continue
        res = (cap.get("cost") or {}).get("resource")
        if res is None and len(clean) > 1:
            raise ValueError(f"{op}: the binding names no cost.resource, so with several budgets the gates cannot "
                             "pick one; give the binding a cost.resource or use one budget")
        res = res or clean[0]["unit"]
        if not [b for b in clean if b["unit"] == res and (not b.get("operations") or op in b["operations"])]:
            raise ValueError(f"{op} spends {res} (its binding's cost.resource) but no budget in {res} covers it")
    bunits = [b["unit"] for b in clean]
    for label, text in [("--statement", note), ("--completion", completion)] + [("--constraint", c) for c in constraints]:
        hit = _restates(text, bunits)
        if hit:
            raise ValueError(f"{label} restates a number ({hit!r}). Budgets, the retry limit, units and the expiry are "
                             "written into the statement from the record's fields; leave them out of the free text")
    now = now_utc()
    rec: dict[str, Any] = {
        "type": "delegation", "schema": "fcc.delegation@1", "id": _new_id("DLG"), "project_id": project.id,
        "principal": principal, "issued_at": iso(now), "expires_at": iso(now + _dt.timedelta(days=days)),
        "delegate": "FilmCrewCodex production agent", "scope": {"units": units}, "creative_constraints": constraints,
        "permitted_operations": operations,
        **({"budget": clean[0]} if len(clean) == 1 and "operations" not in clean[0] else {"budgets": clean}),
        "retry_limit": retry_limit, "reference_lock": reference_lock, "require_review": require_review,
        "reserved_decisions": reserved or ["story", "screenplay and dialogue", "character identity", "canon",
                                           "creative brief and protected decisions", "budget increase",
                                           "scope extension", "consent and rights", "purchases", "publication",
                                           "final acceptance"],
        "completion": completion, "revocation": "owner signs a revocation record or the expiry passes"}
    if not records.budgets_of(rec):
        raise ValueError("every budget needs a unit and a finite limit >= 0")
    rec["statement"] = delegation_statement(rec, caps, note)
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


def authority_scope(rec: dict[str, Any]) -> str:
    """One line for the signing terminal: what a multi-unit approval authorizes, on how many units, with one budget."""
    ops = ", ".join(rec.get("authorizes") or []) or "no operations"
    n = len(records.approval_units(rec))
    b = rec.get("budget")
    budget = (f"one shared budget of {b.get('limit')} {b.get('unit', '')}".rstrip() if isinstance(b, dict)
              else "no budget")
    return (f"authorizes {ops} on {n} units, {budget} across all of them, retry limit "
            f"{rec.get('retry_limit', 1)} per unit")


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
        expected = rec["id"]
        if kind == "approval":
            subj = rec.get("subject", {})
            reviewed = subj.get("kind") in REVIEWED_KINDS
            multi = "units" in subj
            unreviewed = []
            for u in records.approval_units(rec):
                arts = records.approval_artifacts(rec, u)
                if multi:
                    tty.write(f"  unit {u}:\n")
                for a in arts:
                    cur = project.root / a["path"]
                    same = cur.is_file() and sha256_file(cur) == a["sha256"]
                    tty.write(f"{'    ' if multi else '  '}{a['path']}: "
                              f"{'matches the file on disk' if same else 'DIFFERS FROM THE FILE ON DISK'}\n")
                if reviewed:
                    ok, why = review_status(project, u, arts)
                    if ok:
                        tty.write(f"{'    ' if multi else '  '}independent review: PASS covering these files\n")
                    else:
                        unreviewed.append((u, why))
                        if multi:
                            tty.write(f"    independent review: NONE ({why})\n")
            if multi and (rec.get("authorizes") or rec.get("budget")):
                tty.write(f"  AUTHORITY: {authority_scope(rec)}\n")
            if unreviewed:
                expected = "UNREVIEWED " + rec["id"]
                why = unreviewed[0][1] if not multi else "units " + ", ".join(u for u, _ in unreviewed)
                tty.write(f"\n  WARNING: no independent review PASS for these files ({why})\n"
                          "  The agent should not ask you to sign unreviewed inputs. To sign anyway, type\n"
                          f"  UNREVIEWED {rec['id']}\n")
        tty.write(f"\nType the record id ({rec['id']}) to sign it, anything else to abort: " if expected == rec["id"]
                  else f"\nType '{expected}' to sign it, anything else to abort: ")
        tty.flush()
        answer = tty_in.readline().strip()
        if answer != expected:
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
