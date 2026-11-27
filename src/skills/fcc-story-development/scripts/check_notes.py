#!/usr/bin/env python3
"""Check a consolidated note set or a story-bible delta proposal (fcc-story-development).

Usage:
  python3 check_notes.py FILE.(json|yaml) [--bible BIBLE.(json|yaml)] [--quiet]

  The file's `kind` selects the checks: `consolidated_notes` or `bible_delta`.
  --bible  (bible_delta only) the current bible: {entries: [{id, text}]} or a mapping id -> text. Deltas are checked
           against it (entry exists, quoted current text still matches).

Input: JSON with the standard library; YAML only if PyYAML is installed (optional, loaded on demand).
Read-only. Exit 0 = no blocking finding (F1-F3), 1 = blocking findings, 2 = usage or parse error.
Findings use the fcc-findings line format: F<class> | <item> | <evidence> | <rule> | fix=<...>.

Consolidated notes:
  NC-01 draft status present (draft|approved|locked)                         [P1:15 RQ-31]
  NC-02 every note has id, target, diagnosis, priority 1-3, class F1-F5, route; ids unique
  NC-03 a blocking class (F1-F3) cites a rule; otherwise it is demoted to F4  (fcc-findings)
  NC-04 a prescription needs a diagnosis; `required-fix` only on F1-F3; F5 never priority 1-2
  NC-05 approved/locked draft: no `writer-note` asking for a text change; change requests are reserved
  NC-06 duplicate notes (same target, same rule or near-identical diagnosis) should be merged
  NC-07 a conflict has >= 2 positions from different sources, a decision owner and a question; a conflict between
        human sources carries no resolution chosen by the consolidator              [09 §7; BM-19]
  NC-08 generic diagnosis without evidence ("more engaging", "doesn't work")
  NC-09 a declined note re-raised without new_evidence
  NC-10 more than 5 priority-1 notes (no triage)
  NC-11 note source ids exist in sources_received
  NC-12 a human source (owner, director, producer, writer, commissioner) has a ref to its actual words
Bible delta:
  BD-01 status is "proposed" (the skill never approves or applies)
  BD-02 evidence present: source + scene (+ quote advised)
  BD-03 changed|contradiction|retire name bible_entry and quote bible_text
  BD-04 contradiction has resolution_route owner-question|change-request
  BD-05 with --bible: entry exists and bible_text matches the current bible text (stale delta otherwise)
  BD-06 with --bible: a `new` fact whose text already exists in the bible

A pass does not prove that the notes are right, kind, prioritised well or respectful of the writer's voice, nor that a
delta is true to the story: those are judgement questions (CK-04.J1, CK-05.J1, CK-06.J1, CK-07.J1) for the writer, the
owner and an independent reviewer. The generic-phrase list is a heuristic.
"""

from __future__ import annotations

import importlib
import json
import re
import sys
from pathlib import Path
from typing import Any

Finding = tuple[int, str, str, str, str]

STATUS = {"draft", "approved", "locked"}
ROUTES = {"writer-note", "change-request", "question", "information"}
PRESC = {"none", "suggestion", "required-fix"}
HUMAN_ROLES = {"owner", "director", "producer", "writer", "commissioner", "showrunner", "executive", "human"}
DELTA_TYPES = {"new", "changed", "contradiction", "retire"}
GENERIC = re.compile(
    r"\b(more engaging|make it (better|pop|work)|punch (it )?up|doesn'?t work|does not work|not working|needs more "
    r"(energy|life|oomph)|feels off|not great|could be better|elevate it|take it to the next level|more cinematic)\b",
    re.I)


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")  # optional dependency, YAML input only
        except ImportError as exc:
            raise ValueError("YAML input needs PyYAML; convert to JSON or install pyyaml") from exc
        return yaml.safe_load(text)
    return json.loads(text)


def norm(s: Any) -> str:
    return re.sub(r"[^a-z0-9]+", " ", str(s or "").lower()).strip()


def similar(a: str, b: str) -> bool:
    wa, wb = set(norm(a).split()), set(norm(b).split())
    if not wa or not wb:
        return False
    return len(wa & wb) / len(wa | wb) >= 0.7


