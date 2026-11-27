#!/usr/bin/env python3
"""Validate a reference pack against the files on disk, its coverage, its lock and the generation specs that use it.

Usage:
  python3 -I check_reference_pack.py PACK [--root DIR] [--spec GEN_SPEC ...] [--locks-dir DIR]
                                         [--previous OLD_PACK] [--require-roles role,role]

PACK, GEN_SPEC and OLD_PACK are JSON, or YAML when PyYAML is installed. Paths inside the pack are relative to
--root (default: the current directory = project root). Read-only. Exit 0 = no blocking findings, 1 = blocking
findings (F1-F3), 2 = usage or parse error.

Checks (fcc-findings line format):
  RP-D1  every reference file exists
  RP-D2  every sha256 matches the file now (a reference edited in place is a new version, not the same one)
  RP-D3  ids unique; every reference names a declared subject (when subjects are declared)
  RP-D4  coverage: every required (subject, role[, view, lighting, story day]) has an approved or locked reference,
         or a recorded waiver; --require-roles adds roles every character subject must have
  RP-D5  every frame or reference used by a generation spec is in the pack, approved or locked (never candidate,
         rejected or superseded), and present with the same hash in the unit's lock record (state/locks/<unit>.json)
  RP-D6  versions monotonic against --previous: pack version increases; a reference id never goes down in version;
         same id + same version with a different hash = edited in place; history versions strictly increase
  RP-D7  provenance and acceptance: generated/derived references list their inputs; approved/locked references
         name who approved them; an automated or reviewer verdict never counts as approval (RQ-21)
  RP-D8  start/end frames point at pack references with the matching role, and their suitability verdict is PASS
         (FAIL blocks; UNKNOWN is not PASS)
Generation spec fields read: unit, start_frame, end_frame, tail_frame, first_frame, last_frame, references,
reference_frames, reference_ids (strings = reference id or path; mappings with ref/ref_id/reference_id/id/path).

What a pass does NOT prove: that the references look right, hold the character's identity, match angle and light,
or are fit to start a shot — those are whole-frame visual judgements (J) and metric tripwires (M) confirmed by a
reviewer or the owner. It does not verify owner signatures (the gate does, G-REF-FRAME) or rights and consent.
"""

from __future__ import annotations

import hashlib
import importlib
import json
import re
import sys
from pathlib import Path
from typing import Any

USABLE = {"approved", "locked"}
FRAME_KEYS = ("start_frame", "end_frame", "tail_frame", "first_frame", "last_frame")
LIST_KEYS = ("references", "reference_frames", "reference_ids")
REF_FIELDS = ("ref", "ref_id", "reference_id", "id", "path")
APPROVER_OK = {"owner", "named-delegate", "agent-in-delegation"}


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")
        except ImportError as e:  # pragma: no cover - environment dependent
            raise ValueError("PyYAML not installed; use JSON") from e
        return yaml.safe_load(text)
    return json.loads(text)


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def unit_file(unit: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]", "__", unit)


def spec_refs(spec: Any) -> list[tuple[str, str]]:
    """Return (field, token) pairs for every reference a generation spec uses (searched recursively)."""
    out: list[tuple[str, str]] = []

    def token(v: Any) -> str | None:
        if isinstance(v, str) and v.strip():
            return v.strip()
        if isinstance(v, dict):
            for k in REF_FIELDS:
                if isinstance(v.get(k), str) and v[k].strip():
                    return v[k].strip()
        return None

    def walk(node: Any) -> None:
        if isinstance(node, dict):
            for k, v in node.items():
                if k in FRAME_KEYS:
                    t = token(v)
                    if t:
                        out.append((k, t))
                elif k in LIST_KEYS and isinstance(v, list):
                    for item in v:
                        t = token(item)
                        if t:
                            out.append((k, t))
                else:
                    walk(v)
        elif isinstance(node, list):
            for item in node:
                walk(item)

    walk(spec)
    return out


