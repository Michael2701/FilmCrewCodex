#!/usr/bin/env python3
"""Check an identity_spec for scale and identity-definition defects (fcc-casting-identity).

Usage: python3 -I check_identity_scale.py IDENTITY_SPEC.(json|yaml) [--table]

Reads the spec only (never writes). YAML needs PyYAML if installed; JSON always works.
Exit 0 = no blocking findings (F4 advisories may be printed), 1 = blocking findings (F1-F3), 2 = usage/parse error.

Checks (findings use the fcc-findings line format):
  CI-D1  every character has a numeric stature in metres (RQ-08)
  CI-D2  stated pose heights agree with the derivation from stature and proportions:
           standing eye  = stature + footwear - eye_offset
           seated top    = seat_height + sitting_height_ratio * stature
           seated eye    = seated top - eye_offset
         other poses (kneeling, stooping) must cite a source and keep eye < head top <= standing top
  CI-D3  children / adolescents are not built from adult proportions (basis 'adult'); stylised needs a decision
  CI-D4  every relation (who reaches whose waist, eyes above the table...) recomputed from the numbers; the
         wording is generated, never hand-written (CK-13.D2, RM-H5)
  CI-D5  invariants exist; no feature is both invariant and allowed to vary; intended changes to an invariant
         cite a decision
  CI-D6  real-person likeness or voice is handed to fcc-provenance-consent with identity ids (G-CONSENT)
  CI-D7  approved / cast states cite an owner record; the agent never casts or approves (R-A4)
--table prints the pose-height and pairwise scale table for previs and cinematography.

What a pass does NOT prove: that the cast is right, that the proportions source is valid for this character,
that generated frames respect the scale (CK-13.M1 measures that), or that consent is valid (the gate checks
signed records). A derivation is only as good as its ratios; the ratios are canon or cited sources.
"""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path
from typing import Any

CHILD_STAGES = {"infant", "toddler", "child", "adolescent"}
POSES = ("standing", "seated", "kneeling", "stooping")


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")
        except ImportError as e:  # pragma: no cover - environment dependent
            raise ValueError("PyYAML not installed; convert the spec to JSON") from e
        return yaml.safe_load(text)
    return json.loads(text)


def num(x: Any) -> float | None:
    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) else None