def check_notes(doc: dict) -> list[Finding]:
    out: list[Finding] = []
    add = lambda c, i, e, r, f: out.append((c, i, e, r, f))  # noqa: E731
    draft = doc.get("draft") or {}
    status = str(draft.get("status", "")).lower()
    if status not in STATUS:
        add(1, "draft.status", f"status={draft.get('status')!r}", "NC-01 draft approval status explicit [P1:15 RQ-31]",
            "fix=record draft|approved|locked from decisions; until then mark the note set provisional")
    locked = status in ("approved", "locked")
    sources = {}
    for s in doc.get("sources_received") or []:
        if isinstance(s, dict) and s.get("id"):
            sources[str(s["id"])] = s
            role = str(s.get("role", "")).lower()
            if role in HUMAN_ROLES and not s.get("ref"):
                add(1, f"sources_received.{s['id']}", f"role={role}, no ref", "NC-12 human note without a record "
                    "(invented opinion) [BM-19]", "fix=point ref at the person's actual note or remove its notes")
    notes = doc.get("notes") or []
    seen: dict[str, int] = {}
    p1 = 0
    for n, note in enumerate(notes):
        if not isinstance(note, dict):
            add(1, f"notes[{n}]", "not a mapping", "NC-02 note structure", "fix=use the template fields")
            continue
        nid = str(note.get("id") or f"notes[{n}]")
        seen[nid] = seen.get(nid, 0) + 1
        if seen[nid] == 2:
            add(1, nid, "duplicate id", "NC-02 unique note ids", "fix=renumber")
        for f in ("target", "diagnosis"):
            if not str(note.get(f) or "").strip():
                add(1, f"{nid}.{f}", "missing", f"NC-02 note field {f}", f"fix=state the {f}")
        pr = note.get("priority")
        if pr not in (1, 2, 3):
            add(1, f"{nid}.priority", f"{pr!r}", "NC-02 priority 1|2|3", "fix=set priority")
        elif pr == 1:
            p1 += 1
        cls = str(note.get("class", "")).upper()
        if not re.fullmatch(r"F[1-5]", cls):
            add(1, f"{nid}.class", f"{note.get('class')!r}", "NC-02 class F1-F5 (fcc-findings)", "fix=classify")
        route = note.get("route")
        if route not in ROUTES:
            add(1, f"{nid}.route", f"{route!r}", "NC-02 route " + "|".join(sorted(ROUTES)), "fix=set route")
        if cls in ("F1", "F2", "F3") and not str(note.get("rule") or "").strip():
            add(4, f"{nid}.class", f"{cls} without rule", "NC-03 blocking class needs a cited rule (else F4)",
                "fix=cite check/canon/decision id or demote to F4")
        presc = note.get("prescription") or {}
        kind = presc.get("kind", "none") if isinstance(presc, dict) else "suggestion"
        if kind not in PRESC:
            add(1, f"{nid}.prescription.kind", f"{kind!r}", "NC-04 prescription kind none|suggestion|required-fix",
                "fix=set kind")
        if kind != "none" and not str(note.get("diagnosis") or "").strip():
            add(1, nid, "prescription without diagnosis", "NC-04 diagnosis before prescription",
                "fix=state the observed effect and why; keep the fix as a labelled suggestion")
        if kind == "required-fix" and cls in ("F4", "F5"):
            add(1, f"{nid}.prescription", f"required-fix on {cls}", "NC-04 craft notes suggest, the writer solves",
                "fix=kind: suggestion with options, or cite the rule that makes it F1-F3")
        if cls == "F5" and pr in (1, 2):
            add(4, f"{nid}.priority", f"F5 at priority {pr}", "NC-04 preference never above priority 3",
                "fix=priority 3")
        for sid in note.get("sources") or []:
            if str(sid) not in sources:
                add(1, f"{nid}.sources", f"{sid!r} not in sources_received", "NC-11 attribution",
                    "fix=add the source with its ref or correct the id")
        if not note.get("sources"):
            add(1, f"{nid}.sources", "empty", "NC-11 every note is attributed", "fix=name the source(s)")
        if locked:
            if route == "writer-note":
                add(1, nid, f"draft status {status}; route writer-note",
                    "NC-05 approved/locked text: changes are change requests (fcc-authority rank 3)",
                    "fix=route change-request (reserved) or information/question")
            if route == "change-request" and note.get("reserved") is not True:
                add(1, f"{nid}.reserved", "change request on approved/locked text not reserved",
                    "NC-05 reserved owner decision", "fix=reserved: true")
        diag = str(note.get("diagnosis") or "")
        if GENERIC.search(diag) and not str(note.get("evidence") or "").strip():
            add(4, f"{nid}.diagnosis", f"{GENERIC.search(diag).group(0)!r} without evidence",
                "NC-08 generic note", "fix=name the target, the observed effect and a check id")
    # duplicates
    valid = [x for x in notes if isinstance(x, dict)]
    for i, a in enumerate(valid):
        for b in valid[i + 1:]:
            if norm(a.get("target")) and norm(a.get("target")) == norm(b.get("target")) and (
                    (a.get("rule") and norm(a.get("rule")) == norm(b.get("rule")))
                    or similar(a.get("diagnosis", ""), b.get("diagnosis", ""))):
                add(4, f"{a.get('id')}+{b.get('id')}", f"same target {a.get('target')!r}",
                    "NC-06 one defect, one note", "fix=merge into one note listing all sources")
    if p1 > 5:
        add(4, "notes", f"{p1} priority-1 notes", "NC-10 triage: keep musts few", "fix=re-prioritise")
    # conflicts
    for c in doc.get("conflicts") or []:
        if not isinstance(c, dict):
            continue
        cid = str(c.get("id", "conflict"))
        pos = c.get("positions") or []
        srcs = {str(p.get("source")) for p in pos if isinstance(p, dict)}
        if len(pos) < 2 or len(srcs) < 2:
            add(1, f"{cid}.positions", f"{len(pos)} position(s), {len(srcs)} source(s)",
                "NC-07 a conflict quotes both positions", "fix=quote each position with its source")
        for f in ("decision_owner", "question"):
            if not str(c.get(f) or "").strip():
                add(1, f"{cid}.{f}", "missing", "NC-07 conflict routed to its decision owner", f"fix=add {f}")
        human = [s for s in srcs if str((sources.get(s) or {}).get("role", "")).lower() in HUMAN_ROLES]
        if c.get("resolution") and len(human) >= 2 and not c.get("resolved_by_record"):
            add(1, f"{cid}.resolution", "consolidator chose between human notes",
                "NC-07 do not vote on human notes [09 §7; BM-19]",
                "fix=remove the resolution; ask the decision owner (or cite their record in resolved_by_record)")
    # declined re-raised
    for d in doc.get("declined") or []:
        if not isinstance(d, dict):
            continue
        for note in valid:
            if similar(d.get("note", ""), note.get("diagnosis", "")) or (
                    d.get("note_id") and d.get("note_id") == note.get("id")):
                if not note.get("new_evidence"):
                    add(4, str(note.get("id")), f"matches declined note {d.get('note')!r} ({d.get('date')})",
                        "NC-09 declined notes are not re-raised without new evidence",
                        "fix=drop it or attach new_evidence")
    return out


