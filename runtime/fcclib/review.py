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
# ADR-0039: verdict lines are read in the shapes reviewers really write — plain, bold, a list bullet (`- VERDICT:`), a
# heading (`## UNIT-VERDICT:`) — and a self-corrected token (`FAIL? No — PASS`) counts as its answer. A record whose
# verdict still cannot be read is refused at capture (CaptureRefused), never stored as UNKNOWN.
_LEAD = r"^[ \t>]*(?:[-*+][ \t]+|\d+[.)][ \t]+|#{1,6}[ \t]*)?[ \t*_`]*"
VERDICT_LINE_RE = re.compile(_LEAD + r"VERDICT\b[ \t*_`]*:?[ \t*_`]*(?P<rest>[^\n]*)$", re.M)
UNIT_VERDICT_LINE_RE = re.compile(_LEAD + r"UNIT[- ]VERDICT\b[ \t*_`]*:?[ \t*_`]*(?P<rest>[^\n]*)$", re.M)
_TOKEN_RE = re.compile(r"\b(PASS|FAIL|UNKNOWN)\b(\s*\?)?")
VERDICT_RE = VERDICT_LINE_RE      # kept for callers of the old name
PACKET_RE = re.compile(_LEAD + r"PACKET\b[ \t*_`]*:?[ \t*_`]*([A-Za-z0-9._-]+)", re.M)
_RANK = {"PASS": 0, "UNKNOWN": 1, "FAIL": 2}
EXPECTED_VERDICT = "VERDICT: PASS|FAIL|UNKNOWN"
EXPECTED_UNIT_VERDICT = "UNIT-VERDICT: <unit> PASS|FAIL|UNKNOWN"
FINDING_RE = re.compile(r"^\s*(?:[-*]\s*|\|\s*)?\**F([1-5])\**\s*\|", re.M)
# ADR-0035: a review that finds the cause of a repeated failure class in the inputs says so on its own line
ADDRESSES_RE = re.compile(r"^\s*\**ADDRESSES:?\**:?\s*([A-Z][A-Z0-9-]{1,63})\b", re.M)
UNIT_SECTION_RE = re.compile(r"^[ \t]*(?:#{1,6}[ \t]*|\*\*[ \t]*)Unit\b[ \t*]*:?[ \t*]*`?([^\s`*]+)`?.*$", re.M)


class CaptureRefused(ValueError):
    """The reviewer's final message has no readable verdict: nothing is stored (ADR-0039)."""


# ADR-0040 (blind review C-1): the verdict is the FIRST token after the label. A negation before it (`Not PASS`), two
# different answers on one line (`PASS, not FAIL`) or the echoed template (`PASS|FAIL|UNKNOWN`) is unreadable and
# refuses the record; only a self-correction (`FAIL? No — PASS`: a token ending in `?` is a question) reads its answer.
_MARKUP_RE = re.compile(r"[*_`]")
_SEP = r"[\s:=>\u2014\u2013-]*"
_ANSWER_RE = re.compile(r"(?P<v>PASS|FAIL|UNKNOWN)\b(?!\s*\?)")
_SELF_CORRECT_RE = re.compile(r"(?:(?:PASS|FAIL|UNKNOWN)\s*\?" + r"[\s,.;:\u2014\u2013-]*(?:(?i:no|nope)\b)?"
                              + r"[\s,.;:\u2014\u2013-]*)+(?P<v>PASS|FAIL|UNKNOWN)\b(?!\s*\?)")
_TEMPLATE_RE = re.compile(r"\b(?:PASS|FAIL|UNKNOWN)\s*[|/]\s*(?:PASS|FAIL|UNKNOWN)\b")
_UNIT_SLOT_RE = re.compile(r"`?((?=[^\s`]*[0-9/])(?!(?:PASS|FAIL|UNKNOWN)\b)[^\s`]+)`?[\s:]+")
_NEGATION_RE = re.compile(r"\b(?:not|no|never|cannot|without|isn't|doesn't|don't|won't|can't|fails? to)\b|n't\b", re.I)


