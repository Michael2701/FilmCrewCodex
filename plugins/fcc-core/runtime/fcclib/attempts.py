"""Attempt outcomes and the repeat gate (ADR-0035; owner 2026-11-28: cost and speed).

Every paid generation attempt gets an outcome record: pick or reject, the failure class of a reject, what was observed,
and the input hashes it was made from. The records are a hash-chained ledger (`<ledger_dir>/attempts.jsonl`), written
by `fcc attempt`.

G-REPEAT: when a unit's last two rejects for an operation share a failure class (no pick since), the next paid
attempt needs an independent inputs review PASS of the current locked inputs that ADDRESSES that class. The review
names what in the inputs caused it and what changed (`ADDRESSES: <class> — …` in the review record). A hypothesis is
checked free, by the review, before it is paid for. Changing the inputs alone does not clear the gate: four paid
attempts each changed the inputs and still failed the same way, and the free review had passed the inputs that caused
it.
"""
from __future__ import annotations

import fcntl
import re
from typing import Any

from . import ledger
from .project import Project
from .util import iso, now_utc, sha256_file

VERDICTS = ("pick", "reject")
CLASS_RE = re.compile(r"^[A-Z][A-Z0-9-]{1,63}$")


def _path(project: Project):
    return project.ledger_dir / "attempts.jsonl"


def record(project: Project, unit: str, operation: str, verdict: str, failure_class: str | None,
           observed: str, inputs: list[dict[str, Any]], take: str | None = None) -> dict[str, Any]:
    if verdict not in VERDICTS:
        raise ValueError(f"verdict must be one of {VERDICTS}")
    if verdict == "reject":
        if not failure_class or not CLASS_RE.match(failure_class):
            raise ValueError("a reject needs --failure-class (e.g. F-CAMERA-PULLBACK: capitals, digits, '-')")
        if not observed.strip():
            raise ValueError("a reject needs --observed: what the take shows")
    entry = {"event": "attempt", "at": iso(now_utc()), "unit": unit, "operation": operation, "verdict": verdict,
             "failure_class": failure_class if verdict == "reject" else None, "observed": observed.strip(),
             "inputs": inputs, **({"take": take} if take else {})}
    lp = _path(project)
    lp.parent.mkdir(parents=True, exist_ok=True)
    with open(str(lp) + ".lock", "a+") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        st = ledger.read(lp)
        if not st.ok:
            raise ValueError(f"attempt ledger broken ({st.problem}); the owner reviews it before more records")
        ledger.append(lp, st, entry)
    return entry


def history(project: Project, unit: str, operation: str | None = None) -> tuple[list[dict[str, Any]], str | None]:
    """(the unit's attempt records, oldest first; a problem when the ledger is broken)."""
    st = ledger.read(_path(project))
    if not st.ok:
        return [], f"attempt ledger failed its integrity check ({st.problem})"
    return [e for e in st.entries if e.get("event") == "attempt" and e.get("unit") == unit
            and (operation is None or e.get("operation") == operation)], None


def repeated_class(entries: list[dict[str, Any]]) -> str | None:
    """The failure class of the last two rejects when it is the same and no pick came after the first of them."""
    rejects = []
    for e in reversed(entries):
        if e.get("verdict") == "pick":
            break
        if e.get("verdict") == "reject":
            rejects.append(e.get("failure_class"))
            if len(rejects) == 2:
                break
    return rejects[0] if len(rejects) == 2 and rejects[0] and rejects[0] == rejects[1] else None


def lock_hashes(project: Project, unit: str) -> list[dict[str, Any]]:
    """The unit's current lock record artifacts with their hashes now (empty when the unit has no lock)."""
    import json
    from .gate import _unit_file
    lf = project.locks_dir / f"{_unit_file(unit)}.json"
    if not lf.is_file():
        return []
    arts = json.loads(lf.read_text(encoding="utf-8")).get("artifacts") or []
    out = []
    for a in arts:
        f = project.root / a["path"]
        out.append({"path": a["path"], "sha256": sha256_file(f) if f.is_file() else None})
    return out
