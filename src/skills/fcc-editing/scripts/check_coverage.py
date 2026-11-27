#!/usr/bin/env python3
"""Check a scene coverage plan (fcc.coverage_plan@1) for cuttability defects before generation (fcc-editing).

Usage:
  python3 -I check_coverage.py PLAN.(json|yaml) [--min-handle S] [--reaction-space S] [--json] [--quiet]

Checks (finding lines in fcc-findings format; check ids cite the foundation):
  CV-D0  structure: unique beat/set-up/line ids; references resolve (covers_lines, reacts_to, alternate, cuts)
  CV-D1  every line is covered by at least one usable set-up (status not infeasible/rejected/dropped);
         an on-screen line has at least one covering set-up on its speaker or a master/two-shot     (CK-25.D1)
  CV-D2  every line marked reaction_needed has a usable set-up whose reacts_to names it            (CK-25.D1, CK-26)
  CV-D3  handles: every usable set-up has handles_s >= min_handle_s at head and tail; source_length_s, when
         given, is >= planned_duration_s + 2 x handles_s                                     (CK-25.D2, RM-ED4)
  CV-D4  durations: planned_duration_s >= sum of covered line durations + reaction space when a covered line
         needs a reaction (a reaction set-up always needs the reaction space); estimated durations are flagged
         for re-derivation from recorded takes                                               (CK-25.D2, RQ-10, RM-D2)
  CV-D5  alternates: set-ups in a risk class listed in defaults.alternates_required_for name a usable alternate
         that covers the same lines                                                          (RQ-11, RM-E4, RM-ED3)
  CV-D6  cut motivation: each beat with more than one usable set-up records its intended cuts; an action cut
         carries overlap_s >= min_overlap_s                                                  (CK-21.D1, CK-01)
  CV-D7  the scene has at least one usable insert or cutaway (patch and emphasis material), unless the coverage
         family is a long take                                                               (CK-25.D1, CK-27)

Declared departures (declared_departures[{check, beats?, decision}]) turn the named check's findings in those beats
into information lines (INFO), never defects (fcc-authority R-A3).

Input: JSON, or YAML when PyYAML is installed. Read-only. Exit 0 = PASS (only F4/INFO lines), 1 = findings
(F1) or UNKNOWN, 2 = usage or parse error.

What a pass does NOT prove: that the plan matches the screenplay (independent review re-extracts the lines from the
text); that the set-ups are geometrically feasible or frame what they claim (camera.verify, blocking.validate); that
eyelines, screen direction or the axis hold across the cuts (continuity.check_cuts, fcc-script-supervision); that the
durations are right (only that they are consistent with the recorded or estimated line lengths); that the generated
material will deliver the planned timing (the edit measures onsets); or that the scene cuts well — CK-25.E1, CK-26.E1
and CK-29.E1 are judged on the animatic and the cut, not here.
"""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path
from typing import Any

UNUSABLE = {"infeasible", "rejected", "dropped"}
EPS = 1e-6
NOT_PROVEN = [
    "the plan matches the screenplay (re-extract lines from the text)",
    "set-ups are feasible and frame what they claim (camera.verify, blocking.validate)",
    "eyelines, screen direction and axis across cuts (continuity.check_cuts)",
    "generated timing matches the plan (measure onsets in the edit)",
    "the scene cuts well (CK-25.E1, CK-26.E1, CK-29.E1 need the animatic and the cut)",
]


class Report:
    def __init__(self, scene: str, departures: list[dict]) -> None:
        self.scene = scene
        self.departures = departures
        self.items: list[dict] = []

    def _departed(self, check: str, beat: str | None) -> str | None:
        for d in self.departures:
            if d.get("check") == check and (not d.get("beats") or (beat is not None and beat in d["beats"])):
                return str(d.get("decision", "declared departure"))
        return None

    def add(self, cls: str, beat: str | None, item: str, evidence: str, check: str, rule: str,
            origin: str = "editing", fix: str = "") -> None:
        dec = self._departed(check, beat) if cls in ("F1", "F4") else None
        if dec:
            cls, evidence = "INFO", f"{evidence} (declared departure {dec})"
        where = f"{self.scene}/{beat} {item}" if beat else f"{self.scene} {item}"
        line = f"{cls} | {where} | {evidence} | {check} ({rule})"
        if cls in ("F1", "UNKNOWN") and origin:
            line += f" | origin={origin}"
        if fix:
            line += f" | fix={fix}"
        self.items.append({"class": cls, "check": check, "beat": beat, "item": item, "line": line})

    def blocking(self) -> bool:
        return any(i["class"] in ("F1", "F2", "F3", "UNKNOWN") for i in self.items)


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")
        except ImportError as e:
            raise ValueError("YAML input needs PyYAML; convert the plan to JSON or install pyyaml") from e
        return yaml.safe_load(text)
    return json.loads(text)


