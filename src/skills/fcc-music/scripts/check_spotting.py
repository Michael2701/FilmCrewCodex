#!/usr/bin/env python3
"""Check music spotting notes for the deterministic defects that make cues fail in the cut.

Usage:
  python3 check_spotting.py NOTES.(json|yaml) [--picture CURRENT_PICTURE_VERSION] [--quiet]

  --picture  the current picture (cut) version, e.g. from the EDL in production state. Cues bound to another version
             are stale and must be re-spotted or re-conformed.

Input: JSON with the standard library; YAML only if PyYAML is installed (optional, loaded on demand).
Read-only. Exit 0 = no blocking finding (F1-F3), 1 = blocking findings, 2 = usage or parse error.
Findings use the fcc-findings line format: F<class> | <item> | <evidence> | <rule> | fix=<...>.

Checks (deterministic, on the notes only):
  CK-39.D1  every cue (silence included) has an in and an out point with a position (unit + at_s, or timecode) and a
            motivation that names a story moment, not a placeholder or a clip boundary; in lies before out when both
            are comparable; cue ids are unique; a named theme exists in the thematic plan.
  function  every cue has a function: support | counterpoint | anempathetic | silence.
  rights    every cue has a rights status; a cue marked final has a cleared, licensed (with record) or not_applicable
            status; licensed songs and generated music are never not_applicable (S-P3-mus-04).
  RM-S4     every cue is bound to a picture version (notes-level `picture` or a cue-level override), with an EDL
            reference (advisory if missing); with --picture, cues bound to another version are stale.
  CK-39.D2  a cue with dialogue under it (not silence) is flagged for the masking hand-off to fcc-sound; without a
            recorded `masking_handoff` it is an advisory finding. This script never measures masking.

A pass does not prove that a cue is well placed, does the right dramatic job, respects the scoring stance, avoids
masking at its mixed level or is actually cleared: those are judgement (CK-39.J1), edited-context (CK-39.E1),
measurement by fcc-sound (CK-39.D2) and rights decisions by fcc-provenance-consent.
"""

from __future__ import annotations

import importlib
import json
import re
import sys
from pathlib import Path
from typing import Any

FUNCTIONS = {"support", "counterpoint", "anempathetic", "silence"}
FINAL_OK = {"cleared", "licensed", "not_applicable"}
PLACEHOLDERS = {"", "-", "--", "?", "tbd", "todo", "unknown", "n/a", "na", "none", "x", "same", "see above"}
CLIP_BOUNDARY = re.compile(r"\b(clip|file|segment|generation|render)\s+(start|end|begin|beginning|boundary)\b|"
                           r"\b(start|end|beginning)\s+of\s+(the\s+)?(clip|file|segment|generation|render)\b", re.I)
TIMECODE = re.compile(r"^\d{2}:\d{2}:\d{2}[:;]\d{2}$")

Finding = tuple[int, str, str, str, str]


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")  # optional dependency, YAML input only
        except ImportError as exc:
            raise ValueError("YAML input needs PyYAML; convert to JSON or install pyyaml") from exc
        return yaml.safe_load(text)
    return json.loads(text)


def num(v: Any) -> float | None:
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def check_point(cue_id: str, name: str, pt: Any, add) -> None:
    item = f"{cue_id} {name}"
    if not isinstance(pt, dict):
        add(1, item, "missing", "CK-39.D1 every cue has motivated in and out points",
            f"fix=add `{name}: {{unit, at_s, motivation}}` (or timecode)")
        return
    has_pos = (pt.get("unit") and num(pt.get("at_s")) is not None) or TIMECODE.match(str(pt.get("timecode") or ""))
    if not has_pos:
        add(1, f"{item} position", "no unit + at_s or timecode", "CK-39.D1 cue timing on the picture",
            "fix=give the unit and seconds from its start, or a timecode on a locked reel")
    mot = str(pt.get("motivation") or "").strip()
    if mot.lower() in PLACEHOLDERS or len(mot) < 3:
        add(1, f"{item} motivation", f'"{mot}"', "CK-39.D1 in/out on a motivated story moment",
            "fix=name the look, decision, cut or sound the cue enters or leaves on")
    elif CLIP_BOUNDARY.search(mot):
        add(1, f"{item} motivation", f'"{mot[:60]}"', "CK-39.D1 never a clip boundary (CK-39 signatures)",
            "fix=move the point to a story moment; prefer a sound-led entry or exit")


