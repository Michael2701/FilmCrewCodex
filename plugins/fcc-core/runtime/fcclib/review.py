"""Independent reviewer isolation (ADR-0008; Phase 2 `11`).

Structural isolation, not instructions:
  1. `fcc review packet` copies only the artifact under review, the approved requirements and the rubric selection
     into `.fcc/review-packets/<id>/` (author notes are refused).
  2. The delegation prompt to the `fcc-reviewer` agent must be exactly `Review packet: <id>` (+ optional
     `Dimensions:` line), so the authoring agent cannot pass its rationale in the message.
  3. While `agent_type` is the reviewer, every Read/Glob/Grep must stay inside that packet; Bash/Write/Edit are denied.
  4. The reviewer's final message is captured by the SubagentStop hook into `reviews/<id>.md` + `.json` and recorded
     in the hash-chained review ledger; tool calls cannot write under `reviews/`.
"""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path
from typing import Any

from . import ledger
from .project import Project
from .util import iso, now_utc, sha256_bytes, sha256_file, write_json

PROMPT_RE = re.compile(r"^\s*Review packet:\s*(?P<id>[A-Za-z0-9._-]+)\s*(?:\n\s*Dimensions:\s*(?P<dims>[A-Za-z0-9 ,_-]+))?\s*$")
VERDICT_RE = re.compile(r"^\s*\**VERDICT:?\**:?\s*\**(PASS|FAIL|UNKNOWN)\b", re.M)
FINDING_RE = re.compile(r"^\s*(?:[-*]\s*|\|\s*)?\**F([1-5])\**\s*\|", re.M)


def _deny(reason: str) -> dict[str, Any]:
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                   "permissionDecisionReason": reason}}


ACTIVE_FILE = ".active.json"


def _active(project: Project) -> dict[str, str]:
    """Packets delegated to a reviewer and not yet captured: {packet_id: delegated_at}."""
    f = project.packets_dir / ACTIVE_FILE
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
        return d if isinstance(d, dict) else {}
    except (OSError, ValueError):
        return {}


def _set_active(project: Project, d: dict[str, str]) -> None:
    project.packets_dir.mkdir(parents=True, exist_ok=True)
    write_json(project.packets_dir / ACTIVE_FILE, d)


def active_reviews(project: Project) -> list[str]:
    return sorted(_active(project))


def reviewer_access(project: Project, tool: str, tin: dict[str, Any], cwd: Path,
                    payload: dict[str, Any] | None = None) -> dict[str, Any] | None:
    """The reviewer reads only packets currently delegated to a reviewer (audit A-07, A-13)."""
    if tool not in ("Read", "Glob", "Grep"):
        return _deny(f"fcc-reviewer is read-only inside its review packet; {tool} is not available to it.")
    packets = [(project.packets_dir / pid).resolve() for pid in _active(project)]
    target = tin.get("file_path") or tin.get("path") or str(cwd)
    pattern = str(tin.get("pattern", "")) if tool == "Glob" else ""
    if ".." in pattern or pattern.startswith(("/", "~")) or "{" in pattern:
        return _deny("fcc-reviewer: Glob patterns must be relative, without `..` or braces, inside the review packet.")
    if tool == "Grep" and str(tin.get("glob", "")).startswith(("/", "..")):
        return _deny("fcc-reviewer: Grep glob filters must stay inside the review packet.")
    p = Path(target)
    if not p.is_absolute():
        p = cwd / p
    p = p.resolve()  # symlinks inside a packet that point outside resolve outside and are refused
    for pk in packets:
        if p == pk or pk in p.parents:
            return None
    return _deny("fcc-reviewer may read only the review packet it was given (.fcc/review-packets/<id>/, rubrics are "
                 f"in its rubric/ folder); {p} is outside. Pass path=<packet dir> to Glob/Grep.")


