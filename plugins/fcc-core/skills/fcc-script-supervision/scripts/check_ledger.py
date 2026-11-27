#!/usr/bin/env python3
"""Check a scene continuity ledger (fcc.continuity_ledger@1) for state, presence and coverage defects.

Usage:
  python3 -I check_ledger.py LEDGER.(json|yaml) [--lined] [--quiet]

Checks (finding lines in fcc-findings format; check ids cite the foundation):
  SS-D0  structure: units, frame of reference, screenplay source, known ids              (fcc-capabilities spec rule)
  SS-D1  state chain: entry_state -> shot 1 state_in; state_out(n) == state_in(n+1) for continuous shots;
         last state_out == exit_state (state teleports, prop resets, segment handoff)       (CK-22.D1, RQ-07, RM-CS6)
  SS-D2  every difference state_in -> state_out of a shot is a declared change with a cause and a required action;
         declared changes are reflected in state_out                                          (CK-22.D1, RM-CS2)
  SS-D3  presence vs visibility: seen/partial/heard_only people are present; present people inside the camera
         field are seen, partial or occluded (people vanishing from frames that show their place) (RQ-25, RM-CS1)
  SS-D4  holders and hands: holder is a present person; a person-held item names the hand; one hand holds one item
                                                                                              (CK-22.D1, RM-O1)
  SS-D5  dialogue completeness: every script line is covered; the speaker is present; the speaker is seen in at
         least one covering shot unless the line is off screen; a listener reaction is available (CK-25.D1, CK-26)
  SS-D6  eyelines: target is a world id that is present (people) or catalogued; no screen-relative targets   (CK-18.D3)
  SS-D7  screen direction: direction reversals and exit/entry mismatches across continuous shots   (CK-16.D2)
  SS-D8  time of day constant inside the scene unless a change is declared                          (CK-23.D1)
  SS-D9  recurring hero/story items carry an approved reference with a hash                          (RM-CS3)

Input: JSON, or YAML when PyYAML is installed. Read-only. Exit 0 = PASS (only F4/F5 information), 1 = findings
(F1-F3) or UNKNOWN, 2 = usage or parse error.

What a pass does NOT prove: that the ledger matches the screenplay (it is checked against itself; independent review
re-extracts from the text), that the geometry is right (blocking.validate, camera.verify), that generated frames
match the ledger (whole-frame review), or that any mismatch is visible or matters at the cut (CK-22.E1/J1).
"""

from __future__ import annotations

import importlib
import json
import re
import sys
from pathlib import Path
from typing import Any

REFERENCE_KINDS = ("prop", "wardrobe_item", "vehicle", "animal")
PERSON_FIELDS = ("present", "mark", "pose", "facing", "where", "xy_m")
ITEM_FIELDS = ("state", "holder", "hand", "location", "angle_deg")
# A declared change of the parent field also explains these dependent fields (an entrance moves the mark; a
# handoff changes hand and location; a look change carries its state).
IMPLIED = {"mark": ("present",), "pose": ("present", "mark"), "facing": ("present", "mark"), "xy_m": ("present", "mark"),
           "where": ("present",), "hand": ("holder",), "location": ("holder",), "look_state": ("look",),
           "angle_deg": ("state",)}
SCREEN_WORDS = re.compile(r"\b(left|right|frame|screen|camera|viewer|audience|off-?screen|foreground|background|"
                          r"centre|center|corner|up|down)\b", re.I)


class Report:
    def __init__(self) -> None:
        self.lines: list[tuple[str, str]] = []

    def add(self, cls: str, item: str, evidence: str, rule: str, origin: str = "", fix: str = "") -> None:
        s = f"{cls} | {item} | {evidence} | {rule}"
        if origin:
            s += f" | origin={origin}"
        if fix:
            s += f" | fix={fix}"
        self.lines.append((cls, s))

    def blocking(self) -> int:
        return sum(1 for c, _ in self.lines if c in ("F1", "F2", "F3"))

    def unknown(self) -> int:
        return sum(1 for c, _ in self.lines if c == "UNKNOWN")


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")
        except ImportError:
            raise SystemExit("YAML input needs PyYAML; convert the ledger to JSON or install pyyaml")
        return yaml.safe_load(text)
    return json.loads(text)


def _by_id(rows: list[dict[str, Any]] | None, key: str = "id") -> dict[str, dict[str, Any]]:
    return {str(r.get(key)): r for r in rows or [] if isinstance(r, dict) and r.get(key) is not None}


