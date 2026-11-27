#!/usr/bin/env python3
"""Check that a cue sheet (fcc.cue_sheet@1) covers every action beat and off-screen source of a scene.

Usage:
  python3 -I check_cue_coverage.py CUE_SHEET SOURCE [SOURCE ...] [--edl PICKS.json] [--tol 0.5] [--list] [--quiet]

SOURCE files (JSON, or YAML when PyYAML is installed) are recognised by their `schema` field or shape:
  fcc.blocking@1          interactions[] -> blocking:<id>; door_states keys that change angle -> door:<door>@<t>;
                          track moves (position change >= 0.3 m between keys) -> move:<character>@<t>
  fcc.performance_spec@1  beats[].performances[].interactions[] -> perf:<beat>/<character>/<n>;
                          targets of kind sound_source / offscreen_person -> offscreen:<target id>;
                          stimuli `sound:<cue id>` must name an existing cue
  fcc.generation_spec@1   beats[] -> gen:<unit>/<beat id>
  fcc.continuity_ledger@1 script_actions[] -> script:<id>  (no time: must be covered explicitly)
  shot list               {"shots": [{"id", "actions": [{"id", "t_s", "text"}]}]} -> shot:<shot>/<action id>
--edl: {"version": "...", "picks": {unit: pick}} = the CURRENT picture. Cues timed on another pick are stale.
--list prints the extracted action ids (to fill `covers`) and exits 0.

Checks (fcc-findings line format):
  CS-D0  structure: schema id, units, picture binding present, unique ids            (CK-38.D2)
  CS-D1  every action has a cue or a silent entry: explicitly via `covers`, or a cue of the same unit whose span
         contains the action time within --tol (reported as F4 so the author makes it explicit)   (CK-38.D2, RQ-16)
  CS-D2  off-screen sources have a cue (source offscreen:<id> or covers) or a declared silence     (CK-38, RQ-25)
  CS-D3  cues bound to the current picture: cue.pick == picture.picks[unit] == --edl picks[unit]    (RM-S4)
  CS-D4  every unit with cues or a picture pick sits under an ambience bed; adjacent units in the same space and time
         under different beds = possible ambience jump at the cut (F4)                              (CK-38.D1)
  CS-D5  silent reasons are real (not "none", "n/a", "tbd"); off-screen cues state a world position (CK-37.D1)
  CS-D6  performance stimuli `sound:<cue>` reference an existing cue                                (CK-26, RM-P3)

Exit 0 = PASS (only F4/F5 information), 1 = F1-F3 findings or UNKNOWN, 2 = usage or parse error.

What a pass does not prove: that the cues sound right, sit at the right level or perspective (CK-37.M1/J1, mix
review), that the sheet matches the screenplay (only the given sources are read; independent review re-extracts),
that the picture really shows the actions at those times (measure on the current pick), or that the scene needs no
more sound than its actions (offscreen life and design are judgement, CK-38.J1).
"""

from __future__ import annotations

import importlib
import json
import math
import sys
from pathlib import Path
from typing import Any

EMPTY_REASONS = {"", "none", "n/a", "na", "tbd", "todo", "silent", "no sound", "-", "?"}
MOVE_M = 0.3


class Report:
    def __init__(self) -> None:
        self.lines: list[tuple[str, str]] = []

    def add(self, cls: str, item: str, evidence: str, rule: str, fix: str = "", origin: str = "sound") -> None:
        s = f"{cls} | {item} | {evidence} | {rule}"
        if origin and cls in ("F1", "F2", "F3"):
            s += f" | origin={origin}"
        if fix:
            s += f" | fix={fix}"
        self.lines.append((cls, s))

    def blocking(self) -> int:
        return sum(1 for c, _ in self.lines if c in ("F1", "F2", "F3", "UNKNOWN"))


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")  # optional, YAML input only
        except ImportError as exc:
            raise ValueError("YAML input needs PyYAML; convert to JSON or install pyyaml") from exc
        return yaml.safe_load(text)
    return json.loads(text)


def kind_of(doc: Any) -> str:
    if not isinstance(doc, dict):
        return "unknown"
    sch = str(doc.get("schema", ""))
    for k in ("blocking", "performance_spec", "generation_spec", "continuity_ledger", "cue_sheet"):
        if sch.startswith(f"fcc.{k}@"):
            return k
    if isinstance(doc.get("shots"), list):
        return "shot_list"
    return "unknown"


