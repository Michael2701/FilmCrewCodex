#!/usr/bin/env python3
"""Check a revision proposal set against the locked screenplay it quotes (fcc-screenwriting).

Usage:
  python3 check_revision_proposal.py PROPOSAL.(json|yaml) [--locked SCREENPLAY_TEXT] [--quiet]

  --locked  the approved/locked screenplay file the originals were quoted from. Without it, RP-03 and RP-09 cannot
            run and are reported as UNKNOWN (F4), never as a pass.

Input: JSON with the standard library; YAML only if PyYAML is installed (optional, loaded on demand).
Read-only on every input (the screenplay is only hashed and read). Exit 0 = no blocking finding (F1-F3),
1 = blocking findings, 2 = usage or parse error.
Findings use the fcc-findings line format: F<class> | <item> | <evidence> | <rule> | fix=<...>.

Checks:
  RP-01 kind, screenplay.status (draft|approved|locked), a human writer_of_record (authorship is human)
  RP-02 item fields and enums (scene, original, type, reason.ref/text, meaning_change, voice_risk, impact, status)
  RP-03 `original` occurs verbatim (whitespace-normalised) in the locked text
  RP-04 meaning_change other than none needs story_impact; dialogue/structural changes are never "none"
  RP-05 proposed identical to original (no-op)
  RP-06 status is draft-for-owner: the skill never accepts or applies (fcc-authority R-A4)
  RP-07 proposed text required unless type is unfilmable-flag|question; those need a question with options
  RP-08 impact names units and what the change invalidates (fcc-wf-change-request prices it)
  RP-09 screenplay.sha256 matches the locked file (an edited or different file is not the version quoted)
  RP-10 approved/locked text: every item reserved: true and a decision_owner named

A pass does not prove that a proposal keeps the meaning or the writer's voice, or that it is worth making: the
meaning-change class is the author's claim, checked by fcc-story-development, the writer and the owner.
"""

from __future__ import annotations

import hashlib
import importlib
import json
import re
import sys
from pathlib import Path
from typing import Any

Finding = tuple[int, str, str, str, str]
STATUS = {"draft", "approved", "locked"}
TYPES = {"clarify-presence", "blocking-critical", "shootable-intent", "unfilmable-flag", "screen-terms", "format",
         "dialogue", "structural", "continuity", "question"}
MEANING = {"none", "possible", "yes"}
VOICE = {"low", "medium", "high"}
NO_TEXT_OK = {"unfilmable-flag", "question"}
MACHINE_AUTHOR = re.compile(r"(\bfcc-|\bai\b|\bmodel\b|\bassistant\b|\bagent\b|\bgenerated\b)", re.I)


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")  # optional dependency, YAML input only
        except ImportError as exc:
            raise ValueError("YAML input needs PyYAML; convert to JSON or install pyyaml") from exc
        return yaml.safe_load(text)
    return json.loads(text)