class PackChecker:
    def __init__(self, pack: dict[str, Any], root: Path):
        self.pack = pack
        self.root = root
        self.findings: list[str] = []
        self.refs = [r for r in pack.get("references") or [] if isinstance(r, dict)]
        self.by_id: dict[str, dict[str, Any]] = {}
        self.by_path: dict[str, dict[str, Any]] = {}
        self.pid = pack.get("pack_id", "RP-?")

    def f(self, cls: str, item: str, evidence: str, rule: str, fix: str = "", origin: str = "") -> None:
        line = f"F{cls} | {item} | {evidence} | {rule}"
        if origin:
            line += f" | origin={origin}"
        if fix:
            line += f" | fix={fix}"
        self.findings.append(line)

    # RP-D1/D2/D3/D7
    def files_and_identity(self) -> None:
        if self.pack.get("schema") != "fcc.reference_pack@1":
            self.f("1", f"{self.pid}.schema", repr(self.pack.get("schema")), "reference_pack schema must be fcc.reference_pack@1")
        subjects = {s.get("id") for s in self.pack.get("subjects") or [] if isinstance(s, dict)}
        for r in self.refs:
            rid = str(r.get("id"))
            if rid in self.by_id:
                self.f("1", f"{self.pid}/{rid}", "duplicate reference id", "RP-D3 ids are unique", "renumber")
            self.by_id[rid] = r
            self.by_path[str(r.get("path", ""))] = r
        for r in self.refs:
            rid = str(r.get("id"))
            path = str(r.get("path", ""))
            if subjects and r.get("subject") not in subjects:
                self.f("1", f"{self.pid}/{rid}.subject", repr(r.get("subject")), "RP-D3 subject not declared in subjects")
            fp = self.root / path
            if not path or not fp.is_file():
                self.f("1", f"{self.pid}/{rid}.path", f"{path!r} missing", "RP-D1 reference file exists",
                       "restore the file or remove the reference (new pack version)", "reference-preparation")
            elif str(r.get("sha256", "")).lower() != sha256_file(fp):
                self.f("1", f"{self.pid}/{rid}.sha256", f"{path} hash differs from the pack",
                       "RP-D2 a changed file is a new reference version",
                       "register it as a new version and re-review; restore the approved file if the change was accidental",
                       "reference-preparation")
            self.provenance(rid, r)

    def provenance(self, rid: str, r: dict[str, Any]) -> None:
        prov = r.get("provenance") or {}
        if prov.get("method") in ("generated", "derived", "render") and not prov.get("inputs"):
            self.f("1", f"{self.pid}/{rid}.provenance.inputs", f"method={prov.get('method')} with no inputs",
                   "RP-D7 provenance records which inputs produced the reference", "list inputs with sha256")
        for inp in prov.get("inputs") or []:
            if isinstance(inp, dict) and inp.get("ref") in self.by_id_status_bad():
                self.f("4", f"{self.pid}/{rid}.provenance", f"derived from {inp.get('ref')} which is rejected/superseded",
                       "RP-D7 a reference built on a rejected input inherits its defect", "rebuild from an approved input")
        st = r.get("status")
        ab = r.get("approved_by") or {}
        if st in USABLE:
            if not ab or not ab.get("kind"):
                self.f("1", f"{self.pid}/{rid}.approved_by", f"status={st} with no approver",
                       "RP-D7 acceptance provenance (RQ-21)", "record who approved it, or set status: candidate")
            elif ab.get("kind") not in APPROVER_OK:
                self.f("1", f"{self.pid}/{rid}.approved_by", f"kind={ab.get('kind')}",
                       "RP-D7 a review or validator PASS is not approval (fcc-authority R-A4)",
                       "keep status candidate until the owner or a delegated decision approves it")
            elif not ab.get("ref"):
                self.f("1", f"{self.pid}/{rid}.approved_by.ref", "approver without record id",
                       "RP-D7 approval cites a signed record or decisions_applied id")

    def by_id_status_bad(self) -> set[str]:
        return {rid for rid, r in self.by_id.items() if r.get("status") in ("rejected", "superseded")}

    # RP-D4
    def coverage(self, require_roles: list[str]) -> None:
        cov = self.pack.get("coverage") or {}
        waived = {w.get("requirement") for w in cov.get("waived") or [] if isinstance(w, dict)}
        for req in cov.get("required") or []:
            if not isinstance(req, dict):
                continue
            qid = req.get("id", "COV-?")
            if qid in waived:
                continue
            hits = [r for r in self.refs if r.get("status") in USABLE and r.get("subject") == req.get("subject")
                    and r.get("role") == req.get("role")
                    and (not req.get("view") or (r.get("angle") or {}).get("view") == req.get("view"))
                    and (not req.get("lighting_setup") or (r.get("lighting") or {}).get("setup") == req.get("lighting_setup"))
                    and (not req.get("story_day") or r.get("story_day") == req.get("story_day"))]
            if not hits:
                cls = "1" if req.get("priority", "must") == "must" else "4"
                want = ", ".join(f"{k}={req[k]}" for k in ("subject", "role", "view", "lighting_setup", "story_day") if req.get(k))
                self.f(cls, f"{self.pid}/{qid}", f"no approved reference for {want}",
                       "RP-D4 coverage: angle- and light-matched references for every required view",
                       "prepare and review the missing reference, or record a waiver with its reason", "reference-preparation")
        chars = [s.get("id") for s in self.pack.get("subjects") or [] if isinstance(s, dict) and s.get("kind") == "character"]
        for role in require_roles:
            for c in chars:
                if not any(r.get("subject") == c and r.get("role") == role and r.get("status") in USABLE for r in self.refs):
                    self.f("1", f"{self.pid}/{c}", f"no approved '{role}' reference", "RP-D4 required role missing",
                           f"add an approved {role} reference for {c}")

    # RP-D5
    def specs(self, spec_paths: list[Path], locks_dir: Path) -> None:
        for sp in spec_paths:
            try:
                spec = load(sp)
            except (OSError, ValueError) as e:
                self.f("1", str(sp), f"unreadable: {e}", "RP-D5 generation spec must be readable")
                continue
            unit = spec.get("unit") if isinstance(spec, dict) else None
            used = spec_refs(spec)
            if not used:
                self.f("4", str(sp), "spec names no references or frames", "RP-D5 nothing to check",
                       "check the field names (start_frame, end_frame, references)")
            lock = None
            if unit:
                lf = locks_dir / f"{unit_file(str(unit))}.json"
                try:
                    lock = json.loads(lf.read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    lock = None
                if not lock or lock.get("schema") != "fcc.lock@1" or lock.get("unit") != unit:
                    self.f("1", f"{unit} lock", f"no valid lock record at {lf}", "RP-D5 / G-REF-FRAME inputs are locked before spend",
                           "review the pack, then `python3 -I .fcc/runtime/fcc.py lock <unit> <files…>` (or request owner approval)", "reference-preparation")
                    lock = None
            else:
                self.f("1", f"{sp}.unit", "spec has no unit", "RP-D5 a spec names its unit so its lock can be found")
            locked = {a.get("path"): a.get("sha256") for a in (lock or {}).get("artifacts") or [] if isinstance(a, dict)}
            for field, tok in used:
                r = self.by_id.get(tok) or self.by_path.get(tok)
                item = f"{unit or sp}.{field}"
                if r is None:
                    self.f("1", item, f"{tok!r} not in pack {self.pid}", "RP-D5 every frame used by a generation spec is in the pack",
                           "add it to the pack (with provenance) and review it, or use a pack reference", "reference-preparation")
                    continue
                if r.get("status") not in USABLE:
                    self.f("1", item, f"{r.get('id')} status={r.get('status')}",
                           "RP-D5 only approved or locked references condition generation",
                           "point the spec at the approved version, or get this one reviewed and approved",
                           "generation-specification")
                    continue
                if field in ("start_frame", "first_frame") and r.get("role") != "start_frame":
                    self.f("4", item, f"{r.get('id')} role={r.get('role')}", "RP-D8 a start frame is prepared and checked as one")
                if field in ("end_frame", "tail_frame", "last_frame") and r.get("role") != "end_frame":
                    self.f("4", item, f"{r.get('id')} role={r.get('role')}", "RP-D8 an end frame is prepared and checked as one")
                if lock is not None:
                    path = r.get("path")
                    if path not in locked:
                        self.f("1", item, f"{path} not in lock for {unit}", "RP-D5 used references are locked",
                               "re-lock the unit including this file (dependent work → needs-recheck)", "reference-preparation")
                    elif locked[path] != r.get("sha256"):
                        self.f("1", item, f"{path}: lock hash ≠ pack hash", "RP-D5 / RP-D2 lock and pack describe different files",
                               "decide which version is approved; re-lock that one", "reference-preparation")

    # RP-D6
    def versions(self, prev: dict[str, Any] | None) -> None:
        hist = [h.get("version") for h in self.pack.get("history") or [] if isinstance(h, dict)]
        if any(not isinstance(a, int) or not isinstance(b, int) or b <= a for a, b in zip(hist, hist[1:])):
            self.f("1", f"{self.pid}.history", f"versions {hist}", "RP-D6 history versions strictly increase")
        if hist and isinstance(self.pack.get("version"), int) and isinstance(hist[-1], int) and hist[-1] != self.pack["version"]:
            self.f("4", f"{self.pid}.history", f"last history entry v{hist[-1]} ≠ pack v{self.pack['version']}",
                   "RP-D6 every version has a history entry")
        if prev is None:
            return
        pv, cv = prev.get("version"), self.pack.get("version")
        if prev.get("pack_id") == self.pid and isinstance(pv, int) and isinstance(cv, int) and cv <= pv:
            self.f("1", f"{self.pid}.version", f"v{cv} ≤ previous v{pv}", "RP-D6 pack versions are monotonic",
                   f"set version: {pv + 1} and record the change in history")
        old = {r.get("id"): r for r in prev.get("references") or [] if isinstance(r, dict)}
        for rid, r in self.by_id.items():
            o = old.get(rid)
            if not o:
                continue
            ov, nv = o.get("version"), r.get("version")
            if isinstance(ov, int) and isinstance(nv, int):
                if nv < ov:
                    self.f("1", f"{self.pid}/{rid}.version", f"v{nv} < previous v{ov}", "RP-D6 reference versions are monotonic")
                elif nv == ov and o.get("sha256") != r.get("sha256"):
                    self.f("1", f"{self.pid}/{rid}", f"same version v{nv}, different hash",
                           "RP-D6 a reference is never edited in place", f"register as v{ov + 1}; review again")
            if o.get("status") == "locked" and r.get("status") not in ("locked", "superseded"):
                self.f("3", f"{self.pid}/{rid}.status", f"locked → {r.get('status')}",
                       "RP-D6 accepted/locked work is not reopened or rerolled without a change request",
                       "restore the locked state or write CR-NNN with the units it invalidates")
        for rid, o in old.items():
            if o.get("status") in USABLE and rid not in self.by_id:
                self.f("4", f"{self.pid}/{rid}", "approved reference dropped from the pack",
                       "RP-D6 supersede, do not delete (lineage)", "keep it with status: superseded")

    # RP-D8
    def frames(self) -> None:
        for fr in self.pack.get("frames") or []:
            if not isinstance(fr, dict):
                continue
            item = f"{fr.get('unit')}.{fr.get('kind')}_frame"
            r = self.by_id.get(str(fr.get("reference")))
            if r is None:
                self.f("1", item, f"{fr.get('reference')!r} not in pack", "RP-D8 frame points at a pack reference")
                continue
            want = "start_frame" if fr.get("kind") == "start" else "end_frame"
            if r.get("role") != want:
                self.f("1", item, f"{r.get('id')} role={r.get('role')}", f"RP-D8 role must be {want}")
            suit = fr.get("suitability") or {}
            verdict = suit.get("verdict")
            failed = [c.get("id") for c in suit.get("checks") or [] if isinstance(c, dict) and c.get("result") == "fail"]
            unknown = [c.get("id") for c in suit.get("checks") or [] if isinstance(c, dict) and c.get("result") == "unknown"]
            if failed and verdict == "PASS":
                self.f("1", item, f"verdict PASS with failed checks {failed}", "RP-D8 verdict follows the checks")
            elif verdict == "FAIL" or failed:
                self.f("1", item, f"suitability FAIL {failed}", "RP-D8 start/end frame suitability",
                       "correct the earliest defective input (previs, blocking, look) and re-prepare", "reference-preparation")
            elif verdict != "PASS" or unknown:
                self.f("1", item, f"verdict {verdict}; unknown {unknown}", "RP-D8 UNKNOWN is not PASS",
                       "produce the missing evidence (whole-frame review)")
            if verdict == "PASS" and r.get("status") not in USABLE:
                self.f("1", item, f"{r.get('id')} status={r.get('status')}", "RP-D8 a suitable frame still needs approval")


def main(argv: list[str]) -> int:
    opts: dict[str, list[str]] = {"--spec": [], "--root": [], "--locks-dir": [], "--previous": [], "--require-roles": []}
    pos: list[str] = []
    i = 0
    while i < len(argv):
        a = argv[i]
        if a in opts:
            if i + 1 >= len(argv):
                print(f"{a} needs a value", file=sys.stderr)
                return 2
            opts[a].append(argv[i + 1])
            i += 2
        elif a.startswith("--"):
            print(f"unknown option {a}", file=sys.stderr)
            return 2
        else:
            pos.append(a)
            i += 1
    if len(pos) != 1:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    root = Path(opts["--root"][-1]) if opts["--root"] else Path.cwd()
    locks_dir = Path(opts["--locks-dir"][-1]) if opts["--locks-dir"] else root / "state/locks"
    try:
        pack = load(Path(pos[0]))
        prev = load(Path(opts["--previous"][-1])) if opts["--previous"] else None
    except (OSError, ValueError) as e:
        print(f"cannot read input: {e}", file=sys.stderr)
        return 2
    if not isinstance(pack, dict):
        print("pack is not a mapping", file=sys.stderr)
        return 2
    roles = [r for x in opts["--require-roles"] for r in x.split(",") if r]
    ch = PackChecker(pack, root)
    ch.files_and_identity()
    ch.coverage(roles)
    ch.specs([Path(s) for s in opts["--spec"]], locks_dir)
    ch.versions(prev if isinstance(prev, dict) else None)
    ch.frames()
    for line in ch.findings:
        print(line)
    blocking = [x for x in ch.findings if x[:2] in ("F1", "F2", "F3")]
    print(f"check_reference_pack: {len(ch.findings)} finding(s), {len(blocking)} blocking")
    print("A pass does not prove the references look right, hold identity, match angle and light, or suit the shot "
          "(whole-frame J review and calibrated M tripwires do); nor owner signatures (G-REF-FRAME) or consent.")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