def _token(rest: str, expected: str = EXPECTED_VERDICT) -> str | None:
    """The verdict a line states: the first token after the label (markup stripped). None when the line names no
    verdict at all (or only asks one); CaptureRefused when it names one but not readably (ADR-0040)."""
    s = re.sub(r"^" + _SEP, "", _MARKUP_RE.sub("", rest).strip())
    if not any(not q for _, q in _TOKEN_RE.findall(s)):
        return None                                  # no answer on this line (prose, or a question only)

    def refuse(why: str) -> None:
        raise CaptureRefused(f"the verdict line `{rest.strip()[:80]}` {why}. Write your complete review record again "
                             f"as your final message with the verdict as the first word after the label, exactly "
                             f"`{expected}` with ONE of the three words.")
    if _TEMPLATE_RE.search(s):
        refuse("repeats the expected-shape template instead of choosing one word")
    m = _SELF_CORRECT_RE.match(s) or _ANSWER_RE.match(s)
    if not m:
        head = s[: _TOKEN_RE.search(s).start()]
        refuse("negates the verdict" if _NEGATION_RE.search(head) else "does not start with the verdict")
    v = m.group("v")
    others = {t for t, q in _TOKEN_RE.findall(s[m.end():]) if not q} - {v}
    if others:
        refuse(f"names more than one verdict ({v} and {', '.join(sorted(others))})")
    return v


def _without_unit_slot(rest: str) -> str:
    """`UNIT-VERDICT: <unit> PASS`: drop the id in the unit slot (a word with a digit or `/`, not a verdict)."""
    r = rest.strip().replace("*", "")
    m = _UNIT_SLOT_RE.match(r)
    return r[m.end():] if m else rest


def _final_verdict(msg: str) -> str | None:
    """The last readable `VERDICT:` line counts (audit A-08)."""
    found = [v for v in (_token(m.group("rest")) for m in VERDICT_LINE_RE.finditer(msg)) if v]
    return found[-1] if found else None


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


def owner_approved_hashes(project: Project, anchor: Path, policy: str) -> dict[str, str]:
    """sha256 → id of a valid (signed, unexpired, unrevoked) owner approval that lists those exact bytes."""
    from . import records, sign
    if not sign.check_anchor(anchor, policy).ok:
        return {}
    store = records.load_store(project.owner_store, project.id, anchor, now_utc())
    out: dict[str, str] = {}
    for r in store.valid("approval"):
        for a in r.data.get("artifacts") or []:
            if isinstance(a, dict) and isinstance(a.get("sha256"), str):
                out.setdefault(a["sha256"], r.id)
    return out