def check(notes: Any, current_picture: str | None = None) -> tuple[list[Finding], list[str]]:
    out: list[Finding] = []
    handoffs: list[str] = []
    add = lambda c, item, ev, rule, fix: out.append((c, item, ev, rule, fix))  # noqa: E731
    if not isinstance(notes, dict):
        return [(1, "$", type(notes).__name__, "spotting_notes must be a mapping", "fix=use the template")], []
    reel = str(notes.get("reel", "?"))
    themes = {str(t.get("id")) for t in notes.get("themes") or [] if isinstance(t, dict) and t.get("id")}
    top_pic = notes.get("picture") if isinstance(notes.get("picture"), dict) else {}
    cues = notes.get("cues")
    if not isinstance(cues, list) or not cues:
        add(1, f"{reel} cues", "missing", "spotting_notes schema", "fix=spot at least one cue (silence counts)")
        cues = []
    seen: set[str] = set()
    for i, cue in enumerate(cues):
        if not isinstance(cue, dict):
            continue
        cid = f"{reel}/{cue.get('id') or f'cues[{i}]'}"
        if cue.get("id") in seen:
            add(1, cid, "duplicate id", "CK-39.D1 one id per cue", "fix=renumber (reel-M-number)")
        seen.add(cue.get("id"))
        # in / out
        cin, cout = cue.get("in"), cue.get("out")
        check_point(cid, "in", cin, add)
        check_point(cid, "out", cout, add)
        if isinstance(cin, dict) and isinstance(cout, dict):
            a, b = num(cin.get("at_s")), num(cout.get("at_s"))
            if cin.get("unit") and cin.get("unit") == cout.get("unit") and a is not None and b is not None and b <= a:
                add(1, f"{cid} out", f"out {b} s <= in {a} s in {cin.get('unit')}", "CK-39.D1 in before out",
                    "fix=correct the points against the current picture")
            ta, tb = str(cin.get("timecode") or ""), str(cout.get("timecode") or "")
            if TIMECODE.match(ta) and TIMECODE.match(tb) and tb.replace(";", ":") <= ta.replace(";", ":"):
                add(1, f"{cid} out", f"out {tb} <= in {ta}", "CK-39.D1 in before out",
                    "fix=correct the timecodes against the locked reel")
        # function
        fn = str(cue.get("function") or "")
        if fn not in FUNCTIONS:
            add(1, f"{cid} function", f'"{fn}"' if fn else "missing", "CK-39.J1 needs a stated function per cue",
                "fix=support | counterpoint | anempathetic | silence, chosen against the scene's subtext")
        theme = cue.get("theme")
        if theme and str(theme) not in themes:
            add(1, f"{cid} theme", str(theme), "thematic plan: theme listed in `themes`",
                "fix=add the theme to the plan or correct the id")
        # rights
        rights = cue.get("rights") if isinstance(cue.get("rights"), dict) else {}
        rstat = str(rights.get("status") or "")
        route = str(cue.get("route") or "")
        if not rstat:
            add(1, f"{cid} rights.status", "missing", "rights status per cue before it is final (S-P3-mus-04)",
                "fix=record the status (unknown is allowed) and the route to fcc-provenance-consent")
        elif route in ("licensed_song", "generated") and rstat == "not_applicable":
            add(1, f"{cid} rights.status", f"{route} marked not_applicable",
                "licensed and generated music always carry a rights question (S-P3-mus-04)",
                "fix=set the real status and hand the question to fcc-provenance-consent")
        if str(cue.get("status") or "") == "final":
            if rstat not in FINAL_OK:
                add(1, f"{cid} status", f"final with rights {rstat or 'missing'}",
                    "no uncleared cue is final (fcc-music self-check)",
                    "fix=keep the cue non-final until fcc-provenance-consent records the licence or provenance")
            elif rstat != "not_applicable" and not rights.get("record"):
                add(1, f"{cid} rights.record", f"final, {rstat}, no record", "rights record per final cue",
                    "fix=cite the licence or provenance record id")
        # picture binding
        pic = cue.get("picture") if isinstance(cue.get("picture"), dict) else top_pic
        pver = str((pic or {}).get("version") or "")
        if not pver:
            add(1, f"{cid} picture", "no picture version", "RM-S4 cues bound to the picture they were spotted on",
                "fix=set `picture.version` (notes level or per cue)")
        else:
            if not (pic or {}).get("edl_ref"):
                add(4, f"{cid} picture.edl_ref", "missing", "RM-S4 binding to an EDL makes re-conforming possible",
                    "fix=cite the EDL of that picture version")
            if current_picture and pver != current_picture:
                add(1, f"{cid} picture", f"bound to {pver}; current picture {current_picture}",
                    "RM-S4 stale after a picture change (S-P3-mus-02)",
                    "fix=re-spot or re-conform from the change list, then bind to the current version")
        # dialogue under -> masking hand-off
        under = [str(x) for x in cue.get("dialogue_under") or []]
        if under and fn != "silence":
            handoffs.append(f"{cid}: {', '.join(under)}")
            if not isinstance(cue.get("masking_handoff"), dict):
                add(4, f"{cid} dialogue_under", f"{len(under)} line(s) under the cue, no masking hand-off recorded",
                    "CK-39.D2 dialogue masking is measured by fcc-sound",
                    "fix=hand the line ids to fcc-sound and record `masking_handoff`")
    return out, handoffs


def main(argv: list[str]) -> int:
    quiet = "--quiet" in argv
    args = [a for a in argv if a != "--quiet"]
    current = None
    if "--picture" in args:
        i = args.index("--picture")
        if i + 1 >= len(args):
            print(__doc__)
            return 2
        current = args[i + 1]
        del args[i:i + 2]
    if len(args) != 1 or args[0].startswith("--"):
        print(__doc__)
        return 2
    try:
        notes = load(Path(args[0]))
    except (OSError, ValueError) as exc:
        print(f"usage/parse error: {exc}", file=sys.stderr)
        return 2
    findings, handoffs = check(notes, current)
    for c, item, ev, rule, fix in findings:
        print(f"F{c} | {item} | {ev} | {rule} | {fix}")
    blocking = sum(1 for f in findings if f[0] <= 3)
    if not quiet:
        for h in handoffs:
            print(f"masking hand-off to fcc-sound (CK-39.D2): {h}")
        print(f"spotting check: {blocking} blocking, {len(findings) - blocking} advisory")
        print("A pass does not prove a cue is well placed, does its dramatic job, fits the stance, avoids masking at "
              "its mixed level or is cleared (CK-39.J1, CK-39.E1, CK-39.D2 by fcc-sound, fcc-provenance-consent).")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