def _num(v: Any) -> float | None:
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return None
    return float(v)


def usable(s: dict) -> bool:
    return s.get("status") not in UNUSABLE


def reaction_lines(beat: dict) -> set[str]:
    rn = beat.get("reaction_needed")
    if rn is True:
        return {ln.get("id") for ln in beat.get("lines", [])}
    if isinstance(rn, list):
        return {str(x) for x in rn}
    return set()


def check(plan: dict, min_handle: float | None = None, reaction_space: float | None = None) -> Report:
    scene = str(plan.get("scene", "?"))
    rep = Report(scene, plan.get("declared_departures") or [])
    defaults = plan.get("defaults") or {}
    mh = min_handle if min_handle is not None else _num(defaults.get("min_handle_s"))
    rs_default = reaction_space if reaction_space is not None else _num(defaults.get("reaction_space_s"))
    min_overlap = _num(defaults.get("min_overlap_s"))
    alt_classes = set(defaults.get("alternates_required_for") or [])
    if mh is None:
        rep.add("UNKNOWN", None, "defaults.min_handle_s", "no minimum handle declared", "CV-D3", "CK-25.D2",
                fix="set defaults.min_handle_s from the project's edit/generation binding")
    if rs_default is None:
        rep.add("UNKNOWN", None, "defaults.reaction_space_s", "no reaction space declared", "CV-D4", "CK-25.D2",
                fix="set defaults.reaction_space_s (scene value; beats may override)")
    beats = plan.get("beats")
    if not isinstance(beats, list) or not beats:
        rep.add("F1", None, "beats", "plan has no beats", "CV-D0", "fcc-capabilities spec rule",
                fix="derive beats from the scene package")
        return rep

    # CV-D0: ids and references (set-up ids are scene-wide so alternates may cross beats)
    seen_beats: set[str] = set()
    all_lines: dict[str, dict] = {}
    all_setups: dict[str, tuple[str, dict]] = {}
    for b in beats:
        bid = str(b.get("id"))
        if bid in seen_beats:
            rep.add("F1", bid, "id", f"duplicate beat id {bid}", "CV-D0", "unique ids")
        seen_beats.add(bid)
        for ln in b.get("lines") or []:
            lid = str(ln.get("id"))
            if lid in all_lines:
                rep.add("F1", bid, lid, f"duplicate line id {lid}", "CV-D0", "unique ids")
            all_lines[lid] = {**ln, "_beat": bid}
        for s in b.get("setups") or []:
            sid = str(s.get("id"))
            if sid in all_setups:
                rep.add("F1", bid, sid, f"duplicate set-up id {sid}", "CV-D0", "unique ids")
            all_setups[sid] = (bid, s)
    all_actions = {str(a) for _, s in all_setups.values() for a in s.get("covers_actions") or []}
    for sid, (bid, s) in all_setups.items():
        for lid in s.get("covers_lines") or []:
            if lid not in all_lines:
                rep.add("F1", bid, sid, f"covers_lines names unknown line {lid}", "CV-D0", "references resolve")
        for lid in s.get("reacts_to") or []:
            if lid not in all_lines and lid not in all_actions:
                rep.add("F1", bid, sid, f"reacts_to names unknown line or action {lid}", "CV-D0",
                        "references resolve")
        alt = s.get("alternate")
        if alt and alt not in all_setups:
            rep.add("F1", bid, sid, f"alternate {alt} is not a set-up of this plan", "CV-D0", "references resolve",
                    fix=f"add set-up {alt} or correct the alternate")

    any_patch = False
    for b in beats:
        bid = str(b.get("id"))
        rs = _num(b.get("reaction_space_s"))
        rs = rs if rs is not None else rs_default
        lines = {str(ln.get("id")): ln for ln in b.get("lines") or []}
        setups = [s for s in b.get("setups") or []]
        live = [s for s in setups if usable(s)]
        needs_reaction = reaction_lines(b)
        for lid in needs_reaction:
            if lid not in lines and lid not in all_lines:
                rep.add("F1", bid, "reaction_needed", f"names unknown line {lid}", "CV-D0", "references resolve")

        # CV-D1 line coverage
        for lid, ln in lines.items():
            cov = [s for s in live if lid in (s.get("covers_lines") or [])]
            if not cov:
                dead = [str(s.get("id")) for s in setups if lid in (s.get("covers_lines") or [])]
                ev = f"line {lid} ({ln.get('speaker')}) has no usable covering set-up"
                if dead:
                    ev += f"; only unusable: {', '.join(dead)}"
                rep.add("F1", bid, lid, ev, "CV-D1", "CK-25.D1",
                        fix="add or re-cover a set-up that plays the line (single on the speaker or a master)")
                continue
            if not ln.get("off_screen"):
                spk = str(ln.get("speaker"))
                on_spk = [s for s in cov if s.get("purpose") in ("master", "two-shot", "over")
                          or spk in str(s.get("subject", ""))]
                if not on_spk:
                    rep.add("F4", bid, lid, f"on-screen line {lid}: no covering set-up shows the speaker {spk}",
                            "CV-D1", "CK-25.D1",
                            fix="add the speaker's single or mark the line off_screen if that is the intent")

        # CV-D2 reactions
        for lid in sorted(needs_reaction):
            if lid not in lines and lid not in all_lines:
                continue
            reac = [s for s in live if lid in (s.get("reacts_to") or [])]
            if not reac:
                rep.add("F1", bid, lid, f"line {lid} is marked reaction_needed; no usable set-up reacts_to it",
                        "CV-D2", "CK-25.D1, CK-26",
                        fix=f"add a reaction set-up on the listener for {lid} (with real off-camera line timing)")

        # CV-D3 handles and CV-D4 durations
        for s in live:
            sid = str(s.get("id"))
            h = _num(s.get("handles_s"))
            if h is None:
                rep.add("UNKNOWN", bid, sid, "handles_s missing", "CV-D3", "CK-25.D2",
                        fix="state handles per end; generated clips need them because timing is measured, not assumed")
            elif mh is not None and h + EPS < mh:
                rep.add("F1", bid, sid, f"handles {h:g} s < minimum {mh:g} s", "CV-D3", "CK-25.D2, RM-ED4",
                        fix=f"raise handles_s to {mh:g} s and extend source_length_s accordingly")
            pd = _num(s.get("planned_duration_s"))
            sl = _num(s.get("source_length_s"))
            if pd is not None and sl is not None and h is not None and sl + EPS < pd + 2 * h:
                rep.add("F1", bid, sid, f"source length {sl:g} s < planned {pd:g} s + 2 x handles {h:g} s",
                        "CV-D3", "CK-25.D2, CK-21.D1",
                        fix=f"set the generation/take length to at least {pd + 2 * h:g} s")
            if pd is None:
                rep.add("UNKNOWN", bid, sid, "planned_duration_s missing", "CV-D4", "CK-25.D2",
                        fix="derive the duration from recorded takes, walks and beats")
                continue
            covered = [str(x) for x in s.get("covers_lines") or [] if str(x) in all_lines]
            unknown = [x for x in covered if _num(all_lines[x].get("duration_s")) is None
                       or all_lines[x].get("duration_source") == "UNKNOWN"]
            if unknown:
                rep.add("UNKNOWN", bid, sid, f"line duration unknown for {', '.join(unknown)}", "CV-D4",
                        "CK-25.D2, RQ-10", fix="record or temp-read the line and enter its duration")
                continue
            need = sum(_num(all_lines[x]["duration_s"]) or 0.0 for x in covered)
            gets_space = s.get("purpose") == "reaction" or bool(set(covered) & needs_reaction) \
                or bool(set(s.get("reacts_to") or []))
            if gets_space and rs is not None:
                need += rs
            if pd + EPS < need:
                parts = " + ".join(f"{x} {_num(all_lines[x]['duration_s']):g}" for x in covered) or "no lines"
                space = f" + reaction space {rs:g}" if gets_space and rs is not None else ""
                rep.add("F1", bid, sid, f"planned {pd:g} s < {parts}{space} = {need:g} s", "CV-D4",
                        "CK-25.D2, RQ-10, RM-D2",
                        fix=f"lengthen the plan to >= {need:g} s; never speed up the dialogue to fit")
            est = [x for x in covered if all_lines[x].get("duration_source") in ("estimate",)]
            if est:
                rep.add("F4", bid, sid, f"duration rests on estimated line length ({', '.join(est)})", "CV-D4",
                        "RQ-10", fix="re-derive from a recorded or temp take before generation")

        # CV-D5 alternates
        for s in live:
            sid = str(s.get("id"))
            if s.get("risk") not in alt_classes:
                continue
            alt = s.get("alternate")
            if not alt:
                rep.add("F1", bid, sid, f"risk {s.get('risk')} set-up has no alternate (plan policy "
                        f"alternates_required_for={sorted(alt_classes)})", "CV-D5", "RQ-11, RM-E4",
                        fix="name a cuttable alternate (singles, split action, insert) that covers the same lines")
                continue
            if alt not in all_setups:
                continue
            _, a = all_setups[alt]
            if not usable(a):
                rep.add("F1", bid, sid, f"alternate {alt} is {a.get('status')}", "CV-D5", "RQ-11",
                        fix="choose a usable alternate")
                continue
            missing = set(s.get("covers_lines") or []) - set(a.get("covers_lines") or [])
            for other_sid, (_, o) in all_setups.items():
                if other_sid not in (sid, alt) and usable(o) and o.get("risk") not in alt_classes:
                    missing -= set(o.get("covers_lines") or [])
            if missing:
                rep.add("F1", bid, sid, f"if {sid} fails, lines {', '.join(sorted(missing))} lose all coverage "
                        f"(alternate {alt} does not cover them)", "CV-D5", "RQ-11",
                        fix=f"extend {alt}.covers_lines or add a further low-risk set-up")

        # CV-D6 cut motivation
        cuts = b.get("cut_motivation") or []
        if len(live) > 1 and not cuts:
            rep.add("F4", bid, "cut_motivation", f"{len(live)} usable set-ups but no intended cut recorded",
                    "CV-D6", "CK-01, CK-21, CK-26", fix="name each intended cut: from, to, motivation, cut point")
        for c in cuts:
            for end in ("from", "to"):
                if c.get(end) not in all_setups:
                    rep.add("F1", bid, f"cut {c.get('from')}->{c.get('to')}", f"{end} set-up {c.get(end)} unknown",
                            "CV-D0", "references resolve")
            if c.get("motivation") == "action":
                ov = _num(c.get("overlap_s"))
                if ov is None:
                    rep.add("UNKNOWN", bid, f"cut {c.get('from')}->{c.get('to')}", "action cut without overlap_s",
                            "CV-D6", "CK-21.D1", fix="plan the action to overlap in both set-ups and state overlap_s")
                elif min_overlap is not None and ov + EPS < min_overlap:
                    rep.add("F1", bid, f"cut {c.get('from')}->{c.get('to')}",
                            f"overlap {ov:g} s < minimum {min_overlap:g} s", "CV-D6", "CK-21.D1",
                            fix="extend the action overlap in both set-ups")

        if any(s.get("purpose") in ("insert", "cutaway") for s in live):
            any_patch = True

    # CV-D7 insert/cutaway availability
    if not any_patch and plan.get("coverage_family") != "long_take":
        rep.add("F4", None, "coverage", "no usable insert or cutaway in the scene", "CV-D7", "CK-25.D1, CK-27",
                fix="plan a motivated insert or cutaway (a detail the scene needs read, or an attention cue outward)")
    return rep


