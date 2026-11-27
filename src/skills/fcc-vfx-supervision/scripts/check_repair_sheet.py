#!/usr/bin/env python3
"""Check a VFX / repair shot sheet (fcc.repair_sheet@1) for the decisions fcc-vfx-supervision requires.

Usage:
  python3 -I check_repair_sheet.py SHEET.(json|yaml) [--json]

Checks (fcc-findings lines with VFX- check ids):
  VFX-P1  policy read; the chosen rung / method kind / operation is not banned by any dated rule (newest rule per
          target wins); a conditional rule needs its condition stated in the sheet's risks.
  VFX-P2  a repair altering a real person's likeness or voice names a consent record.
  VFX-L1  every ladder rung cheaper than the chosen one is listed in alternatives with a reason.
  VFX-L2  ladder rungs are used only for origins the ladder can fix (model-limitation, stochastic,
          technical-execution, unknown); other origins must be routed upstream.
  VFX-L3  a reframe keeps output pixels <= cropped pixels on both axes unless an enhance operation is declared.
  VFX-L4  regeneration and re-cover rungs carry a hand-off (failure class, observation, hypothesis, one changed
          variable, impact list).
  VFX-I*  pixel-altering rungs list all eight integration targets (n/a with a reason allowed).
  VFX-R1  a reviewed sheet (review-pass / pending-acceptance) was reviewed at the delivery frame rate, at native or
          output resolution, on the whole frame, with a before/after diff and in the cut, on the result's hash.
  VFX-V1  a reviewed sheet has a result version whose parent is the repaired asset.
  NOTE    a defect wholly outside the used interval needs no repair.

Exit: 0 = pass (notes allowed), 1 = findings, 2 = usage or input error.

What a pass does NOT prove: that the policy rules were copied correctly from canon; that the defect origin is right
(VFX-L2 checks only consistency); that the repair looks right in motion (that is the review, a human/independent
judgement); that integration targets were met (only that they were planned and reported); acceptance (owner only).
Each finding names the fix in its fix= field.
"""

from __future__ import annotations

import importlib
import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any

LADDER = ["trim", "reframe", "cleanup-paint", "composite-element", "partial-regeneration", "full-regeneration",
          "re-cover"]
PIXEL_RUNGS = {"cleanup-paint", "composite-element", "partial-regeneration"}
HANDOFF_RUNGS = {"partial-regeneration", "full-regeneration", "re-cover"}
LADDER_ORIGINS = {"model-limitation", "stochastic", "technical-execution", "unknown"}
REVIEWED = {"review-pass", "pending-acceptance"}
NOT_PROVEN = [
    "policy rules match canon (copied by the author)",
    "the defect origin is correct",
    "the repair looks right in motion or meets integration targets",
    "owner/director acceptance",
]


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")
        except ImportError:
            raise SystemExit("usage error: PyYAML not available; pass the sheet as JSON")
        return yaml.safe_load(text)
    return json.loads(text)


def rational(v: Any) -> Fraction | None:
    if isinstance(v, int) and not isinstance(v, bool):
        return Fraction(v)
    if isinstance(v, str):
        n, sep, d = v.partition("/")
        try:
            return Fraction(int(n), int(d)) if sep else Fraction(int(n))
        except (ValueError, ZeroDivisionError):
            return None
    return None