class Checker:
    def __init__(self, spec: dict[str, Any]):
        self.spec = spec
        self.tol = num(spec.get("tolerance_m")) or 0.02
        self.findings: list[str] = []
        self.chars = {c.get("id"): c for c in spec.get("characters") or [] if isinstance(c, dict)}
        self.derived: dict[str, dict[str, dict[str, float]]] = {}
        self.relations_out: list[str] = []

    def f(self, cls: str, item: str, evidence: str, rule: str, fix: str = "") -> None:
        self.findings.append(f"F{cls} | {item} | {evidence} | {rule}" + (f" | fix={fix}" if fix else ""))

    # ---- derivation -------------------------------------------------------
    def derive(self, cid: str, c: dict[str, Any]) -> dict[str, dict[str, float]]:
        out: dict[str, dict[str, float]] = {}
        h = num(c.get("stature_m"))
        prop = c.get("proportions") or {}
        poses = c.get("pose_heights") or {}
        if h is None:
            return out
        shoe = num(c.get("footwear_m")) or 0.0
        eo = num(prop.get("eye_offset_m"))
        out["standing"] = {"head_top_m": h + shoe}
        if eo is not None:
            out["standing"]["eye_m"] = h + shoe - eo
        seated = poses.get("seated") or {}
        seat = num(seated.get("seat_height_m"))
        shr = num(prop.get("sitting_height_ratio"))
        if seat is not None and shr is not None:
            out["seated"] = {"head_top_m": seat + shr * h}
            if eo is not None:
                out["seated"]["eye_m"] = seat + shr * h - eo
        for pose in ("kneeling", "stooping"):
            p = poses.get(pose) or {}
            if num(p.get("head_top_m")) is not None:
                out[pose] = {k: float(v) for k, v in p.items() if k in ("head_top_m", "eye_m") and num(v) is not None}
        return out

    # ---- checks -----------------------------------------------------------
    def run(self) -> None:
        if self.spec.get("schema") != "fcc.identity_spec@1":
            self.f("1", "spec.schema", repr(self.spec.get("schema")), "identity_spec schema must be fcc.identity_spec@1")
        units = self.spec.get("units") or {}
        if units.get("length") != "metres":
            self.f("1", "spec.units.length", repr(units.get("length")), "units must be declared (metres)",
                   "declare units: {length: metres, angle: degrees}")
        st = self.spec.get("status")
        if st == "approved" and not self.spec.get("approval_ref"):
            self.f("1", "spec.status", "approved without approval_ref", "CI-D7 / R-A4 approval is a signed owner record",
                   "set status: proposed and request owner approval")
        for cid, c in self.chars.items():
            self.check_char(str(cid), c)
        for r in self.spec.get("relations") or []:
            self.check_relation(r)

    def check_char(self, cid: str, c: dict[str, Any]) -> None:
        h = num(c.get("stature_m"))
        age = c.get("age") or {}
        stage = age.get("life_stage")
        prop = c.get("proportions") or {}
        if h is None:
            self.f("1", f"{cid}.stature_m", f"value {c.get('stature_m')!r}", "CI-D1 numeric stature required (RQ-08, CK-13.D2)",
                   "take the canon number or mark UNKNOWN in open_questions and block dependent previs")
        elif not 0.3 <= h <= 2.6:
            self.f("1", f"{cid}.stature_m", f"{h} m", "CI-D1 stature outside 0.3–2.6 m; unit error?", "check metres vs cm")
        # CI-D3 child proportions
        basis = prop.get("basis")
        if stage in CHILD_STAGES and basis == "adult":
            self.f("1", f"{cid}.proportions.basis", f"life_stage={stage}, basis=adult",
                   "CI-D3 a child is not a scaled adult (head and trunk are proportionally larger)",
                   "use age-specific or measured proportions with a cited source")
        if basis == "stylised" and not prop.get("decision_ref"):
            self.f("3", f"{cid}.proportions", "stylised proportions without decision_ref",
                   "CI-D3 stylisation is an approved departure (R-A3)", "cite the style decision or use measured proportions")
        if basis in ("age-specific", "measured", "adult") and not prop.get("source"):
            self.f("4", f"{cid}.proportions.source", "no source", "CI-D3 proportions need a cited source",
                   "cite canon, a measurement or an anthropometric source")
        if stage in CHILD_STAGES and h is not None and num(prop.get("eye_offset_m")) is not None:
            if num(prop.get("eye_offset_m")) / h < 0.07:  # adult ≈ 0.066 of stature
                self.f("4", f"{cid}.proportions.eye_offset_m", f"{prop['eye_offset_m']} m = {prop['eye_offset_m'] / h:.3f} of stature",
                       "CI-D3 eye offset looks adult-proportioned for a child (head is relatively larger)",
                       "re-derive from an age-specific head height")
        # CI-D2 pose heights
        d = self.derive(cid, c)
        self.derived[cid] = d
        poses = c.get("pose_heights") or {}
        if h is not None and num(prop.get("eye_offset_m")) is None:
            self.f("1", f"{cid}.proportions.eye_offset_m", "missing", "CI-D2 eye heights must be derived, not guessed",
                   "add eye_offset_m from canon or a cited source")
        if "seated" in poses and "seated" not in d:
            self.f("1", f"{cid}.pose_heights.seated", "seat_height_m or sitting_height_ratio missing",
                   "CI-D2 seated height = seat + sitting_height_ratio × stature (not a fixed fraction of stature; RM-H2)",
                   "add seat_height_m (from the set) and sitting_height_ratio")
        for pose, stated in poses.items():
            if not isinstance(stated, dict) or pose not in d:
                continue
            for k in ("head_top_m", "eye_m"):
                sv, dv = num(stated.get(k)), d[pose].get(k)
                if sv is not None and dv is not None and abs(sv - dv) > self.tol:
                    self.f("1", f"{cid}.pose_heights.{pose}.{k}", f"stated {sv:.3f} m, derived {dv:.3f} m",
                           "CI-D2 pose heights are computed from stature and proportions", f"set {k}: {dv:.3f}")
            if pose in ("kneeling", "stooping") and not stated.get("source"):
                self.f("4", f"{cid}.pose_heights.{pose}", "no source", "CI-D2 non-derived pose heights cite canon or a measurement")
        for pose, vals in d.items():
            top, eye = vals.get("head_top_m"), vals.get("eye_m")
            if top is not None and eye is not None and eye >= top:
                self.f("1", f"{cid}.pose_heights.{pose}", f"eye {eye:.3f} ≥ head top {top:.3f}", "CI-D2 eye below head top")
            if pose != "standing" and top is not None and "standing" in d and top > d["standing"]["head_top_m"] + self.tol:
                self.f("1", f"{cid}.pose_heights.{pose}.head_top_m", f"{top:.3f} m above standing {d['standing']['head_top_m']:.3f} m",
                       "CI-D2 a lowered pose cannot be taller than standing")
        # CI-D5 invariants vs variation
        inv = c.get("invariants") or []
        if not inv:
            self.f("1", f"{cid}.invariants", "none", "CI-D5 every character needs identity invariants (RQ-27 whole person)",
                   "list face, age impression, build, hair, signature costume elements, scale")
        inv_feats = {str(i.get("feature", "")).strip().lower() for i in inv if isinstance(i, dict)}
        for v in c.get("allowed_variation") or []:
            feat = str(v.get("feature", "")).strip().lower()
            if feat and feat in inv_feats:
                self.f("1", f"{cid}.allowed_variation.{feat}", "feature is also an invariant",
                       "CI-D5 a feature is either invariant or allowed to vary", "split the feature or remove one entry")
        for ch in c.get("intended_changes") or []:
            feat = str(ch.get("feature", "")).strip().lower()
            if feat in inv_feats and not ch.get("decision_ref"):
                self.f("2", f"{cid}.intended_changes.{feat}", "change to an invariant without decision_ref",
                       "CI-D5 changing established identity is reserved (fcc-authority)", "write a change request")
        # CI-D6 likeness / consent hand-off
        lk = c.get("likeness") or {}
        if lk.get("kind") in ("real-person", "lookalike-risk", "performer-capture"):
            if not lk.get("identities"):
                self.f("1", f"{cid}.likeness.identities", f"kind={lk.get('kind')} with no identity ids",
                       "CI-D6 real-person likeness or voice needs consent identity ids (G-CONSENT)",
                       "hand off to fcc-provenance-consent")
            if lk.get("hand_off") != "fcc-provenance-consent":
                self.f("1", f"{cid}.likeness.hand_off", repr(lk.get("hand_off")), "CI-D6 consent belongs to fcc-provenance-consent")
        # CI-D7 casting authority
        cast = c.get("casting") or {}
        if cast.get("status") == "cast" and not cast.get("decision_ref"):
            self.f("1", f"{cid}.casting.status", "cast without decision_ref",
                   "CI-D7 / R-A4 the cast decision is the owner's", "set options-prepared and present options")

    def point(self, cid: str, point: str, pose: str) -> tuple[float | None, str]:
        c = self.chars.get(cid)
        if c is None:
            return None, f"unknown character {cid}"
        d = self.derived.get(cid) or {}
        if point in ("head_top", "eye"):
            v = (d.get(pose) or {}).get(f"{point}_m")
            return v, "" if v is not None else f"{cid} {point} in pose {pose} not derivable"
        lm = ((c.get("proportions") or {}).get("landmarks_ratio") or {}).get(point)
        h = num(c.get("stature_m"))
        if pose != "standing":
            return None, f"landmark '{point}' only defined standing"
        if num(lm) is None or h is None:
            return None, f"{cid} landmark '{point}' missing in landmarks_ratio"
        return num(lm) * h + (num(c.get("footwear_m")) or 0.0), ""

    def check_relation(self, r: dict[str, Any]) -> None:
        rid = r.get("id", "REL-?")
        sv, why = self.point(str(r.get("subject")), str(r.get("subject_point")), str(r.get("subject_pose")))
        if r.get("reference_pose") == "fixed":
            rv, why2 = num(r.get("reference_height_m")), "" if num(r.get("reference_height_m")) is not None else "reference_height_m missing"
        else:
            rv, why2 = self.point(str(r.get("reference")), str(r.get("reference_point")), str(r.get("reference_pose")))
        if sv is None or rv is None:
            self.f("1", rid, why or why2, "CI-D4 relation not computable from the spec; UNKNOWN is not PASS",
                   "add the missing number")
            return
        tol = num(r.get("tolerance_m")) or 0.05
        delta = sv - rv
        stated = r.get("stated")
        ok = (abs(delta) <= tol) if stated == "at" else (delta > tol if stated == "above" else delta < -tol)
        actual = "at" if abs(delta) <= tol else ("above" if delta > 0 else "below")
        wording = (f"{r.get('subject')} {r.get('subject_point')} ({r.get('subject_pose')}) {sv:.2f} m is {actual} "
                   f"{r.get('reference')} {r.get('reference_point')} ({r.get('reference_pose')}) {rv:.2f} m (Δ {delta:+.2f} m)")
        if not ok:
            self.f("1", rid, f"stated '{stated}', computed: {wording}",
                   "CI-D4 / CK-13.D2 relational wording is computed from canon heights (RM-H5)",
                   f"replace the wording with: {wording}")
        elif r.get("wording") and r.get("wording") != wording:
            self.f("4", f"{rid}.wording", "hand-written wording differs from generated text", "CI-D4 wording is generated",
                   f"wording: {wording}")
        self.relations_out.append(wording)


