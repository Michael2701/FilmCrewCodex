"""Owner records: approvals, delegations, revocations, consent (ADR-0004, ADR-0010).

A record is a JSON file plus a detached OpenSSH signature `<file>.sig`. A record is *valid* only if:
  1. its signature verifies against the trust anchor for the record's principal and the record-type namespace,
  2. its structure validates,
  3. it names the current project,
  4. it is inside its validity window (issued_at <= now < expires_at),
  5. it has not been revoked by a valid revocation record.

A file that merely says "approved" is not authorization. Unsigned or mis-signed records are reported and ignored.
"""

from __future__ import annotations

import datetime as _dt
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from . import sign
from .util import parse_time

KINDS = ("approval", "delegation", "revocation", "consent")
DIRS = {"approval": "approvals", "delegation": "delegations", "revocation": "revocations", "consent": "consent"}

_REQUIRED = {
    "approval": {"id", "project_id", "principal", "issued_at", "subject", "artifacts", "statement"},
    "delegation": {"id", "project_id", "principal", "issued_at", "expires_at", "scope", "permitted_operations",
                   "retry_limit", "reference_lock", "reserved_decisions", "statement"},
    "revocation": {"id", "project_id", "principal", "issued_at", "revokes", "statement"},
    "consent": {"id", "project_id", "principal", "issued_at", "identity", "uses", "statement"},
}


@dataclass
class Record:
    kind: str
    path: Path
    data: dict[str, Any]
    valid: bool = False
    problems: list[str] = field(default_factory=list)

    @property
    def id(self) -> str:
        return str(self.data.get("id", self.path.stem))


def validate_structure(kind: str, data: Any) -> list[str]:
    p: list[str] = []
    if not isinstance(data, dict):
        return ["record is not a JSON object"]
    if data.get("type") != kind:
        p.append(f"type must be {kind!r}")
    if data.get("schema") != f"fcc.{kind}@1":
        p.append(f"schema must be 'fcc.{kind}@1'")
    missing = _REQUIRED[kind] - set(data)
    if missing:
        p.append("missing fields: " + ", ".join(sorted(missing)))
    for tf in ("issued_at", "expires_at"):
        if tf in data and data[tf] is not None:
            try:
                parse_time(str(data[tf]))
            except ValueError:
                p.append(f"{tf} is not an ISO-8601 time")
    if kind == "approval":
        arts = data.get("artifacts")
        if not isinstance(arts, list) or not arts:
            p.append("artifacts must be a non-empty list of {path, sha256}")
            arts = []
        else:
            for a in arts:
                if not (isinstance(a, dict) and isinstance(a.get("path"), str) and isinstance(a.get("sha256"), str)
                        and len(a["sha256"]) == 64):
                    p.append(f"bad artifact entry {a!r}")
        subj = data.get("subject")
        if not (isinstance(subj, dict) and isinstance(subj.get("kind"), str)):
            p.append("subject must be {unit, kind} or {units, kind}")
        elif "units" in subj:
            p += _multi_unit_problems(subj, arts)
        elif not isinstance(subj.get("unit"), str):
            p.append("subject must be {unit, kind} or {units, kind}")
        if "identities" in data and not isinstance(data["identities"], list):
            p.append("identities must be a list")
        if "authorizes" in data and not isinstance(data["authorizes"], list):
            p.append("authorizes must be a list of capability names")
    if kind == "delegation":
        sc = data.get("scope")
        if not (isinstance(sc, dict) and isinstance(sc.get("units"), list) and sc["units"]):
            p.append("scope.units must be a non-empty list of unit patterns")
        if not budgets_of(data):
            p.append("budget must be {unit, limit>=0} or budgets a non-empty list of {unit, limit>=0, operations?}")
        if "supersedes" in data and not isinstance(data["supersedes"], list):
            p.append("supersedes must be a list of record ids")
        if not (isinstance(data.get("retry_limit"), int) and data["retry_limit"] >= 1):
            p.append("retry_limit must be an integer >= 1 (attempts per unit and operation)")
        if data.get("reference_lock") not in ("owner", "delegated"):
            p.append("reference_lock must be 'owner' or 'delegated'")
        if not isinstance(data.get("permitted_operations"), list):
            p.append("permitted_operations must be a list")
    if kind == "revocation" and not (isinstance(data.get("revokes"), list) and data["revokes"]):
        p.append("revokes must be a non-empty list of record ids")
    if kind == "consent" and not isinstance(data.get("uses"), list):
        p.append("uses must be a list of capability names")
    return p


def _multi_unit_problems(subj: dict[str, Any], arts: list[Any]) -> list[str]:
    """A multi-unit approval (ADR-0031): subject.units lists the units; every artifact names the unit it belongs to and
    every unit has at least one artifact."""
    units = subj.get("units")
    if not (isinstance(units, list) and units and all(isinstance(u, str) and u for u in units)):
        return ["subject.units must be a non-empty list of unit names"]
    p: list[str] = []
    if len(set(units)) != len(units):
        p.append("subject.units lists a unit twice")
    if "unit" in subj:
        # mutually exclusive: an older gate reads subject.unit and would lock that unit with every artifact
        p.append("subject.unit and subject.units are mutually exclusive")
    globbed = [u for u in units if any(c in u for c in "*?[")]
    if globbed:
        p.append("subject.units must name exact units, not patterns: " + ", ".join(globbed))
    tagged: set[str] = set()
    for a in arts:
        u = a.get("unit") if isinstance(a, dict) else None
        if u not in units:
            p.append(f"artifact {a.get('path') if isinstance(a, dict) else a!r} of a multi-unit approval must carry "
                     "a unit from subject.units")
        else:
            tagged.add(u)
    missing = [u for u in units if u not in tagged]
    if missing:
        p.append("units without an artifact: " + ", ".join(missing))
    return p