def _passed_unchanged(project: Project, kind: str) -> dict[tuple[str, str], str]:
    """(unit, sha256) → packet id of an earlier captured PASS (0 blocking) of the same kind that covered those bytes."""
    st = ledger.read(project.ledger_dir / "reviews.jsonl")
    if not st.ok:
        return {}
    out: dict[tuple[str, str], str] = {}
    for e in st.entries:
        if e.get("event") != "review" or e.get("verdict") != "PASS" or int(e.get("blocking", 1)) != 0:
            continue
        rec = project.root / str(e.get("record", ""))
        if not rec.is_file() or sha256_file(rec) != e.get("record_sha256"):
            continue                                   # an edited record vouches for nothing
        try:
            pk = json.loads((project.packets_dir / str(e.get("packet")) / "MANIFEST.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if pk.get("kind") != kind:
            continue
        for a in e.get("artifacts") or []:
            if isinstance(a, dict) and a.get("sha256"):
                out.setdefault((str(e.get("unit")), a["sha256"]), str(e.get("packet")))
    return out


def build_packet(project: Project, packet_id: str, unit: str, artifacts: list[str], requirements: list[str],
                 dimensions: list[str], kind: str = "plan",
                 unit_artifacts: list[tuple[str, str]] | None = None,
                 approved_hashes: dict[str, str] | None = None) -> Path:
    """One packet for one unit, or (``unit_artifacts``: (unit, path) pairs) one packet for several units of a batch,
    each artifact tagged with its unit (ADR-0035). The attempt history of every unit (fcc attempt) travels in the
    packet as a requirement, so the reviewer sees what failed before.

    ADR-0039: an artifact whose exact bytes the owner approved (``approved_hashes``, from valid signed approvals) or an
    earlier PASS of the same unit and kind already covered is marked `unchanged` in the manifest. The reviewer checks
    only its consistency with the new inputs, not its own merits again; it stays in the manifest and in the captured
    record's hash coverage, so G-REVIEW still requires the PASS to cover it."""
    units = list(dict.fromkeys(u for u, _ in unit_artifacts)) if unit_artifacts else [unit]
    if unit_artifacts:
        artifacts = list(dict.fromkeys(list(artifacts) + [a for _, a in unit_artifacts]))   # a shared file once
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
    if unit_artifacts:
        owner_of: dict[str, list[str]] = {}
        for u, a in unit_artifacts:
            owner_of.setdefault(project.rel(a), []).append(u)
        for e in entries:
            if e["role"] != "artifact":
                continue
            hits = [(len(r), us) for r, us in owner_of.items() if e["path"] == r or e["path"].startswith(r.rstrip("/") + "/")]
            if not hits:
                shutil.rmtree(dest, ignore_errors=True)
                raise ValueError(f"artifact {e['path']} belongs to no unit (use --unit-artifact UNIT PATH for every artifact)")
            best = max(h[0] for h in hits)                # the most specific path names the unit(s)
            us = list(dict.fromkeys(u for n, lst in hits if n == best for u in lst))
            e["unit"] = us[0]
            e["units"] = us                               # a file shared by several units counts for each (T35)
    prior = _passed_unchanged(project, kind)
    for e in entries:
        if e["role"] != "artifact":
            continue
        basis = (approved_hashes or {}).get(e["sha256"])
        if basis:
            e["unchanged"] = {"basis": "owner approval", "record": basis}
            continue
        hit = next((prior[(u, e["sha256"])] for u in (e.get("units") or [unit]) if (u, e["sha256"]) in prior), None)
        if hit:
            e["unchanged"] = {"basis": "earlier review PASS", "record": hit}
    from . import attempts
    for u in units:
        hist, problem = attempts.history(project, u)
        if problem:
            shutil.rmtree(dest, ignore_errors=True)
            raise ValueError(problem)
        if hist:
            rel = f"attempt_history/{re.sub(r'[^A-Za-z0-9._-]', '_', u)}-{sha256_bytes(u.encode())[:8]}.json"
            out = dest / "requirement" / rel
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(json.dumps([{k: e.get(k) for k in ("at", "operation", "verdict", "failure_class", "observed",
                                                                "take")} for e in hist], indent=1, ensure_ascii=False),
                           encoding="utf-8")
            entries.append({"role": "requirement", "path": rel, "sha256": sha256_file(out), "generated": True,
                            "unit": u})
    manifest = {"schema": "fcc.review_packet@1", "id": packet_id, "unit": unit if not unit_artifacts else "",
                "kind": kind, "dimensions": dimensions, "created_at": iso(now_utc()), "files": entries,
                **({"units": units} if unit_artifacts else {})}
    write_json(dest / "MANIFEST.json", manifest)
    unit_line = (f"Units: {', '.join(units)} — write one `## Unit: <id>` section per unit, each ending with its own "
                 "`UNIT-VERDICT: <id> PASS|FAIL|UNKNOWN` line" if unit_artifacts else f"Unit: {unit}")
    (dest / "README.md").write_text(
        f"# Review packet {packet_id}\n\n{unit_line}. Kind: {kind}. Dimensions: {', '.join(dimensions) or 'all relevant'}.\n"
        + ("`requirement/attempt_history/` lists the earlier paid attempts and why they were rejected: when one "
           "failure class repeats, find its cause in these inputs and write `ADDRESSES: <class> — <cause> — <what "
           "changed>` (or a blocking finding when the cause is still there).\n" if any(
               e.get("generated") for e in entries) else "")
        +
        "`artifact/` holds what is under review; `requirement/` holds the approved screenplay, canon and approved "
        "decisions it must satisfy. MANIFEST.json lists every file with its sha256.\n"
        + (_unchanged_note([e for e in entries if e.get("unchanged")])), encoding="utf-8")
    dest.rename(final)
    return final


def _unchanged_note(entries: list[dict[str, Any]]) -> str:
    if not entries:
        return ""
    rows = "".join(f"- `artifact/{e['path']}` — {e['unchanged']['basis']} {e['unchanged']['record']} (same sha256)\n"
                   for e in entries)
    return ("\n## Approved and unchanged — not re-judged\n" + rows +
            "These files are byte-identical to an owner-approved file or to one an earlier review of this unit and "
            "kind passed. Do not judge them on their own merits again. Check only whether the NEW inputs are "
            "consistent with them (identity, scale, facing, wardrobe, props, light) and whether they still fit this "
            "unit's requirements; a contradiction is a finding against the new input, or against the use of the old "
            "file here. Your verdict covers them: the review record still counts every file in MANIFEST.json.\n")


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
    m = PACKET_RE.search(msg)
    if not m:
        raise CaptureRefused("the record has no `PACKET: <id>` line. Write your complete review record again as your "
                             "final message: first line `PACKET: <id>` (the packet you reviewed), last line "
                             f"`{EXPECTED_VERDICT}`.")
    pid = m.group(1)
    mf = project.packets_dir / pid / "MANIFEST.json"
    if not mf.is_file():
        return f"packet {pid} not found; nothing captured"
    manifest = json.loads(mf.read_text(encoding="utf-8"))
    act = _active(project)
    if pid not in act:
        return f"packet {pid} was not delegated through the gate (or is already captured); nothing captured"
    verdict, blocking, per_unit = parse_record(msg, manifest, pid)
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
            "manifest_sha256": sha256_file(mf), "per_unit": per_unit}
    write_json(md.with_suffix(".json"), meta)
    lp = project.ledger_dir / "reviews.jsonl"
    lp.parent.mkdir(parents=True, exist_ok=True)
    with open(str(lp) + ".lock", "a+") as lk:  # concurrent captures must not break the chain (audit A-15)
        import fcntl
        fcntl.flock(lk, fcntl.LOCK_EX)
        st = ledger.read(lp)
        if not st.ok:
            return f"review ledger broken ({st.problem}); record {md.name} written but not counted"
        for u, r in per_unit.items():           # one ledger entry per unit: G-REVIEW and G-REPEAT read them per unit
            arts = [f for f in meta["artifacts"] if not manifest.get("units") or u in (f.get("units") or [f.get("unit")])]
            ledger.append(lp, st, {"event": "review", "packet": pid, "unit": u, "verdict": r["verdict"],
                                   "blocking": r["blocking"], "addresses": r["addresses"], "record": meta["record"],
                                   "record_sha256": meta["record_sha256"], "artifacts": arts,
                                   "captured_at": meta["captured_at"]})
            st = ledger.read(lp)
        act = _active(project)
        act.pop(pid, None)
        _set_active(project, act)
    return f"captured review {pid}: {verdict}, {blocking} blocking" + (
        "; " + ", ".join(f"{u} {r['verdict']}" for u, r in per_unit.items()) if manifest.get("units") else "")


def parse_record(msg: str, manifest: dict[str, Any], pid: str = "") -> tuple[str, int, dict[str, dict[str, Any]]]:
    """The verdict, the blocking-finding count and the per-unit verdicts of a reviewer's final message, without
    storing anything (capture and read-only replays use it). Raises CaptureRefused when a verdict cannot be read."""
    pid = pid or str(manifest.get("id") or "")
    verdict = _final_verdict(msg)
    blocking = sum(1 for c in FINDING_RE.findall(msg) if c in "123")
    if manifest.get("units"):
        per_unit = _per_unit(msg, manifest)           # raises CaptureRefused when a unit's verdict is unreadable
        if verdict is None:                           # no overall line: the worst unit verdict is the overall one
            verdict = max((r["verdict"] for r in per_unit.values()), key=lambda v: _RANK[v])
    else:
        if verdict is None:                           # a single unit written with its UNIT-VERDICT line only
            uv = [v for v in (_token(_without_unit_slot(x.group("rest")), EXPECTED_UNIT_VERDICT)
                              for x in UNIT_VERDICT_LINE_RE.finditer(msg)) if v]
            verdict = uv[-1] if uv else None
        if verdict is None:
            raise CaptureRefused(f"no readable verdict in the record of packet {pid}. Write your complete review "
                                 f"record again as your final message, ending with the line `{EXPECTED_VERDICT}` "
                                 "(one of the three words; UNKNOWN when a requested dimension could not be checked).")
        per_unit = None
    if blocking and verdict == "PASS":
        verdict = "FAIL"  # a PASS with cited blocking findings is inconsistent; the findings win
    if per_unit is None:
        per_unit = {manifest.get("unit"): {"verdict": verdict, "blocking": blocking,
                                           "addresses": sorted(set(ADDRESSES_RE.findall(msg)))}}
    return verdict, blocking, per_unit


def _per_unit(msg: str, manifest: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """A multi-unit record: one `## Unit: <id>` section per unit; its verdict is its `UNIT-VERDICT: <id> …` line, its
    blocking findings and ADDRESSES lines are the section's own. A packet of one unit may omit the section (the whole
    record is that unit's), and its verdict may be the record's final `VERDICT:` line. A unit whose verdict cannot be
    read refuses the whole record (CaptureRefused, ADR-0039): it is never stored as UNKNOWN."""
    units = list(manifest["units"])
    by_len = sorted(units, key=len, reverse=True)       # the most specific id first (006.1B10 before 006.1B1)
    # every `## Unit:` heading bounds a section, also one whose id is not in the manifest (its content is not counted)
    marks = [(m.start(), m.group(1).rstrip(":.,")) for m in UNIT_SECTION_RE.finditer(msg)]
    if not any(u in units for _, u in marks) and len(units) == 1:
        marks = [(0, units[0])]                         # a one-unit packet written without its own `## Unit:` section
    stray = sorted({u for _, u in marks if u not in units})
    if stray:                                           # its findings would belong to no unit: rewrite, never drop
        raise CaptureRefused(f"section(s) `## Unit: {', '.join(stray)}` name no unit of this packet (units: "
                             f"{', '.join(units)}). Write your complete review record again as your final message with "
                             f"one `## Unit: <id>` section per unit, using the ids exactly as MANIFEST.json lists them.")
    out = {u: {"verdicts": [], "blocking": 0, "addresses": set()} for u in units}
    # blocking findings outside every unit section (a preamble) count for every unit: fail closed
    shared = sum(1 for c in FINDING_RE.findall(msg[: marks[0][0]] if marks else msg) if c in "123")
    for i, (start, u) in enumerate(marks):
        if u not in out:
            continue
        body = msg[start: marks[i + 1][0] if i + 1 < len(marks) else len(msg)]
        r = out[u]                       # a unit written twice: the worst verdict and every finding count
        r["blocking"] += sum(1 for c in FINDING_RE.findall(body) if c in "123")
        r["addresses"] |= set(ADDRESSES_RE.findall(body))
    for m in UNIT_VERDICT_LINE_RE.finditer(msg):
        rest = m.group("rest").strip()
        named = next((u for u in by_len if re.match(rf"`?{re.escape(u)}`?(?![A-Za-z0-9._/-])", rest)), None)
        if named:
            rest = rest[rest.index(named) + len(named):]
        else:                            # `UNIT-VERDICT: PASS` inside a section names that section's unit
            inside = [u for s0, u in marks if s0 <= m.start()]
            named = inside[-1] if inside and inside[-1] in out else None
            rest = _without_unit_slot(rest)      # a misspelt id in the `<unit>` slot (`S03 FAIL`)
        v = _token(rest, EXPECTED_UNIT_VERDICT)
        if named and v:
            out[named]["verdicts"].append(v)
    if len(units) == 1 and not out[units[0]]["verdicts"]:
        v = _final_verdict(msg)
        if v:
            out[units[0]]["verdicts"].append(v)
    missing = [u for u in units if not out[u]["verdicts"]]
    if missing:
        raise CaptureRefused(
            f"no readable verdict for unit(s) {', '.join(missing)}. Write your complete review record again as your "
            f"final message: one `## Unit: <id>` section per unit, each ending with its own line "
            f"`{EXPECTED_UNIT_VERDICT}` (for example `UNIT-VERDICT: {missing[0]} PASS`), and the last line "
            f"`{EXPECTED_VERDICT}`.")
    final = {}
    for u, r in out.items():
        v = max(r["verdicts"], key=lambda x: _RANK[x])
        b = r["blocking"] + shared
        final[u] = {"verdict": "FAIL" if b and v == "PASS" else v, "blocking": b, "addresses": sorted(r["addresses"])}
    return final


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
