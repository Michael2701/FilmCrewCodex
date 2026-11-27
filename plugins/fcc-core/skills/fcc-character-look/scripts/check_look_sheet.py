#!/usr/bin/env python3
"""Continuity checks for a look_sheet (fcc-character-look).

Usage: python3 check_look_sheet.py <look_sheet.json|yaml>
Exit 0 = no blocking findings, 1 = blocking findings (F1/F2), 2 = usage/parse error.
Read-only. Stdlib only; YAML input needs PyYAML if installed, otherwise pass JSON.

Checks (ids LS-NN; foundation ids in brackets):
  LS-01 scene coverage: every required scene has exactly one look; looks ordered by story day; ids unique  [CK-22.D1]
  LS-02 injury progression: stages never regress, never vanish before healed, each has a cause            [CK-22.D1]
  LS-03 item-state continuity: in continuous looks a changed or removed item needs an event or a reset;
        permanent damage (torn, burnt, bloodied, stained) persists into later looks unless reset/repaired;
        a look's start state must equal the end state of the look it continues                           [CK-22.D1]
  LS-04 references: each look has a whole-person reference; reviewed/approved looks use approved refs;
        each damaged or wet state has a reference showing it                                     [P1:15 RQ-27]
  LS-05 identity invariants present in every look or a departure with a decision id                   [F2, canon]
  LS-06 item inventory: looks use only inventory items; inventory ids unique
  LS-07 approval integrity: approved needs an owner record                                        [P1:15 RQ-21]
  LS-08 period: items with period_check uncertain need an expert answer                               [CK-40.J1]

What a pass does NOT prove: that the looks are right for the character, period or culture (judgement, human expert),
that the story-day chronology is right (fcc-script-supervision owns it), or that generated frames show these looks
(whole-person review, CK-22.M1). Conditions such as wet or dirty are not tracked between looks, only items and injuries.
"""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

STAGES = ["fresh", "swollen", "bruised", "yellowing", "healing", "healed", "scar"]
PERMANENT = {"torn", "burnt", "bloodied", "stained"}
SHOWN = PERMANENT | {"wet", "damp", "dirty"}


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    if path.suffix in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")
        except ImportError:
            raise SystemExit("ERROR: YAML input needs PyYAML; convert the sheet to JSON or install pyyaml") from None
        return yaml.safe_load(text)
    return json.loads(text)


def end_states(look: dict) -> dict[str, str]:
    st = {c["item"]: c["state"] for c in look.get("costume") or []}
    for ev in look.get("events") or []:
        if ev.get("item") and ev.get("new_state"):
            st[ev["item"]] = ev["new_state"]
    return st