def flatten(state: dict[str, Any] | None) -> dict[tuple[str, str], Any]:
    """(entity, field) -> value for every recorded field of a state."""
    out: dict[tuple[str, str], Any] = {}
    if not isinstance(state, dict):
        return out
    for p in state.get("people") or []:
        for f in PERSON_FIELDS:
            if f in p:
                out[(str(p["id"]), f)] = p[f]
    for it in state.get("items") or []:
        for f in ITEM_FIELDS:
            if f in it:
                out[(str(it["id"]), f)] = it[f]
    for lk in state.get("looks") or []:
        out[(str(lk["who"]), "look")] = lk.get("look")
        if "state" in lk:
            out[(str(lk["who"]), "look_state")] = lk.get("state")
    if "time_of_day" in state:
        out[("scene", "time_of_day")] = state.get("time_of_day")
    return out


def diff(a: dict[tuple[str, str], Any], b: dict[tuple[str, str], Any]) -> list[tuple[str, str, Any, Any]]:
    keys = sorted(set(a) | set(b))
    return [(k[0], k[1], a.get(k), b.get(k)) for k in keys if a.get(k) != b.get(k)]


def present_people(state: dict[str, Any] | None) -> set[str]:
    return {str(p["id"]) for p in (state or {}).get("people") or [] if p.get("present")}