def actions_from(doc: dict, kind: str) -> tuple[list[dict], list[dict], list[dict]]:
    """Return (actions, offscreen sources, sound stimuli). Action: {id, unit, t, text}."""
    acts: list[dict] = []
    offs: list[dict] = []
    stims: list[dict] = []
    if kind == "blocking":
        unit = str(doc.get("unit", "?"))
        for it in doc.get("interactions") or []:
            acts.append({"id": f"blocking:{it.get('id')}", "unit": unit, "t": it.get("t_s"),
                         "text": f"{it.get('character')} {it.get('kind')} {it.get('object') or it.get('door') or ''}".strip()})
        for ds in doc.get("door_states") or []:
            prev = None
            for k in sorted(ds.get("keys") or [], key=lambda x: x.get("t_s", 0)):
                ang = k.get("open_deg")
                if prev is not None and ang != prev:
                    acts.append({"id": f"door:{ds.get('door')}@{k.get('t_s')}", "unit": unit, "t": k.get("t_s"),
                                 "text": f"door {ds.get('door')} {prev}->{ang} deg" + (f" by {k['by']}" if k.get("by") else "")})
                prev = ang
        for tr in doc.get("tracks") or []:
            keys = sorted(tr.get("keys") or [], key=lambda x: x.get("t_s", 0))
            for a, b in zip(keys, keys[1:]):
                pa, pb = a.get("position_m"), b.get("position_m")
                if isinstance(pa, list) and isinstance(pb, list) and len(pa) == 2 and len(pb) == 2:
                    if math.dist(pa, pb) >= MOVE_M:
                        acts.append({"id": f"move:{tr.get('character')}@{a.get('t_s')}", "unit": unit,
                                     "t": a.get("t_s"), "text": f"{tr.get('character')} moves {math.dist(pa, pb):.1f} m"})
    elif kind == "performance_spec":
        for tg in doc.get("targets") or []:
            if tg.get("kind") in ("sound_source", "offscreen_person"):
                offs.append({"id": f"offscreen:{tg.get('id')}", "target": tg.get("id"), "text": tg.get("description", "")})
        for beat in doc.get("beats") or []:
            unit = (beat.get("shot_refs") or [str(doc.get("scene", "?"))])[0]
            for p in beat.get("performances") or []:
                for n, it in enumerate(p.get("interactions") or [], 1):
                    acts.append({"id": f"perf:{beat.get('id')}/{p.get('character')}/{n}", "unit": unit,
                                 "t": it.get("from_s"), "text": f"{p.get('character')} {it.get('action')} {it.get('object')}"})
                src = str((p.get("stimulus") or {}).get("source", ""))
                if src.startswith("sound:"):
                    stims.append({"cue": src[6:], "item": f"perf:{beat.get('id')}/{p.get('character')} stimulus"})
    elif kind == "generation_spec":
        unit = str(doc.get("unit", "?"))
        for b in doc.get("beats") or []:
            acts.append({"id": f"gen:{unit}/{b.get('id')}", "unit": unit, "t": b.get("t_start"),
                         "text": f"{b.get('who')}: {b.get('action')}"})
    elif kind == "continuity_ledger":
        for a in doc.get("script_actions") or []:
            acts.append({"id": f"script:{a.get('id')}", "unit": str(doc.get("scene", "?")), "t": None,
                         "text": str(a.get("text", ""))[:60]})
    elif kind == "shot_list":
        for sh in doc.get("shots") or []:
            for a in sh.get("actions") or []:
                acts.append({"id": f"shot:{sh.get('id')}/{a.get('id')}", "unit": str(sh.get("id")), "t": a.get("t_s"),
                             "text": str(a.get("text", ""))[:60]})
    return acts, offs, stims


