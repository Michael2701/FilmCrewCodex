#!/usr/bin/env python3
"""Check a generation specification (fcc.generation_spec@1) before it is locked or spent on.

Usage:
  python3 -I check_generation_spec.py SPEC.(json|yaml) [--root DIR] [--skip-files] [--delegation-limit N]
                                      [--today YYYY-MM-DD]

Checks (finding lines in fcc-findings format):
  GS-D1  completeness: required fields, operation prerequisites (start/end frame, references by role)
  GS-D2  durations: beats inside [0, duration_s], t_start < t_end, clip >= cut length + handles, one primary action,
         no overlapping actions for one performer, camera move timing inside the clip       (CK-25.D2, RQ-10, CK-31.D1)
  GS-D3  gaze targets are world ids that are present (people) or declared (items, world_targets); 'lens' only with
         a direct-address decision; no screen-relative targets                              (CK-18.D3, RM-E3)
  GS-D4  presence: everyone acting is present (or enters); in_frame is a subset of present    (RQ-25)
  GS-D5  references: files exist and sha256 matches (start/end frames, camera spec, references, derived_from)
                                                                                               (G-REF-FRAME, RQ-12)
  GS-D6  retry policy: only regeneration-fixable failure classes are retryable; limit within the delegation
                                                                                               (fcc-correction-loop, RQ-13)
  GS-D7  estimate arithmetic and attempt plan                                                   (fcc-production-economics)
  GS-D8  provider notes are dated, scoped T4 observations, not stale                            (RQ-11, RQ-24)
  GS-D9  identities declared; references with a real person's likeness are listed               (G-CONSENT)
  GS-D10 risk: high-risk factors declared; high/very-high risk has anticipated failures and a fallback method
                                                                                               (RM-E4, RM-G1, RQ-11)

Input: JSON, or YAML when PyYAML is installed. Read-only. Exit 0 = PASS (only F4/F5 information), 1 = findings
(F1-F3) or UNKNOWN, 2 = usage or parse error.

What a pass does NOT prove: that the spec serves the scene (directing/review judge that), that the camera, blocking
and ledger it cites are right (their own validators), that the generator can deliver it (capability cards and
attempts show that), or that spend is authorized (only the gate decides: fcc check, G-AUTH ... G-CONSENT).
"""

from __future__ import annotations

import datetime as dt
import hashlib
import importlib
import json
import re
import sys
from pathlib import Path
from typing import Any

REQUIRED = ["schema", "unit", "version", "status", "intent", "operation", "method", "capability", "references",
            "start_state", "beats", "character_behaviour", "camera_behaviour", "physical_constraints", "must_not",
            "risk_class", "anticipated_failures", "retry_policy", "estimate", "identities", "provenance"]
NEEDS_START = {"video.from-key", "video.between-keys", "still.edit", "still.region", "still.extend", "video.extend",
               "video.region", "video.restyle", "video.retime", "image.enhance", "video.enhance"}
NEEDS_END = {"video.between-keys"}
NEEDS_ROLE = {"still.ref": {"identity", "costume", "environment", "layout", "style", "lighting", "colour", "prop"},
              "video.ref": {"identity", "costume", "environment", "prop"},
              "video.guided": {"layout", "camera", "motion"},
              "video.motion-transfer": {"motion"}}
REGENERABLE_OK = {"stochastic-artefact", "minor-motion-glitch", "behaviour-miss", "identity-drift"}
NEVER_RETRY = {"spec-defect": "fix the generation spec", "planning-defect": "fix the plan upstream (blocking, camera, ledger)",
               "reference-defect": "fix the reference pack", "grade-recoverable": "route to the grade",
               "timing-drift": "trim in the edit first", "model-limitation": "change the method or escalate",
               "technical-failure": "check the instrument's job ledger and resume; never resubmit blind",
               "superseded-upstream": "re-derive from the new inputs", "editorial": "not a generation problem"}
SCREEN_WORDS = re.compile(r"\b(left|right|frame|screen|camera|viewer|audience|off-?screen|foreground|background|"
                          r"centre|center|corner|up|down)\b", re.I)
RISK_ORDER = ["low", "medium", "high", "very-high"]