def check(led: dict[str, Any]) -> tuple[Report, dict[str, Any]]:
    r = Report()
    scene = str(led.get("scene", "?"))
    shots = led.get("shots") or []
    chars = set(_by_id(led.get("characters")))
    items = _by_id(led.get("items"))
    lines = _by_id(led.get("script_lines"))
    actions = set(_by_id(led.get("script_actions")))
    decisions = {str(d.get("id")) for d in led.get("departures") or []} | {
        str(d.get("decision")) for d in led.get("departures") or []}

    # SS-D0 structure
    units = led.get("units") or {}
    if units.get("length") != "metres" or units.get("angle") != "degrees" or units.get("time") != "seconds":
        r.add("F1", f"{scene} units", f"units={units!r}", "SS-D0 units must be metres/degrees/seconds (fcc-capabilities)",
              "technical-execution", "state units explicitly")
    if not str(led.get("frame_of_reference", "")).strip():
        r.add("F1", f"{scene} frame_of_reference", "missing", "SS-D0 unstated axis convention (fcc-capabilities, RM-PR2)",
              "continuity", "state axes, handedness and origin of the set plan")
    srcs = led.get("sources") or []
    if not any(s.get("role") == "screenplay" and s.get("sha256") for s in srcs):
        r.add("F4", f"{scene} sources", "no screenplay source with sha256", "SS-D0 ledger is derived from the locked "
              "screenplay (CK-22.D1, RQ-07)", "continuity", "cite the screenplay version and hash")

    def known_entity(eid: str) -> bool:
        return eid in chars or eid in items or eid == "scene"

    def check_state_ids(state: dict[str, Any] | None, where: str) -> None:
        for p in (state or {}).get("people") or []:
            if str(p.get("id")) not in chars:
                r.add("F1", f"{where} {p.get('id')}", "person not in characters", "SS-D0 unknown id", "continuity",
                      "add the character or fix the id")
        for it in (state or {}).get("items") or []:
            if str(it.get("id")) not in items:
                r.add("F1", f"{where} {it.get('id')}", "item not in catalogue", "SS-D0 unknown id", "continuity",
                      "catalogue the item (kind, salience, reference)")
        # SS-D4 holders and hands
        pres = present_people(state)
        hands: dict[tuple[str, str], str] = {}
        for it in (state or {}).get("items") or []:
            iid, holder, hand = str(it.get("id")), it.get("holder"), it.get("hand")
            if holder is not None:
                holder = str(holder)
                if holder not in chars:
                    r.add("F1", f"{where} {iid}.holder", f"holder={holder}", "SS-D4 holder is not a character",
                          "continuity", "fix the holder id")
                elif holder not in pres:
                    r.add("F1", f"{where} {iid}.holder", f"held by {holder}, who is not present",
                          "SS-D4 holder must be present (CK-22.D1)", "continuity", "fix presence or the holder")
                if hand not in ("left", "right", "both"):
                    r.add("F1", f"{where} {iid}.hand", f"held by {holder}, hand={hand!r}",
                          "SS-D4 a held item names the hand (CK-22.D1, RM-O1)", "continuity", "record left/right/both")
                else:
                    for h in (["left", "right"] if hand == "both" else [hand]):
                        other = hands.get((holder, h))
                        if other:
                            r.add("F1", f"{where} {holder}.{h} hand", f"holds {other} and {iid}",
                                  "SS-D4 one hand holds one item", "continuity", "move one item to the other hand or a surface")
                        hands[(holder, h)] = iid
            elif it.get("location") in (None, "") and items.get(iid, {}).get("kind") == "prop":
                r.add("UNKNOWN", f"{where} {iid}", "neither holder nor location", "SS-D4 where is the prop? (CK-22.D1)",
                      "continuity", "record the surface or holder")
        for lk in (state or {}).get("looks") or []:
            if str(lk.get("who")) not in chars:
                r.add("F1", f"{where} look {lk.get('who')}", "look for unknown person", "SS-D0 unknown id", "continuity")

    check_state_ids(led.get("entry_state"), f"{scene} entry_state")
    check_state_ids(led.get("exit_state"), f"{scene} exit_state")

    tod = led.get("time_of_day")
    prev_out = flatten(led.get("entry_state"))
    prev_label = "entry_state"
    movement_prev: dict[str, dict[str, Any]] = {}
    coverage: dict[str, list[tuple[str, bool]]] = {lid: [] for lid in lines}
    reaction: dict[str, bool] = {lid: False for lid in lines}
    occurrences: dict[str, int] = {}

    for i, sh in enumerate(shots):
        sid = f"{scene}/{sh.get('shot', i + 1)}"
        sin, sout = sh.get("state_in") or {}, sh.get("state_out") or {}
        check_state_ids(sin, f"{sid} state_in")
        check_state_ids(sout, f"{sid} state_out")
        fin, fout = flatten(sin), flatten(sout)
        for eid in {e for (e, _f) in set(fin) | set(fout)}:
            if eid in items:
                occurrences[eid] = occurrences.get(eid, 0) + 1

        # SS-D1 chain
        continuous = sh.get("continuous_with_previous", True)
        if continuous or not sh.get("ellipsis"):
            for eid, f, a, b in diff(prev_out, fin):
                r.add("F1", f"{sid} {eid}.{f}", f"{prev_label} out={a!r} -> state_in={b!r}",
                      "SS-D1 state teleport across the cut (CK-22.D1)", "continuity",
                      "carry the previous state_out, or script the change inside a shot, or declare an ellipsis")
            if not continuous and not sh.get("ellipsis"):
                r.add("F4", f"{sid} continuous_with_previous", "false without an ellipsis reason",
                      "SS-D1 a discontinuity must say why (CK-20)", "continuity", "state the ellipsis")

        # SS-D2 within-shot changes
        declared = {(str(c.get("entity")), str(c.get("field"))): c for c in sh.get("changes") or []}
        actual = diff(fin, fout)
        for eid, f, a, b in actual:
            c = declared.get((eid, f))
            for parent in IMPLIED.get(f, ()):
                c = c or declared.get((eid, parent))
            if c is None:
                r.add("F1", f"{sid} {eid}.{f}", f"state_in={a!r} -> state_out={b!r} with no declared change",
                      "SS-D2 unexplained state change (CK-22.D1)", "continuity",
                      "declare the change with its script cause and required action, or correct state_out")
                continue
            cause = str(c.get("cause", ""))
            if cause not in actions and cause not in lines and cause not in decisions:
                r.add("F1", f"{sid} {eid}.{f}", f"cause={cause!r} is not a script action, line or decision id",
                      "SS-D2 changes happen only by scripted action or approved decision (RQ-07)", "continuity",
                      "cite the action/line id; if the script has no such action, raise a question")
            if not str(c.get("required_action", "")).strip():
                r.add("F4", f"{sid} {eid}.{f}", "change without required_action", "SS-D2 say what must happen on screen",
                      "continuity", "name the staging/prop/spec action")
        changed = {(e, f) for e, f, _, _ in actual}
        for (eid, f), c in declared.items():
            if not known_entity(eid):
                r.add("F1", f"{sid} change {eid}", "unknown entity", "SS-D0 unknown id", "continuity")
            elif (eid, f) not in changed and not any((eid, g) in changed for g, ps in IMPLIED.items() if f in ps):
                r.add("F1", f"{sid} {eid}.{f}", f"declared change to {c.get('to')!r} not reflected in state_out",
                      "SS-D2 declared change missing from state_out (CK-22.D1)", "continuity", "update state_out")

        # SS-D8 time of day
        for st, lab in ((sin, "state_in"), (sout, "state_out")):
            if tod and st.get("time_of_day") not in (None, tod) and ("scene", "time_of_day") not in declared:
                r.add("F1", f"{sid} {lab}.time_of_day", f"{st.get('time_of_day')!r} vs scene {tod!r}",
                      "SS-D8 time of day changes inside a continuous scene (CK-23.D1)", "continuity",
                      "keep the scene time or script the change")

        # SS-D3 presence vs visibility
        vis = sh.get("visibility") or {}
        pres = present_people(sin) | present_people(sout)
        seen = set(map(str, vis.get("seen") or [])) | set(map(str, vis.get("partial") or []))
        for who in sorted(seen):
            if who not in pres:
                r.add("F1", f"{sid} {who}", "in frame but not present in state_in/state_out",
                      "SS-D3 visibility must be a subset of presence (RQ-25)", "continuity",
                      "fix presence or remove the person from the frame requirement")
        for who in sorted(set(map(str, vis.get("heard_only") or []))):
            if who not in pres:
                r.add("F1", f"{sid} {who}", "heard but not present", "SS-D3 off-screen voices are present people (RQ-25)",
                      "continuity", "mark as present off screen (where=...) or as a V.O. line")
        if "in_camera_field" in vis:
            occluded = {str(o.get("who")) for o in vis.get("occluded") or []}
            for who in sorted(set(map(str, vis.get("in_camera_field") or []))):
                if who in pres and who not in seen and who not in occluded:
                    r.add("F1", f"{sid} {who}", "present and inside the camera field, but not seen, partial or occluded",
                          "SS-D3 person vanishes from a frame that shows their place (RM-CS1)", "continuity",
                          "add to seen, name the occluder, or change camera/blocking")
        elif pres:
            r.add("UNKNOWN", f"{sid} visibility.in_camera_field", "not measured",
                  "SS-D3 vanishing-person check needs camera.verify output", "continuity", "run camera.verify and record it")

        # SS-D6 eyelines
        for e in sh.get("eyelines") or []:
            who, tgt = str(e.get("who")), str(e.get("target", ""))
            if who not in pres:
                r.add("F1", f"{sid} eyeline {who}", "looker not present", "SS-D6 (CK-18.D3)", "continuity")
            if tgt == "lens":
                if not e.get("departure"):
                    r.add("F1", f"{sid} eyeline {who}", "target 'lens' without a declared departure",
                          "SS-D6 direct address must be declared (CK-18)", "performance", "name the world target")
            elif SCREEN_WORDS.search(tgt) and tgt not in chars and tgt not in items:
                r.add("F1", f"{sid} eyeline {who}", f"target {tgt!r} is screen-relative",
                      "SS-D6 eyelines name a world target (CK-18.D3, RM-E3)", "performance",
                      "name the person, item or opening looked at")
            elif tgt in chars and tgt not in pres:
                r.add("F1", f"{sid} eyeline {who}->{tgt}", "target person not present",
                      "SS-D6 eyeline to an absent person (CK-18.D3)", "continuity", "fix the target or presence")
            elif tgt not in chars and tgt not in items:
                r.add("F4", f"{sid} eyeline {who}->{tgt}", "target not in characters or item catalogue",
                      "SS-D6 catalogue openings and places you look at (CK-18.D3)", "continuity", "add it to items")

        # SS-D7 screen direction
        cur_moves = {str(m.get("who")): m for m in sh.get("movement") or []}
        if continuous:
            for who, m in cur_moves.items():
                pm = movement_prev.get(who)
                if not pm or m.get("departure"):
                    continue
                d0, d1 = pm.get("direction"), m.get("direction")
                if {d0, d1} == {"L>R", "R>L"}:
                    r.add("F4", f"{sid} {who} direction", f"{d0} in previous shot, {d1} here, no neutral or turn between",
                          "SS-D7 screen direction reverses across a continuous cut (CK-16.D2, RM-E2)", "camera-placement",
                          "keep the camera side, insert a neutral/turn shot, or declare the reversal")
                ex, en = pm.get("exit"), m.get("entry")
                if ex in ("L", "R") and en in ("L", "R") and ex == en:
                    r.add("F4", f"{sid} {who} entry", f"exits {ex} in previous shot, enters {en} here",
                          "SS-D7 exit/entry sides should be opposite (CK-16.D1, RM-E6)", "camera-placement",
                          "enter from the opposite side or declare it")
        # neutral, turning or static moves reset direction for the next cut (CK-16 exceptions)
        movement_prev = {w: m for w, m in cur_moves.items()
                         if m.get("direction") not in ("toward", "away", "turn", "static")}

        # SS-D5 coverage
        for lid in (sh.get("covers") or {}).get("lines") or []:
            lid = str(lid)
            if lid not in lines:
                r.add("F1", f"{sid} covers {lid}", "line id not in script_lines", "SS-D5 (CK-25.D1)", "continuity")
                continue
            spk = str(lines[lid].get("speaker"))
            if spk not in pres:
                r.add("F1", f"{sid} {lid}", f"speaker {spk} not present", "SS-D5 speaker must be present (RQ-25)",
                      "continuity", "fix presence or the line attribution")
            coverage[lid].append((sid, spk in seen))
            if any(w in seen for w in pres if w != spk):
                reaction[lid] = True
        for aid in (sh.get("covers") or {}).get("actions") or []:
            if str(aid) not in actions:
                r.add("F1", f"{sid} covers {aid}", "action id not in script_actions", "SS-D5 (CK-25.D1)", "continuity")

        prev_out, prev_label = fout, f"{sh.get('shot', i + 1)}"

    # SS-D1 exit handoff
    if shots:
        for eid, f, a, b in diff(prev_out, flatten(led.get("exit_state"))):
            r.add("F1", f"{scene} exit_state {eid}.{f}", f"last state_out={a!r} vs exit_state={b!r}",
                  "SS-D1 scene exit state must equal the last shot's out state (RM-CS6)", "continuity",
                  "derive exit_state from the last shot")

    for lid, cov in coverage.items():
        line = lines[lid]
        if not cov:
            r.add("F1", f"{scene} {lid}", f"line {line.get('text', '')!r} ({line.get('speaker')}) not covered by any shot",
                  "SS-D5 dialogue completeness (CK-25.D1)", "editing", "add or extend a set-up that covers the line")
            continue
        if not line.get("off_screen") and not any(on for _, on in cov):
            r.add("F4", f"{scene} {lid}", f"speaker {line.get('speaker')} off screen in every covering shot "
                  f"({', '.join(s for s, _ in cov)})", "SS-D5 no on-screen option for the line (CK-25.D1)",
                  "editing", "cover the speaker or confirm the off-screen choice with directing")
        if not reaction[lid]:
            r.add("F4", f"{scene} {lid}", "no covering shot shows a listener", "SS-D5 no reaction available (CK-26)",
                  "editing", "plan a reaction or confirm none is needed")

    # SS-D9 references for recurring hero/story items
    for iid, n in sorted(occurrences.items()):
        it = items[iid]
        if (n >= 2 and it.get("kind") in REFERENCE_KINDS and it.get("salience") in ("hero", "story")
                and not (it.get("reference") or {}).get("sha256")):
            r.add("F4", f"{scene} {iid}", f"{it.get('salience')} {it.get('kind')} in {n} shots without an approved reference",
                  "SS-D9 recurring props need one approved reference (RM-CS3)", "reference-preparation",
                  "ask fcc-consistency-references for a locked reference with scale")

    lined = {"shots": [str(s.get("shot", i + 1)) for i, s in enumerate(shots)], "coverage": coverage, "lines": lines}
    return r, lined


