"""Hash-chained spend ledger (ADR-0010).

The gate appends a reservation (the binding's cost estimate) for every paid operation it lets through. Each entry
carries the hash of the previous one, so edits and deletions in the middle are detected; a broken chain makes the gate
deny all paid operations under that authority until the owner reviews it. Truncating the tail is not detectable from
the ledger alone; the gate log (`state/gates.jsonl`) is compared as a second record, and the tool-side ledger
(OpenMontage) remains the authoritative spend record.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .util import canonical_json, sha256_bytes

GENESIS = "0" * 64


@dataclass
class LedgerState:
    entries: list[dict[str, Any]]
    ok: bool
    problem: str = ""

    @property
    def reserved(self) -> float:
        import math
        total = 0.0
        for e in self.entries:
            if e.get("event") == "reserve":
                v = e.get("estimate", 0)
                if not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0:
                    return float("inf")  # an invalid entry exhausts the budget rather than freeing it (audit A-03)
                total += v
        return total

    def reserved_for(self, resource: str | None) -> float:
        """Reserved total for one budget resource; entries without a resource count for every resource."""
        import math
        total = 0.0
        for e in self.entries:
            if e.get("event") != "reserve" or (resource and e.get("resource") not in (None, resource)):
                continue
            v = e.get("estimate", 0)
            if not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0:
                return float("inf")
            total += v
        return total

    def attempts(self, unit: str, operation: str) -> int:
        return sum(1 for e in self.entries
                   if e.get("event") == "reserve" and e.get("unit") == unit and e.get("operation") == operation)

    @property
    def head(self) -> str:
        return self.entries[-1]["hash"] if self.entries else GENESIS


def entry_hash(entry: dict[str, Any]) -> str:
    body = {k: v for k, v in entry.items() if k != "hash"}
    return sha256_bytes(canonical_json(body))


def read(path: Path) -> LedgerState:
    if not path.exists():
        return LedgerState([], True)
    entries: list[dict[str, Any]] = []
    prev = GENESIS
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as e:          # unreadable = not intact (fails closed, never crashes callers)
        return LedgerState([], False, f"unreadable: {e}")
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            e = json.loads(line)
        except ValueError:
            return LedgerState(entries, False, f"line {n} is not JSON")
        if e.get("prev") != prev:
            return LedgerState(entries, False, f"line {n}: chain broken (prev hash mismatch)")
        if e.get("hash") != entry_hash(e):
            return LedgerState(entries, False, f"line {n}: entry hash mismatch (edited)")
        if e.get("seq") != len(entries) + 1:
            return LedgerState(entries, False, f"line {n}: sequence gap")
        prev = e["hash"]
        entries.append(e)
    return LedgerState(entries, True)


def append(path: Path, state: LedgerState, entry: dict[str, Any]) -> dict[str, Any]:
    e = dict(entry)
    e["seq"] = len(state.entries) + 1
    e["prev"] = state.head
    e["hash"] = entry_hash(e)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(e, sort_keys=True, ensure_ascii=False) + "\n")
    state.entries.append(e)
    return e