def ws(s: Any) -> str:
    s = str(s or "").replace("’", "'").replace("‘", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[*_]", "", s)  # markdown emphasis is not part of the words
    return " ".join(s.split())


def check(doc: Any, locked_text: str | None = None, locked_sha: str | None = None) -> list[Finding]:
    if not isinstance(doc, dict) or doc.get("kind") != "revision_proposal":
        raise ValueError("top level must be a mapping with kind: revision_proposal")
    out: list[Finding] = []
    add = lambda c, i, e, r, f: out.append((c, i, e, r, f))  # noqa: E731
    sp = doc.get("screenplay") or {}
    status = str(sp.get("status", "")).lower()
    if status not in STATUS:
        add(1, "screenplay.status", f"{sp.get('status')!r}", "RP-01 text status explicit [P1:15 RQ-31]",
            "fix=record draft|approved|locked; treat as locked until known")
    wor = str(sp.get("writer_of_record") or "").strip()
    if not wor:
        add(4, "screenplay.writer_of_record", "missing", "RP-01 authorship is human", "fix=name the human writer")
    elif MACHINE_AUTHOR.search(wor):
        add(1, "screenplay.writer_of_record", f"{wor!r}", "RP-01 no authorship claim for a machine "
            "[S-AN-53, S-GAP-21]", "fix=name the human writer of record")
    locked = status in ("approved", "locked")
    if locked and not doc.get("decision_owner"):
        add(1, "decision_owner", "missing", "RP-10 reserved: owner/writer decides", "fix=decision_owner: owner|writer")
    if locked_sha and sp.get("sha256") and str(sp["sha256"]).lower() != locked_sha:
        add(1, "screenplay.sha256", f"header {str(sp['sha256'])[:12]}… vs file {locked_sha[:12]}…",
            "RP-09 originals quoted from a different file (locked file edited or wrong version)",
            "fix=restore the locked file or re-quote from the version in force")
    if locked_text is None:
        add(4, "items", "no --locked text given", "RP-03 verbatim check UNKNOWN (not a pass)",
            "fix=run with --locked <screenplay>")
    norm_locked = ws(locked_text) if locked_text is not None else None
    items = doc.get("items") or []
    if not items:
        add(4, "items", "empty", "RP-02 at least one item", "fix=add items or drop the proposal")
    seen: set[str] = set()
    for n, it in enumerate(items):
        if not isinstance(it, dict):
            add(1, f"items[{n}]", "not a mapping", "RP-02 item structure", "fix=use the template")
            continue
        iid = str(it.get("id") or f"items[{n}]")
        if iid in seen:
            add(1, iid, "duplicate id", "RP-02 unique ids", "fix=renumber")
        seen.add(iid)
        for f in ("scene", "original"):
            if not str(it.get(f) or "").strip():
                add(1, f"{iid}.{f}", "missing", f"RP-02 {f} required", f"fix=add {f}")
        typ = it.get("type")
        if typ not in TYPES:
            add(1, f"{iid}.type", f"{typ!r}", "RP-02 type enum", "fix=one of " + "|".join(sorted(TYPES)))
        reason = it.get("reason") or {}
        if not isinstance(reason, dict) or not reason.get("ref") or not reason.get("text"):
            add(1, f"{iid}.reason", f"{reason!r}", "RP-02 reason has ref (note/finding/production) and text",
                "fix=trace the change to its note or production issue")
        mc = it.get("meaning_change")
        if mc not in MEANING:
            add(1, f"{iid}.meaning_change", f"{mc!r}", "RP-02 meaning_change none|possible|yes", "fix=classify")
        if it.get("voice_risk") not in VOICE:
            add(4, f"{iid}.voice_risk", f"{it.get('voice_risk')!r}", "RP-02 voice_risk low|medium|high",
                "fix=state the voice risk")
        st = it.get("status")
        if st != "draft-for-owner":
            add(1, f"{iid}.status", f"{st!r}", "RP-06 the skill never accepts or applies (fcc-authority R-A4)",
                "fix=status: draft-for-owner; the owner records acceptance")
        if locked and it.get("reserved") is not True:
            add(1, f"{iid}.reserved", f"{it.get('reserved')!r} on {status} text",
                "RP-10 changes to approved screenplay are reserved", "fix=reserved: true")
        if mc in ("possible", "yes") and not str(it.get("story_impact") or "").strip():
            add(1, f"{iid}.story_impact", f"meaning_change={mc}", "RP-04 state the story impact; "
                "fcc-story-development reviews", "fix=describe what changes for events, knowledge, relationships")
        if typ in ("dialogue", "structural") and mc == "none":
            add(1, f"{iid}.meaning_change", f"type {typ} classified none", "RP-04 dialogue/structure changes are "
                "never meaning-neutral", "fix=possible or yes, with story_impact")
        prop = it.get("proposed")
        if prop is None or not str(prop).strip():
            if typ not in NO_TEXT_OK:
                add(1, f"{iid}.proposed", "missing", "RP-07 proposed text required for this type",
                    "fix=write the proposed text or change type to unfilmable-flag|question")
            elif not str(it.get("question") or "").strip():
                add(4, f"{iid}.question", "flag without options", "RP-07 a flag asks a question with options",
                    "fix=give the owner options (incl. no text change)")
        elif ws(prop) == ws(it.get("original")):
            add(4, f"{iid}.proposed", "identical to original", "RP-05 no-op proposal", "fix=drop the item")
        imp = it.get("impact") or {}
        if not isinstance(imp, dict) or not imp.get("units"):
            add(4, f"{iid}.impact.units", "missing", "RP-08 name the units that use the line",
                "fix=list scene/shot units")
        elif "invalidates" not in imp:
            add(4, f"{iid}.impact.invalidates", "missing", "RP-08 state what acceptance invalidates",
                "fix=list locks/frames/clips, or [] if nothing")
        if norm_locked is not None and str(it.get("original") or "").strip():
            if ws(it["original"]) not in norm_locked:
                add(1, f"{iid}.original", f"{ws(it['original'])[:60]!r} not found", "RP-03 original quoted verbatim "
                    "from the locked text", "fix=copy the exact text from the version in force")
    return out


def main(argv: list[str]) -> int:
    quiet = "--quiet" in argv
    args = [a for a in argv if a != "--quiet"]
    locked_path = None
    if "--locked" in args:
        i = args.index("--locked")
        if i + 1 >= len(args):
            print(__doc__)
            return 2
        locked_path = args[i + 1]
        del args[i:i + 2]
    if len(args) != 1 or args[0].startswith("--"):
        print(__doc__)
        return 2
    try:
        doc = load(Path(args[0]))
        locked_text = locked_sha = None
        if locked_path:
            raw = Path(locked_path).read_bytes()
            locked_sha = hashlib.sha256(raw).hexdigest()
            locked_text = raw.decode("utf-8")
        findings = check(doc, locked_text, locked_sha)
    except (OSError, ValueError, UnicodeDecodeError) as exc:
        print(f"usage/parse error: {exc}", file=sys.stderr)
        return 2
    for c, item, ev, rule, fix in findings:
        print(f"F{c} | {item} | {ev} | {rule} | {fix}")
    blocking = sum(1 for f in findings if f[0] <= 3)
    if not quiet:
        print(f"revision_proposal check: {blocking} blocking, {len(findings) - blocking} advisory")
        print("A pass does not prove the proposal keeps the meaning or the writer's voice; fcc-story-development, the "
              "writer and the owner judge that.")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