def print_lined(scene: str, lined: dict[str, Any]) -> None:
    shots = lined["shots"]
    print(f"LINED {scene}: | = speaker on screen (straight line), ~ = covered, speaker off screen (squiggle), . = not covered")
    print("line".ljust(10) + " ".join(s.rjust(6) for s in shots))
    for lid, cov in lined["coverage"].items():
        cells = {sid.split("/")[-1]: on for sid, on in cov}
        row = [("|" if cells[s] else "~") if s in cells else "." for s in shots]
        print(lid.ljust(10) + " ".join(c.rjust(6) for c in row))


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__)
        return 2
    try:
        led = load(Path(args[0]))
    except (OSError, ValueError) as e:
        print(f"cannot read ledger: {e}")
        return 2
    if not isinstance(led, dict) or led.get("schema") != "fcc.continuity_ledger@1":
        print("not a fcc.continuity_ledger@1 document")
        return 2
    rep, lined = check(led)
    if "--lined" in argv:
        print_lined(str(led.get("scene")), lined)
    if "--quiet" not in argv:
        for _, s in rep.lines:
            print(s)
    verdict = "FAIL" if rep.blocking() else ("UNKNOWN" if rep.unknown() else "PASS")
    print(f"VERDICT: {verdict} ({rep.blocking()} blocking, {rep.unknown()} unknown, "
          f"{len(rep.lines) - rep.blocking() - rep.unknown()} information)")
    print("A PASS does not prove: ledger fidelity to the screenplay (re-extract independently), geometric feasibility, "
          "that generated frames match the ledger, or that a mismatch matters at the cut.")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