def check_delegation_prompt(project: Project, tin: dict[str, Any],
                            payload: dict[str, Any] | None = None) -> dict[str, Any] | None:
    prompt = str(tin.get("prompt", ""))
    m = PROMPT_RE.match(prompt)
    if not m:
        return _deny("The fcc-reviewer delegation message must be exactly 'Review packet: <id>' (optionally a second "
                     "line 'Dimensions: a, b'). Everything the reviewer needs is in the packet; author rationale "
                     "must not be passed (blind review).")
    pid = m.group("id")
    pk = project.packets_dir / pid
    if not (pk / "MANIFEST.json").is_file():
        return _deny(f"Review packet {pid} does not exist; build it with `fcc review packet`.")
    if (project.reviews_dir / f"{pid}.json").exists():
        return _deny(f"Packet {pid} was already reviewed; re-review uses a new packet and a fresh reviewer.")
    act = _active(project)
    act[pid] = iso(now_utc())
    _set_active(project, act)
    return None


def build_packet(project: Project, packet_id: str, unit: str, artifacts: list[str], requirements: list[str],
                 dimensions: list[str], kind: str = "plan") -> Path:
    if not re.fullmatch(r"[A-Za-z0-9._-]+", packet_id):
        raise ValueError("packet id may contain only letters, digits, . _ -")
    final = project.packets_dir / packet_id
    if final.exists():
        raise ValueError(f"packet {packet_id} already exists (packets are immutable; use a new id)")
    dest = project.packets_dir / f".{packet_id}.building"
    if dest.exists():
        shutil.rmtree(dest)
    try:
        _fill_packet(project, dest, artifacts, requirements)
    except Exception:
        shutil.rmtree(dest, ignore_errors=True)  # a refused packet leaves nothing behind (audit C-16)
        raise
    entries = json.loads((dest / ".entries.json").read_text(encoding="utf-8"))
    (dest / ".entries.json").unlink()
    manifest = {"schema": "fcc.review_packet@1", "id": packet_id, "unit": unit, "kind": kind,
                "dimensions": dimensions, "created_at": iso(now_utc()), "files": entries}
    write_json(dest / "MANIFEST.json", manifest)
    (dest / "README.md").write_text(
        f"# Review packet {packet_id}\n\nUnit: {unit}. Kind: {kind}. Dimensions: {', '.join(dimensions) or 'all relevant'}.\n"
        "`artifact/` holds what is under review; `requirement/` holds the approved screenplay, canon and approved "
        "decisions it must satisfy. MANIFEST.json lists every file with its sha256.\n", encoding="utf-8")
    dest.rename(final)
    return final


def _without_keys(obj, keys: set):
    if isinstance(obj, dict):
        return {k: _without_keys(v, keys) for k, v in obj.items() if k not in keys}
    if isinstance(obj, list):
        return [_without_keys(v, keys) for v in obj]
    return obj


def _fill_packet(project: Project, dest: Path, artifacts: list[str], requirements: list[str]) -> None:
    entries = []
    for role, paths in (("artifact", artifacts), ("requirement", requirements)):
        for raw in paths:
            rel = project.rel(raw)
            if rel is None:
                raise ValueError(f"{raw} is outside the project")
            if project.is_author_note(rel):
                raise ValueError(f"{rel} is an author note; blind review never receives author rationale")
            src = project.root / rel
            if not src.exists():
                raise ValueError(f"{rel} does not exist")
            files = [src] if src.is_file() else sorted(x for x in src.rglob("*") if x.is_file())
            for f in files:
                frel = f.relative_to(project.root).as_posix()
                real = project.rel(f.resolve())
                if real is None:
                    raise ValueError(f"{frel} resolves outside the project (symlink); refused")
                if project.is_author_note(frel) or project.is_author_note(real):
                    if f == src:
                        raise ValueError(f"{frel} is (or links to) an author note; blind review never receives it")
                    continue
                out = dest / role / frel
                out.parent.mkdir(parents=True, exist_ok=True)
                entry = {"role": role, "path": frel, "sha256": sha256_file(f)}
                strip = set(project.data.get("author_note_keys") or [])
                if strip and f.suffix == ".json":
                    # rationale written INTO an artifact (L-10): JSON keys the project names as author notes are
                    # removed from the reviewer's copy; the entry keeps the hash of the reviewed original
                    try:
                        data = json.loads(f.read_text(encoding="utf-8"))
                        out.write_text(json.dumps(_without_keys(data, strip), indent=1, ensure_ascii=False),
                                       encoding="utf-8")
                        entry["filtered_keys"] = sorted(strip)
                    except (OSError, ValueError):
                        shutil.copy2(f, out)
                else:
                    shutil.copy2(f, out)
                entries.append(entry)
    dest.mkdir(parents=True, exist_ok=True)
    rub = Path(__file__).resolve().parent.parent / "rubrics"
    if rub.is_dir():  # the review skill's rubrics travel inside the packet: the reviewer never reads outside it
        shutil.copytree(rub, dest / "rubric")
    (dest / ".entries.json").write_text(json.dumps(entries), encoding="utf-8")