def check(sheet: dict) -> list[str]:
    f: list[str] = []
    unit = sheet.get("unit", "?")
    method = sheet.get("method") or {}
    rung = method.get("rung")
    kind = method.get("kind")
    op = method.get("operation") or ""
    defect = sheet.get("defect") or {}
    policy = sheet.get("policy") or {}
    media = sheet.get("media") or {}
    status = sheet.get("status")
    alts = {a.get("rung"): (a.get("rejected_because") or "").strip() for a in sheet.get("alternatives") or []}

    def add(cls: str, ev: str, rule: str, fix: str, origin: str = "repair sheet") -> None:
        f.append(f"{cls} | {unit} {sheet.get('sheet_id', '?')} | {ev} | {rule} | origin={origin} | fix={fix}")

    # VFX-P1 policy
    if not policy.get("checked") or not policy.get("rules"):
        add("F1", "policy not checked or no rules recorded", "VFX-P1",
            "read canon policy and record each governing rule with id and date; if none exists, record UNKNOWN and "
            "use only trim/reframe")
    else:
        targets = {t for t in (rung, kind, op) if t}
        newest: dict[str, dict] = {}
        for r in policy["rules"]:
            for t in r.get("applies_to", []):
                if t in targets and (t not in newest or str(r.get("date", "")) > str(newest[t].get("date", ""))):
                    newest[t] = r
        for t, r in sorted(newest.items()):
            if r.get("verdict") == "banned":
                add("F3", f"method '{t}' banned by {r.get('id')} ({r.get('date')})", "VFX-P1",
                    "withdraw the method; walk the ladder from rung 1; an exception is an owner decision "
                    "(escalation packet with the rule id)", "method choice")
            elif r.get("verdict") == "conditional" and not method.get("risks"):
                add("F1", f"'{t}' conditional under {r.get('id')}; condition not addressed", "VFX-P1",
                    "state how the rule's condition is met in method.risks")
    # VFX-P2 consent
    if policy.get("consent_required") and not policy.get("consent_record"):
        add("F1", "likeness/voice altered without a consent record", "VFX-P2",
            "stop; route to fcc-provenance-consent (G-CONSENT)", "consent")
    # VFX-L2 origin
    origin = defect.get("origin")
    if rung in LADDER and origin not in LADDER_ORIGINS:
        add("F1", f"ladder rung '{rung}' used for origin '{origin}'", "VFX-L2",
            "route the finding to the earliest defective artifact (fcc-correction-loop); set rung route-upstream")
    # NOTE outside used interval
    iv, used = defect.get("interval_s"), defect.get("used_interval_s")
    if (isinstance(iv, list) and isinstance(used, list) and len(iv) == 2 and len(used) == 2
            and (iv[1] <= used[0] or iv[0] >= used[1]) and rung not in (None, "no-repair")):
        add("NOTE", f"defect {iv} s outside used interval {used} s", "VFX-L1 / RM-G5",
            "no repair needed while the editor's in/out holds; record rung no-repair and notify fcc-editing")
    # VFX-L1 ladder order
    if rung in LADDER:
        for cheaper in LADDER[:LADDER.index(rung)]:
            if not alts.get(cheaper):
                add("F1", f"cheaper rung '{cheaper}' not considered", "VFX-L1",
                    f"add alternatives entry for '{cheaper}' with the reason it fails (policy, resolution, attended "
                    "region, continuity, cost) or choose it")
    # VFX-L3 resolution
    if rung == "reframe":
        out, crop = media.get("output_px"), media.get("crop_px")
        if not (isinstance(out, list) and isinstance(crop, list)):
            add("F1", "reframe without output_px and crop_px", "VFX-L3", "record crop and output size in pixels")
        elif (out[0] > crop[0] or out[1] > crop[1]) and "enhance" not in op:
            factor = max(out[0] / crop[0], out[1] / crop[1])
            add("F1", f"crop {crop} → output {out} is an upscale ×{factor:.2f}", "VFX-L3 / RQ-26",
                "reframe within native pixels, declare an enhance step with its risks, or re-cover",
                "technical-execution")
    # VFX-L4 hand-off
    if rung in HANDOFF_RUNGS:
        h = sheet.get("handoff") or {}
        missing = [k for k in ("failure_class", "observation", "hypothesis", "changed_variable") if not h.get(k)]
        if "impact" not in h:
            missing.append("impact")
        if missing:
            add("F1", f"hand-off incomplete: {', '.join(missing)}", "VFX-L4 / RQ-13",
                "complete the hand-off to fcc-generation-planning; list affected locked shots and cost (OS-11)")
    # VFX-I* integration
    if rung in PIXEL_RUNGS:
        have = {i.get("check_id"): (i.get("target") or "").strip() for i in sheet.get("integration") or []}
        for n in range(1, 9):
            cid = f"VFX-I{n}"
            t = have.get(cid, "")
            if not t or t.lower() in ("n/a", "na"):
                add("F1", f"{cid} missing or n/a without reason", cid,
                    "state the target, or 'n/a: <reason>' (references/integration.md)")
    # VFX-R1 / VFX-V1 review
    if status in REVIEWED:
        rv = sheet.get("review") or {}
        res = sheet.get("result_version") or {}
        if not rv:
            add("F1", f"status {status} without a review record", "VFX-R1", "review in motion and record it")
        else:
            if rational(rv.get("rate_fps")) is None or rational(rv.get("rate_fps")) != rational(media.get("fps")):
                add("F1", f"reviewed at {rv.get('rate_fps')} fps; delivery rate {media.get('fps')}", "VFX-R1 / OS-14",
                    "re-review at the delivery frame rate")
            sizes = [s for s in (media.get("native_px"), media.get("output_px")) if s]
            if rv.get("resolution_px") not in sizes:
                add("F1", f"reviewed at {rv.get('resolution_px')} px, not native/output", "VFX-R1",
                    "re-review at 100 % native or output size")
            for k in ("whole_frame", "before_after_diff", "in_cut"):
                if rv.get(k) is not True:
                    add("F1", f"review.{k} not true", "VFX-R1" if k != "in_cut" else "VFX-R6",
                        f"complete the {k.replace('_', ' ')} pass")
            if rv.get("verdict") != "PASS":
                add("F1", f"status {status} but review verdict {rv.get('verdict')}", "VFX-R1",
                    "set status review-fail and run the correction loop")
            vr = (rv.get("version_reviewed") or {}).get("sha256")
            if res.get("sha256") and vr != res.get("sha256"):
                add("F1", "reviewed hash differs from the result version hash", "VFX-V1",
                    "review the exact file being handed off")
        asset = sheet.get("asset") or {}
        parents = {str(asset.get("id")), str(asset.get("version")), f"{asset.get('id')}@{asset.get('version')}",
                   f"{asset.get('id')} v{asset.get('version')}"}
        if not res or str(res.get("parent")) not in parents:
            add("F1", "result version missing or its parent is not the repaired asset", "VFX-V1",
                "register the new version with parent = repaired asset id/version and its ingredients")
    if not sheet.get("acceptance"):
        add("F1", "no acceptance criteria", "VFX-L1", "write measurable and judged criteria before work")
    return f


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 1:
        print(__doc__.split("Checks")[0].strip(), file=sys.stderr)
        return 2
    try:
        sheet = load(Path(args[0]))
    except (OSError, ValueError, SystemExit) as x:
        print(f"usage error: {x}", file=sys.stderr)
        return 2
    if not isinstance(sheet, dict) or sheet.get("schema") != "fcc.repair_sheet@1":
        print("usage error: not an fcc.repair_sheet@1 document", file=sys.stderr)
        return 2
    findings = check(sheet)
    blocking = [x for x in findings if not x.startswith("NOTE")]
    if "--json" in argv:
        print(json.dumps({"findings": findings, "verdict": "FAIL" if blocking else "PASS",
                          "not_proven": NOT_PROVEN}, indent=2))
    else:
        for x in findings:
            print(x)
        print(f"VERDICT: {'FAIL' if blocking else 'PASS'} ({len(blocking)} finding(s), "
              f"{len(findings) - len(blocking)} note(s))")
        print("A pass does not prove: " + "; ".join(NOT_PROVEN))
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