def check(sheet: dict) -> list[tuple[str, str, str, str, str]]:
    f: list[tuple[str, str, str, str, str]] = []
    add = lambda c, item, ev, rule, fix: f.append((c, item, ev, rule, fix))  # noqa: E731
    looks = sheet.get("looks") or []
    by_id = {}
    for lk in looks:
        if lk.get("look_id") in by_id:
            add("F1", f"look {lk.get('look_id')}", "duplicate look_id", "LS-01 ids unique", "rename one look")
        by_id[lk.get("look_id")] = lk

    # LS-01 coverage and order
    seen: dict[str, str] = {}
    for lk in looks:
        for sc in lk.get("scenes") or []:
            if sc in seen:
                add("F1", f"scene {sc}", f"in {seen[sc]} and {lk['look_id']}", "LS-01 one look per scene",
                    "split the scene at the change event or assign it once")
            seen[sc] = lk["look_id"]
    for sc in sheet.get("scenes_required") or []:
        if sc not in seen:
            add("F1", f"scene {sc}", "no look covers it", "LS-01 scene coverage", "add or extend a look")
    days = [lk.get("story_day", 0) for lk in looks]
    if days != sorted(days):
        add("F4", "looks", f"story days out of order {days}", "LS-01 order by story day",
            "sort looks chronologically (flashbacks: declare with resets)")

    # LS-06 inventory
    inv = {}
    for it in sheet.get("items") or []:
        if it.get("id") in inv:
            add("F1", f"item {it.get('id')}", "duplicate inventory id", "LS-06", "one id per physical item")
        inv[it.get("id")] = it
    for lk in looks:
        for c in lk.get("costume") or []:
            if c["item"] not in inv:
                add("F1", f"{lk['look_id']}/{c['item']}", "not in inventory", "LS-06 items drift without an id",
                    "add the item to the inventory or fix the id")
        for ev in lk.get("events") or []:
            if ev.get("item") and ev["item"] not in inv:
                add("F1", f"{lk['look_id']}/{ev['item']}", "event item not in inventory", "LS-06", "fix the id")

    order = sorted(looks, key=lambda x: x.get("story_day", 0))
    # LS-02 injuries
    last: dict[str, tuple[int, str, str]] = {}
    for lk in order:
        resets = {r.get("target") for r in lk.get("resets") or []}
        present = set()
        for inj in lk.get("injuries") or []:
            iid, stage = inj.get("id"), inj.get("stage")
            present.add(iid)
            if not (inj.get("cause") or "").strip():
                add("F1", f"{lk['look_id']}/{iid}", "injury without cause", "LS-02 every injury has a cause scene",
                    "name the scripted cause")
            if stage not in STAGES:
                continue
            if iid in last and STAGES.index(stage) < last[iid][0] and iid not in resets:
                add("F1", f"{lk['look_id']}/{iid}", f"stage {stage} after {last[iid][1]} in {last[iid][2]}",
                    "LS-02 injuries do not regress (CK-22.D1)", "correct the stage or declare a reset (e.g. flashback)")
            last[iid] = (STAGES.index(stage), stage, lk["look_id"])
        for iid, (idx, stage, where) in list(last.items()):
            if iid not in present and idx < STAGES.index("healed") and iid not in resets:
                add("F1", f"{lk['look_id']}/{iid}", f"injury at stage {stage} in {where} missing here",
                    "LS-02 injuries persist until healed", "carry the injury forward or declare a reset")
                del last[iid]

    # LS-03 item continuity
    damaged: dict[str, tuple[str, str]] = {}
    prev_end: dict[str, dict[str, str]] = {}
    for lk in order:
        lid = lk["look_id"]
        resets = {r.get("target") for r in lk.get("resets") or []}
        start = {c["item"]: c["state"] for c in lk.get("costume") or []}
        src = lk.get("continuity_from")
        if src:
            if src not in by_id:
                add("F1", lid, f"continuity_from {src} unknown", "LS-03", "fix the look id")
            else:
                pend = end_states(by_id[src])
                for item, st in pend.items():
                    if st == "removed" or item in resets:
                        continue
                    if item not in start:
                        add("F1", f"{lid}/{item}", f"worn at end of {src} ({st}), absent here",
                            "LS-03 continuous time keeps the look", "add the item, an event in the source look, or a reset")
                    elif start[item] != st:
                        add("F1", f"{lid}/{item}", f"end of {src}: {st}; start here: {start[item]}",
                            "LS-03 start state = previous end state (CK-22.D1)", "fix the state or declare a reset")
        for item, st in start.items():
            if item in damaged and st not in PERMANENT | {"repaired", "removed"} and item not in resets:
                add("F1", f"{lid}/{item}", f"{damaged[item][0]} in {damaged[item][1]}, {st} here",
                    "LS-03 permanent damage persists", "keep the damage, or declare repair/replacement as a reset")
        for item, st in end_states(lk).items():
            if st in PERMANENT:
                damaged[item] = (st, lid)
            elif st == "repaired" or item in resets:
                damaged.pop(item, None)
        prev_end[lid] = end_states(lk)

    # LS-04 references, LS-05 invariants, LS-07 approval
    invs = [i.get("id") for i in sheet.get("identity_invariants") or []]
    for lk in looks:
        lid = lk["look_id"]
        status = (lk.get("approval") or {}).get("status", "draft")
        refs = lk.get("references") or []
        if not any(r.get("role") == "whole-person" for r in refs):
            add("F1" if status != "draft" else "F4", lid, "no whole-person reference",
                "LS-04 identity covers the whole person (RQ-27)", "brief consistency-references for a whole-person ref")
        if status in ("reviewed", "approved"):
            for r in refs:
                if not r.get("approved"):
                    add("F1", f"{lid}/{r.get('id')}", f"unapproved reference in a {status} look",
                        "LS-04 only approved references feed generation", "approve or remove the reference")
        states_needed = {st for st in end_states(lk).values() if st in SHOWN}
        states_needed |= {st for st in (c["state"] for c in lk.get("costume") or []) if st in SHOWN}
        states_needed |= {c.get("kind") for c in lk.get("conditions") or [] if c.get("kind") in SHOWN}
        ref_states = " ".join((r.get("state") or "") for r in refs)
        for st in sorted(states_needed):
            if st not in ref_states:
                add("F4", lid, f"state '{st}' has no reference", "LS-04 state variants need their own reference",
                    "add a reference showing the state")
        deps = {d.get("invariant") for d in lk.get("departures") or [] if d.get("decision_ref")}
        for inv_id in invs:
            if inv_id not in (lk.get("invariants_present") or []) and inv_id not in deps:
                add("F2", f"{lid}/{inv_id}", "identity invariant missing, no departure decision",
                    "LS-05 identity canon (fcc-casting-identity)", "restore it, or escalate: a departure is reserved")
        if status == "approved" and not (lk.get("approval") or {}).get("record"):
            add("F1", lid, "approved without record", "LS-07 approval needs an owner record (RQ-21)",
                "cite the signed approval or revert to reviewed")

    # LS-08 period
    for it in sheet.get("items") or []:
        if it.get("period_check") == "uncertain":
            add("F4", f"item {it.get('id')}", "period_check uncertain", "LS-08 CK-40.J1 human expert",
                "route the question via fcc-review")
    return f


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    if len(argv) != 1:
        print("usage: check_look_sheet.py <look_sheet.json|yaml>   (--help for checks)")
        return 2
    path = Path(argv[0])
    try:
        sheet = load(path)
    except (OSError, ValueError) as e:
        print(f"ERROR: cannot read {path}: {e}")
        return 2
    if not isinstance(sheet, dict) or sheet.get("schema") != "fcc.look_sheet@1":
        print("ERROR: not an fcc.look_sheet@1 document")
        return 2
    try:
        findings = check(sheet)
    except (KeyError, TypeError) as e:
        print(f"ERROR: malformed look_sheet ({e}); run fcc validate look_sheet first")
        return 2
    cid = sheet.get("character_id", "?")
    for c, item, ev, rule, fix in findings:
        print(f"{c} | {cid}/{item} | {ev} | {rule} | fix={fix}")
    blocking = [x for x in findings if x[0] in ("F1", "F2", "F3")]
    print(f"check_look_sheet: {len(blocking)} blocking, {len(findings) - len(blocking)} advisory -> "
          f"{'FAIL' if blocking else 'PASS'}")
    print("A pass does not prove the looks are right or that frames show them (see --help).")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