def capture(project: Project, payload: dict[str, Any]) -> str:
    """SubagentStop: persist the reviewer's own final message as the review record."""
    msg = str(payload.get("last_assistant_message") or "")
    m = re.search(r"^\s*PACKET:\s*([A-Za-z0-9._-]+)", msg, re.M)
    if not m:
        return "no PACKET line in reviewer output; nothing captured"
    pid = m.group(1)
    mf = project.packets_dir / pid / "MANIFEST.json"
    if not mf.is_file():
        return f"packet {pid} not found; nothing captured"
    manifest = json.loads(mf.read_text(encoding="utf-8"))
    act = _active(project)
    if pid not in act:
        return f"packet {pid} was not delegated through the gate (or is already captured); nothing captured"
    verdicts = VERDICT_RE.findall(msg)
    verdict = verdicts[-1] if verdicts else "UNKNOWN"  # the final verdict line counts (audit A-08)
    blocking = sum(1 for c in FINDING_RE.findall(msg) if c in "123")
    if blocking and verdict == "PASS":
        verdict = "FAIL"  # a PASS with cited blocking findings is inconsistent; the findings win
    project.reviews_dir.mkdir(parents=True, exist_ok=True)
    md = project.reviews_dir / f"{pid}.md"
    n = 1
    while md.exists():
        n += 1
        md = project.reviews_dir / f"{pid}.r{n}.md"
    md.write_text(msg, encoding="utf-8")
    meta = {"schema": "fcc.review_record@1", "packet": pid, "unit": manifest.get("unit"), "verdict": verdict,
            "blocking": blocking, "captured_at": iso(now_utc()), "agent_type": payload.get("agent_type"),
            "record": md.relative_to(project.root).as_posix(), "record_sha256": sha256_file(md),
            "artifacts": [f for f in manifest["files"] if f["role"] == "artifact"],
            "manifest_sha256": sha256_file(mf)}
    write_json(md.with_suffix(".json"), meta)
    lp = project.ledger_dir / "reviews.jsonl"
    lp.parent.mkdir(parents=True, exist_ok=True)
    with open(str(lp) + ".lock", "a+") as lk:  # concurrent captures must not break the chain (audit A-15)
        import fcntl
        fcntl.flock(lk, fcntl.LOCK_EX)
        st = ledger.read(lp)
        if not st.ok:
            return f"review ledger broken ({st.problem}); record {md.name} written but not counted"
        ledger.append(lp, st, {"event": "review", **{k: meta[k] for k in
                                                       ("packet", "unit", "verdict", "blocking", "record",
                                                        "record_sha256", "artifacts", "captured_at")}})
        act = _active(project)
        act.pop(pid, None)
        _set_active(project, act)
    return f"captured review {pid}: {verdict}, {blocking} blocking"


def verify_reviews(project: Project) -> list[str]:
    """Report review records whose content no longer matches the ledger (edited after capture)."""
    out = []
    st = ledger.read(project.ledger_dir / "reviews.jsonl")
    if not st.ok:
        return [f"review ledger broken: {st.problem}"]
    for e in st.entries:
        p = project.root / e["record"]
        if not p.is_file():
            out.append(f"{e['record']}: missing")
        elif sha256_file(p) != e["record_sha256"]:
            out.append(f"{e['record']}: edited after capture")
    return out


def digest_message(msg: str) -> str:
    return sha256_bytes(msg.encode("utf-8"))