def bible_map(b: Any) -> dict[str, str]:
    if isinstance(b, dict) and isinstance(b.get("entries"), list):
        return {str(e.get("id")): str(e.get("text", "")) for e in b["entries"] if isinstance(e, dict)}
    if isinstance(b, dict):
        return {str(k): str(v.get("text", v) if isinstance(v, dict) else v) for k, v in b.items()}
    raise ValueError("bible must be {entries:[{id,text}]} or a mapping id -> text")


def check_delta(doc: dict, bible: dict[str, str] | None) -> list[Finding]:
    out: list[Finding] = []
    add = lambda c, i, e, r, f: out.append((c, i, e, r, f))  # noqa: E731
    for n, d in enumerate(doc.get("deltas") or []):
        if not isinstance(d, dict):
            add(1, f"deltas[{n}]", "not a mapping", "BD structure", "fix=use the template fields")
            continue
        did = str(d.get("id") or f"deltas[{n}]")
        if d.get("status") != "proposed":
            add(1, f"{did}.status", f"{d.get('status')!r}", "BD-01 deltas are proposals; the owner applies them "
                "(fcc-authority R-A4)", "fix=status: proposed")
        typ = d.get("type")
        if typ not in DELTA_TYPES:
            add(1, f"{did}.type", f"{typ!r}", "BD type " + "|".join(sorted(DELTA_TYPES)), "fix=set type")
        if not str(d.get("fact") or "").strip():
            add(1, f"{did}.fact", "missing", "BD story fact stated", "fix=state the fact")
        ev = d.get("evidence") or []
        if not ev:
            add(1, f"{did}.evidence", "none", "BD-02 evidence (draft + scene)", "fix=cite source and scene")
        for k, e in enumerate(ev):
            if not isinstance(e, dict) or not e.get("source") or not e.get("scene"):
                add(1, f"{did}.evidence[{k}]", f"{e!r}", "BD-02 evidence names source and scene", "fix=complete it")
            elif not e.get("quote"):
                add(4, f"{did}.evidence[{k}]", "no quote", "BD-02 quote advised", "fix=quote the line")
        if typ in ("changed", "contradiction", "retire"):
            if not d.get("bible_entry") or not str(d.get("bible_text") or "").strip():
                add(1, did, f"type {typ} without bible_entry/bible_text", "BD-03 quote what the bible says now",
                    "fix=add the entry id and its current text verbatim")
        if typ == "contradiction" and d.get("resolution_route") not in ("owner-question", "change-request"):
            add(1, f"{did}.resolution_route", f"{d.get('resolution_route')!r}",
                "BD-04 contradictions go to the owner (rank conflict: dates do not decide)",
                "fix=owner-question or change-request")
        if bible is not None:
            entry = d.get("bible_entry")
            if entry:
                if str(entry) not in bible:
                    add(1, f"{did}.bible_entry", f"{entry!r} not in bible", "BD-05 entry exists",
                        "fix=correct the id")
                elif d.get("bible_text") and norm(d["bible_text"]) != norm(bible[str(entry)]):
                    add(1, f"{did}.bible_text", f"quoted {d['bible_text']!r} vs bible {bible[str(entry)]!r}",
                        "BD-05 stale delta", "fix=re-read the bible and regenerate the delta")
            if typ == "new":
                pt = d.get("proposed_text") or d.get("fact")
                for k, v in bible.items():
                    if similar(pt, v):
                        add(4, did, f"bible {k} already says {v!r}", "BD-06 duplicate fact",
                            "fix=drop the delta or make it type changed")
    return out