class Report:
    def __init__(self, unit: str) -> None:
        self.unit = unit
        self.lines: list[tuple[str, str]] = []

    def add(self, cls: str, field: str, evidence: str, rule: str, origin: str = "", fix: str = "") -> None:
        s = f"{cls} | {self.unit} {field} | {evidence} | {rule}"
        if origin:
            s += f" | origin={origin}"
        if fix:
            s += f" | fix={fix}"
        self.lines.append((cls, s))

    def count(self, *classes: str) -> int:
        return sum(1 for c, _ in self.lines if c in classes)


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")
        except ImportError:
            raise SystemExit("YAML input needs PyYAML; convert the spec to JSON or install pyyaml")
        return yaml.safe_load(text)
    return json.loads(text)


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check(spec: dict[str, Any], root: Path, skip_files: bool = False, delegation_limit: int | None = None,
          today: dt.date | None = None) -> Report:
    r = Report(str(spec.get("unit", "?")))
    op = str(spec.get("operation", ""))
    is_video = op.startswith("video.")

    # GS-D1 completeness
    for k in REQUIRED:
        if k not in spec:
            r.add("F1", k, "missing", "GS-D1 required field (generation_spec schema)", "generation-specification",
                  f"add {k}")
    if is_video and not isinstance(spec.get("duration_s"), (int, float)):
        r.add("F1", "duration_s", "missing for a video operation", "GS-D1", "generation-specification", "set the clip length")
    if op in NEEDS_START and not spec.get("start_frame"):
        r.add("F1", "start_frame", f"{op} needs an approved start/source frame", "GS-D1 operation prerequisite (06 §7)",
              "reference-preparation", "lock the approved frame and cite path + sha256")
    if op in NEEDS_END and not spec.get("end_frame"):
        r.add("F1", "end_frame", f"{op} needs an end frame", "GS-D1 operation prerequisite (06 §7)",
              "reference-preparation", "lock the end key")
    refs = spec.get("references") or []
    roles = {str(x.get("role")) for x in refs}
    if op in NEEDS_ROLE and not roles & NEEDS_ROLE[op]:
        r.add("F1", "references", f"{op} has no reference with role in {sorted(NEEDS_ROLE[op])}",
              "GS-D1 operation prerequisite (06 §7)", "reference-preparation", "add role-tagged approved references")
    if is_video and not spec.get("beats"):
        r.add("F1", "beats", "no beats for a video operation", "GS-D1 action must be decomposed (CK-31.D1)",
              "generation-specification", "write timed beats")
    for x in spec.get("character_behaviour") or []:
        if not str(x.get("register", "")).strip():
            r.add("F4", f"character_behaviour {x.get('who')}", "no register", "GS-D1 tone stated (RQ-09)", "performance")

    # GS-D4 presence
    ss = spec.get("start_state") or {}
    present = set(map(str, ss.get("present") or []))
    in_frame = set(map(str, ss.get("in_frame") or []))
    for who in sorted(in_frame - present):
        r.add("F1", f"start_state.in_frame {who}", "in frame but not present", "GS-D4 visibility is a subset of presence "
              "(RQ-25)", "continuity", "fix presence in the ledger, then re-derive")
    items = {str(i.get("id")) for i in ss.get("items") or []}
    world = {str(w.get("id")) for w in spec.get("world_targets") or []}
    if not str(ss.get("description", "")).strip():
        r.add("F4", "start_state.description", "missing", "GS-D4 state the first moment before the event (RM-CS2)",
              "generation-specification")
    if not ss.get("ledger"):
        r.add("F4", "start_state.ledger", "no continuity ledger reference", "GS-D4 start state comes from the ledger "
              "(RQ-07)", "continuity", "cite the ledger path, sha256 and shot")

    # GS-D2 durations and beats
    dur = spec.get("duration_s")
    beats = spec.get("beats") or []
    if isinstance(dur, (int, float)):
        cut = spec.get("cut_duration_s")
        h = spec.get("handles") or {}
        if cut is not None:
            need = float(cut) + float(h.get("head_s", 0)) + float(h.get("tail_s", 0))
            if float(dur) + 1e-9 < need:
                r.add("F1", "duration_s", f"{dur} s < cut {cut} s + handles {h.get('head_s', 0)}+{h.get('tail_s', 0)} s",
                      "GS-D2 generated length covers the cut plus handles (CK-25.D2, RQ-10)", "generation-specification",
                      "lengthen the clip or split the shot")
        elif is_video:
            r.add("F4", "cut_duration_s", "planned cut length not stated", "GS-D2 handles cannot be checked (RQ-10)",
                  "editing")
    primaries = [b for b in beats if b.get("primary")]
    if is_video and len(primaries) != 1:
        r.add("F4", "beats.primary", f"{len(primaries)} primary actions", "GS-D2 one main action per unit "
              "(RQ-09; [HY] H-ONE-PRIMARY)", "generation-specification", "mark one primary beat or split the unit")
    by_who: dict[str, list[dict[str, Any]]] = {}
    for b in beats:
        bid = b.get("id", "?")
        t0, t1 = b.get("t_start"), b.get("t_end")
        if not isinstance(t0, (int, float)) or not isinstance(t1, (int, float)):
            r.add("F1", f"beat {bid}", "t_start/t_end missing", "GS-D2", "generation-specification")
            continue
        if t0 >= t1:
            r.add("F1", f"beat {bid}", f"t_start {t0} >= t_end {t1}", "GS-D2 beat timing", "generation-specification")
        if isinstance(dur, (int, float)) and t1 > dur + 1e-9:
            r.add("F1", f"beat {bid}", f"ends at {t1} s after the clip ends ({dur} s)",
                  "GS-D2 beats inside the unit length (RM-P3, BM-08)", "generation-specification",
                  "re-time the beats or split the unit")
        if not str(b.get("mechanics", "")).strip():
            r.add("F1", f"beat {bid}", "no observable mechanics", "GS-D2 mechanics, not adjectives (CK-31.D1, RM-P1)",
                  "performance", "write face/body/hand from → to")
        who = str(b.get("who", ""))
        by_who.setdefault(who, []).append(b)
        if who not in present and not b.get("enters"):
            r.add("F1", f"beat {bid}", f"{who} acts but is not present", "GS-D4 actor must be present or enter (RQ-25)",
                  "continuity", "fix start_state or mark the entrance")
        # GS-D3 gaze
        tgt = str(b.get("gaze_target", "")).strip()
        if tgt == "lens":
            if not b.get("direct_address"):
                r.add("F1", f"beat {bid} gaze", "'lens' without a direct-address decision", "GS-D3 (CK-18)",
                      "performance", "name the world target")
        elif not tgt:
            r.add("F1", f"beat {bid} gaze", "no gaze target", "GS-D3 every look names a target (CK-18.D3, RM-E3)",
                  "performance", "name the person, item or place looked at")
        elif SCREEN_WORDS.search(tgt) and tgt not in present and tgt not in items and tgt not in world:
            r.add("F1", f"beat {bid} gaze", f"{tgt!r} is screen-relative", "GS-D3 world terms only (CK-18.D3, RM-E3)",
                  "performance", "name the person, item or place in the world")
        elif tgt not in present and tgt not in items and tgt not in world:
            r.add("F1", f"beat {bid} gaze", f"target {tgt!r} is not present, not a tracked item, not a world target",
                  "GS-D3 gaze target must exist in the scene (CK-18.D3)", "continuity",
                  "add it to start_state/world_targets or fix the target")
    for who, bs in by_who.items():
        bs = sorted((b for b in bs if isinstance(b.get("t_start"), (int, float)) and isinstance(b.get("t_end"), (int, float))),
                    key=lambda b: b["t_start"])
        for a, b in zip(bs, bs[1:]):
            if b["t_start"] < a["t_end"] - 1e-9:
                r.add("F4", f"beats {a.get('id')}/{b.get('id')}", f"{who} has overlapping actions "
                      f"({a['t_start']}-{a['t_end']} and {b['t_start']}-{b['t_end']} s)",
                      "GS-D2 simultaneous actions for one performer are high-risk (EXP-09-02, BM-18)",
                      "generation-specification", "sequence them or split the unit")
    cam = spec.get("camera_behaviour") or {}
    if cam.get("move") not in (None, "static"):
        if not (cam.get("motivation") or cam.get("decision")):
            r.add("F1", "camera_behaviour", f"{cam.get('move')} without motivation", "GS-D2 move record (CK-15.D1)",
                  "camera-placement", "state the character/action the move follows, or the decision id")
        t0, t1 = cam.get("t_start"), cam.get("t_end")
        if not isinstance(t0, (int, float)) or not isinstance(t1, (int, float)):
            r.add("F1", "camera_behaviour", "move without timing", "GS-D2 move record (CK-15.D1)", "camera-placement")
        elif isinstance(dur, (int, float)) and (t1 > dur + 1e-9 or t0 >= t1):
            r.add("F1", "camera_behaviour", f"move {t0}-{t1} s outside clip {dur} s", "GS-D2", "camera-placement")

    # GS-D5 references and hashes
    def fileref(label: str, ref: dict[str, Any] | None) -> None:
        if not ref:
            return
        path, want = ref.get("path"), str(ref.get("sha256", ""))
        if not path or not re.fullmatch(r"[0-9a-f]{64}", want):
            r.add("F1", label, f"path={path!r} sha256={want[:12]!r}", "GS-D5 every input has path + sha256 (RQ-12)",
                  "reference-preparation", "cite the locked file and its hash")
            return
        if skip_files:
            r.add("UNKNOWN", label, f"{path} not verified (--skip-files)", "GS-D5 hash check", "reference-preparation")
            return
        p = (root / path) if not Path(path).is_absolute() else Path(path)
        if not p.is_file():
            r.add("F1", label, f"{path} does not exist", "GS-D5 referenced input missing", "reference-preparation",
                  "restore the locked file or re-derive the spec")
        elif sha256(p) != want:
            r.add("F1", label, f"{path} sha256 {sha256(p)[:12]}… != spec {want[:12]}…",
                  "GS-D5 input changed since the spec was written (G-REF-FRAME)", "reference-preparation",
                  "re-review the changed input, re-lock, bump the spec version")

    fileref("start_frame", spec.get("start_frame"))
    fileref("end_frame", spec.get("end_frame"))
    fileref("camera_spec", spec.get("camera_spec"))
    fileref("start_state.ledger", ss.get("ledger"))
    for i, ref in enumerate(refs):
        fileref(f"references[{i}] {ref.get('role')}:{ref.get('subject')}", ref)
    for i, ref in enumerate((spec.get("provenance") or {}).get("derived_from") or []):
        fileref(f"provenance.derived_from[{i}]", ref)
    if len(refs) > 6:
        r.add("F4", "references", f"{len(refs)} references", "GS-D5 large reference sets mix identities "
              "(OS-10, EXP-07-08; cap is [HY] and provider-specific)", "reference-preparation", "cap and role-label the set")

    # GS-D6 retry policy
    rp = spec.get("retry_policy") or {}
    for c in rp.get("regenerable") or []:
        if c in NEVER_RETRY:
            r.add("F1", "retry_policy.regenerable", f"{c} listed as regenerable",
                  "GS-D6 a retry needs a regeneration-fixable failure class (fcc-correction-loop, RQ-13)",
                  "generation-specification", NEVER_RETRY[c])
        elif c not in REGENERABLE_OK:
            r.add("F1", "retry_policy.regenerable", f"unknown class {c!r}", "GS-D6", "generation-specification")
    lim = rp.get("limit")
    if not isinstance(lim, int) or lim < 0:
        r.add("F1", "retry_policy.limit", f"{lim!r}", "GS-D6 integer >= 0", "generation-specification")
    elif delegation_limit is not None and lim + 1 > delegation_limit:
        r.add("F1", "retry_policy.limit", f"1 + {lim} attempts > delegation retry_limit {delegation_limit}",
              "GS-D6 never plan beyond the delegation (G-RETRY)", "generation-specification", "lower the limit")

    # GS-D7 estimate
    est = spec.get("estimate") or {}
    try:
        per, n, tot = float(est["per_attempt"]), int(est["attempts_planned"]), float(est["total"])
        if abs(per * n - tot) > max(0.01, 0.001 * tot):
            r.add("F1", "estimate.total", f"{per} x {n} != {tot}", "GS-D7 estimate arithmetic", "generation-specification")
        if isinstance(lim, int) and n > lim + 1:
            r.add("F1", "estimate.attempts_planned", f"{n} > 1 + retry limit {lim}", "GS-D7 plan within the retry policy",
                  "generation-specification")
        if not str(est.get("basis", "")).strip() or not str(est.get("unit", "")).strip():
            r.add("F1", "estimate", "no basis or unit", "GS-D7 estimate states its rate source and unit (RQ-32)",
                  "generation-specification")
    except (KeyError, TypeError, ValueError):
        r.add("F1", "estimate", f"{est!r}", "GS-D7 per_attempt, attempts_planned, total, unit, basis required",
              "generation-specification")

    # GS-D8 provider notes
    for i, pn in enumerate(spec.get("provider_notes") or []):
        if not pn.get("card") or not pn.get("scope"):
            r.add("F1", f"provider_notes[{i}]", "no capability card or scope", "GS-D8 T4 notes are scoped (RQ-11, RQ-24)",
                  "model-limitation", "cite the dated card and the case it covers")
        try:
            d = dt.date.fromisoformat(str(pn.get("as_of")))
            if today and (today - d).days > 90:
                r.add("F4", f"provider_notes[{i}]", f"as_of {d} is {(today - d).days} days old",
                      "GS-D8 stale capability observation ([HY] default expiry 90 days)", "model-limitation",
                      "re-qualify with fcc-model-qualification")
        except ValueError:
            r.add("F1", f"provider_notes[{i}]", f"as_of={pn.get('as_of')!r}", "GS-D8 T4 notes are dated", "model-limitation")

    # GS-D9 identities
    ids = spec.get("identities")
    if not isinstance(ids, list):
        r.add("F1", "identities", f"{ids!r}", "GS-D9 declare identities ([] = no real person) (G-CONSENT)",
              "generation-specification", "list identity ids or []")
    else:
        for ref in refs:
            rp_id = ref.get("real_person")
            if rp_id and rp_id not in ids:
                r.add("F1", "identities", f"reference {ref.get('path')} carries {rp_id}, not declared",
                      "GS-D9 consent covers every likeness used (G-CONSENT)", "generation-specification",
                      "declare the identity; consent is checked by the gate")

    # GS-D10 risk
    risk = spec.get("risk_class")
    factors = []
    if len(in_frame) >= 3:
        factors.append(f"{len(in_frame)} people in frame")
    offscreen_gaze = [b.get("id") for b in beats if str(b.get("gaze_target")) in present - in_frame]
    if offscreen_gaze and len(in_frame) >= 2:
        factors.append(f"off-screen gaze with {len(in_frame)} faces in frame (beats {offscreen_gaze})")
    if risk in RISK_ORDER and factors and RISK_ORDER.index(risk) < 2:
        r.add("F4", "risk_class", f"{risk} despite {'; '.join(factors)}", "GS-D10 risk factors (RM-E4, RM-G1)",
              "generation-specification", "classify high and plan a fallback (re-cover as singles, split)")
    if risk in ("high", "very-high"):
        if not spec.get("anticipated_failures"):
            r.add("F1", "anticipated_failures", f"none for risk {risk}", "GS-D10 failure anticipation", "generation-specification")
        if not (spec.get("method") or {}).get("fallback"):
            r.add("F4", "method.fallback", f"no fallback for risk {risk}", "GS-D10 plan the method change before spend",
                  "generation-specification", "name re-cover/split/insert/composite")

    if spec.get("status") == "locked" and r.count("F1", "F2", "F3"):
        r.add("F1", "status", "locked with blocking findings", "GS-D1 lock only what passes review (fcc-production-economics)",
              "generation-specification", "unlock, correct, re-review")
    return r