def check(sheet: dict, sources: list[tuple[str, dict]], edl: dict | None, tol: float) -> Report:
    r = Report()
    if sheet.get("schema") != "fcc.cue_sheet@1":
        r.add("F1", "cue_sheet", f"schema={sheet.get('schema')!r}", "CS-D0 expects fcc.cue_sheet@1", "set schema")
    units = sheet.get("units") or {}
    if units.get("time") != "seconds" or units.get("time_origin") != "unit_start":
        r.add("F1", "cue_sheet.units", json.dumps(units), "CS-D0 times must be seconds from unit start",
              "declare units {time: seconds, time_origin: unit_start}")
    cues = sheet.get("cues") or []
    silent = sheet.get("silent") or []
    amb = sheet.get("ambience") or []
    ids = [c.get("id") for c in cues] + [a.get("id") for a in amb]
    for d in sorted({i for i in ids if ids.count(i) > 1}):
        r.add("F1", f"cue {d}", "duplicate id", "CS-D0 ids are unique", "renumber")
    pic = sheet.get("picture") or {}
    picks = pic.get("picks") if isinstance(pic.get("picks"), dict) else None
    if not pic.get("version") or picks is None:
        r.add("F1", "cue_sheet.picture", "no picture version or picks", "CS-D3 cues are bound to a picture version (RM-S4)",
              "record picture.version and picks per unit")
        picks = {}

    all_acts: list[dict] = []
    all_offs: list[dict] = []
    all_stims: list[dict] = []
    for name, doc in sources:
        a, o, s = actions_from(doc, kind_of(doc))
        all_acts += a
        all_offs += o
        all_stims += s

    covered: set[str] = set()
    for c in cues + silent:
        covered.update(str(x) for x in (c.get("covers") or []))
    # CS-D1 actions
    for a in all_acts:
        if a["id"] in covered:
            continue
        hit = None
        if isinstance(a["t"], (int, float)):
            for c in cues:
                if str(c.get("unit")) == a["unit"] and isinstance(c.get("at_s"), (int, float)):
                    start, end = c["at_s"] - tol, c["at_s"] + (c.get("dur_s") or 0) + tol
                    if start <= a["t"] <= end:
                        hit = c.get("id")
                        break
            if hit is None:
                for s in silent:
                    if str(s.get("unit")) == a["unit"] and abs((s.get("at_s") or 0) - a["t"]) <= tol:
                        hit = "silent"
                        break
        if hit:
            r.add("F4", a["id"], f"matched by time to {hit} ({a['text']} @ {a['t']} s)",
                  "CS-D1 make coverage explicit (CK-38.D2)", f"add {a['id']!r} to covers of {hit}")
        else:
            at = f" @ {a['t']} s" if a["t"] is not None else ""
            r.add("F1", a["id"], f"no cue or declared silence for '{a['text']}'{at} in {a['unit']}",
                  "CS-D1 every scripted action has a cue or a declared silence (CK-38.D2, RQ-16, RM-S3)",
                  "add a cue (Foley/FX) or a silent entry with its reason")
    # CS-D2 offscreen sources
    srcs = {str(c.get("source", "")) for c in cues}
    for o in all_offs:
        if o["id"] in covered or o["id"] in srcs or str(o["target"]) in srcs:
            continue
        r.add("F1", o["id"], f"off-screen source '{o['text'] or o['target']}' has no cue",
              "CS-D2 off-screen people and sources are heard or declared silent (CK-38, RQ-25)",
              f"add an OS- cue with source {o['id']!r} or a silent entry")
    # CS-D3 picture binding
    cur = (edl or {}).get("picks") if isinstance((edl or {}).get("picks"), dict) else None
    if cur is not None:
        for u, p in sorted(picks.items()):
            if u in cur and cur[u] != p:
                r.add("F1", f"picture {u}", f"sheet timed on {p}; current pick {cur[u]}",
                      "CS-D3 a picture change invalidates dependent cues (RM-S4)",
                      f"re-time every cue of {u} on {cur[u]}; set sheet status needs-recheck until done")
    for c in cues:
        u, p = str(c.get("unit")), c.get("pick")
        if p is None:
            r.add("UNKNOWN", f"cue {c.get('id')}", "no pick recorded", "CS-D3 binding unknown (RM-S4)",
                  "record the pick the cue was timed on")
        elif picks.get(u) is not None and p != picks.get(u):
            r.add("F1", f"cue {c.get('id')}", f"timed on {p}; sheet picture pick for {u} is {picks.get(u)}",
                  "CS-D3 stale cue (RM-S4)", "re-time on the current pick")
    # CS-D4 ambience
    under: dict[str, list[dict]] = {}
    for b in amb:
        for u in b.get("units") or []:
            under.setdefault(str(u), []).append(b)
    need = {str(c.get("unit")) for c in cues} | {str(u) for u in picks}
    for u in sorted(need):
        if u not in under:
            r.add("F1", f"ambience {u}", "no ambience bed under this unit",
                  "CS-D4 every unit has an ambience bed; dead silence under picture is a defect unless declared (CK-38)",
                  "add the unit to a bed's units or declare a drop-out in silent with its story reason")
    order = list(picks) if picks else []
    for a, b in zip(order, order[1:]):
        ba, bb = under.get(a, []), under.get(b, [])
        if ba and bb and not ({x.get("id") for x in ba} & {x.get("id") for x in bb}):
            same = [(x.get("space"), x.get("time")) for x in ba if (x.get("space"), x.get("time")) in
                    {(y.get("space"), y.get("time")) for y in bb}]
            if same:
                r.add("F4", f"cut {a}->{b}", f"same space/time {same[0]} under different beds",
                      "CS-D4 ambience jumps at picture cuts (CK-38.D1)", "run one continuous bed across the cut")
    # CS-D5 reasons and offscreen positions
    for s in silent:
        if str(s.get("reason", "")).strip().lower() in EMPTY_REASONS:
            r.add("F1", f"silent {s.get('unit')}@{s.get('at_s')}", f"reason={s.get('reason')!r}",
                  "CS-D5 a declared silence states why (CK-38.D2)", "name the masking cue or the decision")
    for c in cues:
        if c.get("on_screen") is False and not (c.get("perspective") or {}).get("position"):
            r.add("F4", f"cue {c.get('id')}", "off-screen cue without world position",
                  "CS-D5 pan and direction follow the source's world position (CK-37.D1, CK-16)",
                  "add perspective.position (world id)")
    # CS-D6 stimuli
    cue_ids = {c.get("id") for c in cues}
    for st in all_stims:
        if st["cue"] not in cue_ids:
            r.add("F1", st["item"], f"stimulus sound:{st['cue']} not in cue sheet",
                  "CS-D6 a reaction's sound trigger must exist (CK-26, RM-P3)", f"add cue {st['cue']} at the stimulus time")
    return r


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    opts = argv
    edl_path = tol = None
    try:
        if "--edl" in opts:
            edl_path = opts[opts.index("--edl") + 1]
            args.remove(edl_path)
        if "--tol" in opts:
            tol = opts[opts.index("--tol") + 1]
            args.remove(tol)
        tolv = float(tol) if tol is not None else 0.5
    except (IndexError, ValueError):
        print(__doc__)
        return 2
    if len(args) < 2 and "--list" not in opts or not args:
        print(__doc__)
        return 2
    try:
        sheet = load(Path(args[0]))
        sources = [(p, load(Path(p))) for p in args[1:]]
        edl = load(Path(edl_path)) if edl_path else None
    except (OSError, ValueError) as exc:
        print(f"usage error: {exc}")
        return 2
    if "--list" in opts:
        for _, doc in ([("sheet", sheet)] if kind_of(sheet) != "cue_sheet" else []) + sources:
            a, o, _ = actions_from(doc, kind_of(doc))
            for x in a:
                print(f"{x['id']}\t{x['unit']}\t{x['t']}\t{x['text']}")
            for x in o:
                print(f"{x['id']}\t-\t-\t{x['text']}")
        return 0
    if not isinstance(sheet, dict) or kind_of(sheet) != "cue_sheet":
        print("usage error: first file must be a fcc.cue_sheet@1")
        return 2
    unknown = [p for p, d in sources if kind_of(d) == "unknown"]
    r = check(sheet, [(p, d) for p, d in sources if kind_of(d) != "unknown"], edl, tolv)
    for p in unknown:
        r.add("UNKNOWN", p, "source not recognised", "CS-D0 sources: blocking, performance_spec, generation_spec, "
              "continuity_ledger, shot list", "pass a supported source")
    if "--quiet" not in opts:
        for _, line in r.lines:
            print(line)
    n = r.blocking()
    print(f"VERDICT: {'PASS' if n == 0 else 'FAIL'} ({n} blocking/unknown, {len(r.lines) - n} information)")
    print("Not proven by a pass: level, perspective and design quality; screenplay completeness beyond the given "
          "sources; that picture shows the actions at these times; offscreen life the scene needs (CK-38.J1).")
    return 0 if n == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