def main(argv: list[str]) -> int:
    args = list(argv)
    as_json = "--json" in args
    quiet = "--quiet" in args
    args = [a for a in args if a not in ("--json", "--quiet")]
    opts: dict[str, float] = {}
    for flag in ("--min-handle", "--reaction-space"):
        if flag in args:
            i = args.index(flag)
            try:
                opts[flag] = float(args[i + 1])
            except (IndexError, ValueError):
                print(f"usage error: {flag} needs a number", file=sys.stderr)
                return 2
            del args[i:i + 2]
    if len(args) != 1:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    path = Path(args[0])
    try:
        plan = load(path)
    except (OSError, ValueError) as e:
        print(f"usage error: cannot read {path}: {e}", file=sys.stderr)
        return 2
    if not isinstance(plan, dict) or plan.get("schema") != "fcc.coverage_plan@1":
        print("usage error: input is not an fcc.coverage_plan@1 document", file=sys.stderr)
        return 2
    rep = check(plan, opts.get("--min-handle"), opts.get("--reaction-space"))
    verdict = "FAIL" if rep.blocking() else "PASS"
    if any(i["class"] == "UNKNOWN" for i in rep.items) and not any(i["class"] == "F1" for i in rep.items):
        verdict = "UNKNOWN"
    if as_json:
        print(json.dumps({"scene": rep.scene, "verdict": verdict, "findings": rep.items, "not_proven": NOT_PROVEN},
                         indent=2))
    else:
        for i in rep.items:
            if not quiet or i["class"] in ("F1", "UNKNOWN"):
                print(i["line"])
        print(f"VERDICT: {verdict}")
        if not quiet:
            print("A pass does not prove: " + "; ".join(NOT_PROVEN))
    return 1 if rep.blocking() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