def table(ch: Checker) -> str:
    rows = ["character | pose | head_top_m | eye_m"]
    for cid, d in ch.derived.items():
        for pose in POSES:
            if pose in d:
                v = d[pose]
                rows.append(f"{cid} | {pose} | {v.get('head_top_m', float('nan')):.3f} | "
                            + (f"{v['eye_m']:.3f}" if "eye_m" in v else "UNKNOWN"))
    ids = list(ch.derived)
    rows.append("pair | pose | eye-height difference m")
    for i, a in enumerate(ids):
        for b in ids[i + 1:]:
            for pose in ("standing", "seated"):
                ea = (ch.derived[a].get(pose) or {}).get("eye_m")
                eb = (ch.derived[b].get(pose) or {}).get("eye_m")
                if ea is not None and eb is not None:
                    rows.append(f"{a}–{b} | {pose} | {ea - eb:+.3f}")
    rows += ["relations:"] + [f"  {w}" for w in ch.relations_out]
    return "\n".join(rows)


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        spec = load(Path(args[0]))
    except (OSError, ValueError) as e:
        print(f"cannot read {args[0]}: {e}", file=sys.stderr)
        return 2
    if not isinstance(spec, dict):
        print("spec is not a mapping", file=sys.stderr)
        return 2
    ch = Checker(spec)
    ch.run()
    for line in ch.findings:
        print(line)
    if "--table" in argv:
        print(table(ch))
    blocking = [x for x in ch.findings if x[:2] in ("F1", "F2", "F3")]
    print(f"check_identity_scale: {len(ch.findings)} finding(s), {len(blocking)} blocking")
    print("A pass does not prove the cast is right, that the proportions source fits this character, that generated "
          "frames hold the scale (CK-13.M1), or that consent is valid (G-CONSENT checks signed records).")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