def approval_units(data: dict[str, Any]) -> list[str]:
    """The units an approval covers: subject.units (multi-unit form) or [subject.unit]."""
    s = data.get("subject") or {}
    if isinstance(s.get("units"), list):
        return [u for u in s["units"] if isinstance(u, str)]
    return [s["unit"]] if isinstance(s.get("unit"), str) else []


def approval_covers(data: dict[str, Any], unit: str) -> bool:
    return unit in approval_units(data)


def approval_artifacts(data: dict[str, Any], unit: str) -> list[dict[str, Any]]:
    """The artifacts an approval locks for `unit`: in the multi-unit form only those tagged with the unit, in the
    single-unit form all of them."""
    if not approval_covers(data, unit):
        return []
    arts = data.get("artifacts") or []
    if isinstance((data.get("subject") or {}).get("units"), list):
        return [a for a in arts if a.get("unit") == unit]
    return list(arts)


def budgets_of(delegation: dict[str, Any]) -> list[dict[str, Any]]:
    """Normalized budgets [{unit, limit, operations|None}] (contract shared with the instrument); [] if malformed."""
    import math
    if "budgets" in delegation:
        raw = delegation["budgets"] if isinstance(delegation["budgets"], list) else []
    elif "budget" in delegation:
        raw = [delegation["budget"]]
    else:
        raw = []
    out = []
    for b in raw:
        lim = b.get("limit") if isinstance(b, dict) else None
        if not (isinstance(b, dict) and isinstance(b.get("unit"), str) and b["unit"]
                and isinstance(lim, (int, float)) and not isinstance(lim, bool) and math.isfinite(lim) and lim >= 0):
            return []
        ops = b.get("operations")
        if ops is not None and not (isinstance(ops, list) and all(isinstance(x, str) for x in ops)):
            return []
        out.append({"unit": b["unit"], "limit": float(lim), "operations": ops})
    return out


def newest(recs: list["Record"]) -> tuple["Record | None", str]:
    """Newest by issued_at as a time; two different records at the same instant are ambiguous (CONTRACT rule 5)."""
    if not recs:
        return None, ""
    key = lambda r: parse_time(r.data["issued_at"])  # noqa: E731
    top = max(recs, key=key)
    tie = [r for r in recs if key(r) == key(top) and r.id != top.id]
    if tie:
        return None, f"records {top.id} and {tie[0].id} are issued at the same instant; the owner must re-issue one"
    return top, ""


def load_kind(store: Path, kind: str, project_id: str, anchor: Path, now: _dt.datetime,
              check_time: bool = True) -> list[Record]:
    out: list[Record] = []
    d = store / DIRS[kind]
    if not d.is_dir():
        return out
    for f in sorted(d.glob("*.json")):
        try:
            raw = f.read_bytes()
            data = json.loads(raw.decode("utf-8"))
        except (OSError, ValueError) as e:
            out.append(Record(kind, f, {}, False, [f"unreadable: {e}"]))
            continue
        rec = Record(kind, f, data if isinstance(data, dict) else {})
        rec.problems = validate_structure(kind, data)
        if not rec.problems:
            ok, why = sign.verify_file(f, str(data.get("principal")), kind, anchor, data=raw)
            if not ok:
                rec.problems.append(f"signature: {why}")
        if not rec.problems and data.get("project_id") != project_id:
            rec.problems.append(f"project_id {data.get('project_id')!r} is not this project ({project_id!r})")
        if not rec.problems and check_time:
            if parse_time(data["issued_at"]) > now:
                rec.problems.append("issued in the future")
            exp = data.get("expires_at")
            if exp and parse_time(exp) <= now:
                rec.problems.append(f"expired at {exp}")
        rec.valid = not rec.problems
        out.append(rec)
    return out


@dataclass
class OwnerStore:
    approvals: list[Record]
    delegations: list[Record]
    revocations: list[Record]
    consents: list[Record]
    revoked_ids: set[str]

    def valid(self, kind: str) -> list[Record]:
        recs = {"approval": self.approvals, "delegation": self.delegations, "consent": self.consents,
                "revocation": self.revocations}[kind]
        return [r for r in recs if r.valid and r.id not in self.revoked_ids]

    def invalid(self) -> list[Record]:
        return [r for r in self.approvals + self.delegations + self.revocations + self.consents if not r.valid]


def load_store(store: Path, project_id: str, anchor: Path, now: _dt.datetime) -> OwnerStore:
    revs = load_kind(store, "revocation", project_id, anchor, now, check_time=False)
    revoked: set[str] = set()
    for r in revs:
        if r.valid:
            revoked.update(str(x) for x in r.data["revokes"])
    delegations = load_kind(store, "delegation", project_id, anchor, now)
    for r in load_kind(store, "delegation", project_id, anchor, now, check_time=False):
        if r.valid:   # explicit supersession is permanent, even after the superseding record expires
            revoked.update(str(x) for x in r.data.get("supersedes", []) or [])
    return OwnerStore(
        approvals=load_kind(store, "approval", project_id, anchor, now),
        delegations=delegations,
        revocations=revs,
        consents=load_kind(store, "consent", project_id, anchor, now),
        revoked_ids=revoked,
    )