def main(argv: list[str]) -> int:
    pos, opts, i = [], {}, 0
    while i < len(argv):
        a = argv[i]
        if a in ("--root", "--delegation-limit", "--today"):
            if i + 1 >= len(argv):
                print(__doc__)
                return 2
            opts[a] = argv[i + 1]
            i += 2
            continue
        if a.startswith("--"):
            opts[a] = True
        else:
            pos.append(a)
        i += 1
    if len(pos) != 1:
        print(__doc__)
        return 2
    try:
        spec = load(Path(pos[0]))
    except (OSError, ValueError) as e:
        print(f"cannot read spec: {e}")
        return 2
    if not isinstance(spec, dict) or spec.get("schema") != "fcc.generation_spec@1":
        print("not a fcc.generation_spec@1 document")
        return 2
    try:
        lim = int(opts["--delegation-limit"]) if "--delegation-limit" in opts else None
        today = dt.date.fromisoformat(str(opts["--today"])) if "--today" in opts else dt.date.today()
    except ValueError:
        print(__doc__)
        return 2
    root = Path(str(opts.get("--root", "."))).resolve()
    rep = check(spec, root, bool(opts.get("--skip-files")), lim, today)
    for _, s in rep.lines:
        print(s)
    blocking, unknown = rep.count("F1", "F2", "F3"), rep.count("UNKNOWN")
    verdict = "FAIL" if blocking else ("UNKNOWN" if unknown else "PASS")
    print(f"VERDICT: {verdict} ({blocking} blocking, {unknown} unknown, {len(rep.lines) - blocking - unknown} information)")
    print("A PASS does not prove: that the spec serves the scene, that its upstream plans are right, that the generator "
          "can deliver it, or that spend is authorized (run `python3 -I .fcc/runtime/fcc.py check <capability> <unit> --estimate N`).")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