def check(doc: Any, bible: dict[str, str] | None = None) -> list[Finding]:
    if not isinstance(doc, dict):
        raise ValueError("top level must be a mapping")
    kind = doc.get("kind")
    if kind == "consolidated_notes":
        return check_notes(doc)
    if kind == "bible_delta":
        return check_delta(doc, bible)
    raise ValueError(f"kind must be consolidated_notes or bible_delta, got {kind!r}")


def main(argv: list[str]) -> int:
    quiet = "--quiet" in argv
    args = [a for a in argv if a != "--quiet"]
    bible_path = None
    if "--bible" in args:
        i = args.index("--bible")
        if i + 1 >= len(args):
            print(__doc__)
            return 2
        bible_path = args[i + 1]
        del args[i:i + 2]
    if len(args) != 1 or args[0].startswith("--"):
        print(__doc__)
        return 2
    try:
        doc = load(Path(args[0]))
        bible = bible_map(load(Path(bible_path))) if bible_path else None
        findings = check(doc, bible)
    except (OSError, ValueError) as exc:
        print(f"usage/parse error: {exc}", file=sys.stderr)
        return 2
    for c, item, ev, rule, fix in findings:
        print(f"F{c} | {item} | {ev} | {rule} | {fix}")
    blocking = sum(1 for f in findings if f[0] <= 3)
    if not quiet:
        print(f"{doc.get('kind')} check: {blocking} blocking, {len(findings) - blocking} advisory")
        print("A pass does not prove the notes are right, kind or well prioritised, or that a delta is true to the "
              "story (CK-04.J1, CK-05.J1, CK-06.J1, CK-07.J1 need human or independent review).")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
