#!/usr/bin/env python3
"""Check measured QC values against compiled deliverable spec lines (fcc-technical-qc).

Usage:
  python3 -I check_qc.py SPEC_LINES.json MEASUREMENTS.json [--json]

Inputs (read-only):
  SPEC_LINES.json    fcc.qc_spec_lines@1 — {"spec": {...}, "lines": [{id, check_id, metric, op, value|target+tolerance|
                     min+max, unit, method?, source, severity?, origin?, fix?}]}; ops: eq le ge lt gt range between in.
  MEASUREMENTS.json  fcc.qc_measurements@1 — {"asset": {...}, "measured_by": [...], "measurements": {metric: scalar |
                     {value, unit, method?, location?} | {unit, values: [{value, location}]}}}

Output: one fcc-findings line per failed line (F1, or NOTE for severity note/fyi) and one UNKNOWN line per line that
could not be decided (missing measurement, unit or method mismatch, inexact frame rate). With --json, prints an
fcc.qc_report@1 document (lines only; screens are not handled here) instead of text.

Exit: 0 = PASS (notes allowed), 1 = FAIL or UNKNOWN, 2 = usage or input error.

What a pass does NOT prove: that the measurements are correct (the meter, its version and gating are the tool's
responsibility); that the spec lines were compiled correctly from the deliverable spec; anything about generative
artefacts (screens need calibration and a human, see references/artefact-screening.md); craft quality; distributor
acceptance. Fix route: the "fix=" field names the smallest correction; "origin=" the earliest defective artifact.
"""

from __future__ import annotations

import json
import sys
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Any

OPS = {"eq", "le", "ge", "lt", "gt", "range", "between", "in"}
NOT_PROVEN = [
    "measurement correctness (meter, version, gating are the tool's responsibility)",
    "that the spec lines match the deliverable spec document",
    "generative artefacts, craft quality and distributor acceptance",
]


def _rational(v: Any) -> Fraction | None:
    """Exact rational for frame rates: ints and 'n/d' strings only; decimals are inexact and return None."""
    if isinstance(v, bool):
        return None
    if isinstance(v, int):
        return Fraction(v)
    if isinstance(v, str) and "/" in v:
        n, _, d = v.partition("/")
        try:
            return Fraction(int(n), int(d))
        except (ValueError, ZeroDivisionError):
            return None
    if isinstance(v, str) and v.isdigit():
        return Fraction(int(v))
    return None


def _requirement_text(line: dict) -> str:
    op, u = line["op"], line.get("unit", "")
    if op == "range":
        return f"{line['target']} ±{line['tolerance']} {u}"
    if op == "between":
        return f"{line['min']}..{line['max']} {u}"
    sym = {"eq": "=", "le": "≤", "ge": "≥", "lt": "<", "gt": ">", "in": "in"}[op]
    return f"{sym} {line.get('value')} {u}".strip()


def _compare(line: dict, value: Any) -> bool | str:
    """True = pass, False = fail, str = reason it cannot be decided."""
    op = line["op"]
    if line.get("unit") == "fps":
        want, got = _rational(line.get("value")), _rational(value)
        if want is None:
            return "spec frame rate is not an exact rational (write e.g. 24000/1001)"
        if got is None:
            return f"measured frame rate {value!r} is not an exact rational"
        if op != "eq":
            return "frame-rate lines support op eq only"
        return want == got
    if op == "eq":
        return value == line.get("value")
    if op == "in":
        return value in (line.get("value") or [])
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return f"non-numeric measurement {value!r} for op {op}"
    if op == "range":
        return abs(value - line["target"]) <= line["tolerance"]
    if op == "between":
        return line["min"] <= value <= line["max"]
    lim = line.get("value")
    if isinstance(lim, bool) or not isinstance(lim, (int, float)):
        return f"spec limit {lim!r} is not numeric"
    return {"le": value <= lim, "ge": value >= lim, "lt": value < lim, "gt": value > lim}[op]


def _items(meas: Any) -> tuple[list[tuple[Any, str]], str | None, str | None]:
    """Normalise a measurement to [(value, location)], unit, method."""
    if isinstance(meas, dict):
        unit, method = meas.get("unit"), meas.get("method")
        if "values" in meas:
            return [(x.get("value"), str(x.get("location", "?"))) for x in meas["values"]], unit, method
        return [(meas.get("value"), str(meas.get("location", "full")))], unit, method
    return [(meas, "full")], None, None


def check(spec: dict, measured: dict) -> dict:
    asset = measured.get("asset") or {}
    aid = asset.get("id", "?")
    mvals = measured.get("measurements") or {}
    lines_out: list[dict] = []
    for line in spec.get("lines", []):
        missing = [k for k in ("id", "check_id", "metric", "op", "unit", "source") if k not in line]
        if missing or line.get("op") not in OPS:
            raise ValueError(f"spec line {line.get('id', '?')}: missing {missing} or bad op {line.get('op')!r}")
        sev = line.get("severity", "fail")
        req = {k: line[k] for k in ("metric", "op", "value", "target", "tolerance", "min", "max", "unit", "method",
                                     "source") if k in line}
        base = {"line_id": line["id"], "check_id": line["check_id"], "class": "D", "requirement": req,
                "unit": line["unit"]}
        origin, fix = line.get("origin", "unknown"), line.get("fix", f"bring {line['metric']} to "
                                                                         f"{_requirement_text(line)}")
        rule = f"{line['check_id']} {line['id']} ({line['source']})"
        reason = None
        if line["metric"] not in mvals:
            reason = "not measured"
        items, unit, method = _items(mvals.get(line["metric"]))
        if reason is None and unit is not None and unit != line["unit"]:
            reason = f"unit mismatch: measured {unit}, spec {line['unit']}"
        if reason is None and line.get("method") and method != line["method"]:
            reason = f"method mismatch: measured {method!r}, spec {line['method']!r}"
        if reason is not None:
            lines_out.append({**base, "measured": None, "result": "UNKNOWN", "severity": sev, "location": "-",
                              "finding": f"UNKNOWN | {aid} | {reason} | {rule}"})
            continue
        for value, loc in items:
            res = _compare(line, value)
            if isinstance(res, str):
                lines_out.append({**base, "measured": value if isinstance(value, (int, float, str)) else None,
                                  "result": "UNKNOWN", "severity": sev, "location": loc,
                                  "finding": f"UNKNOWN | {aid}@{loc} | {res} | {rule}"})
            elif res:
                lines_out.append({**base, "measured": value, "result": "PASS", "severity": sev, "location": loc,
                                  "finding": None})
            else:
                tag = "F1" if sev == "fail" else "NOTE"
                lines_out.append({**base, "measured": value, "result": "FAIL", "severity": sev, "location": loc,
                                  "finding": f"{tag} | {aid}@{loc} | measured {value} {line['unit']} vs "
                                             f"{_requirement_text(line)} | {rule} | origin={origin} | fix={fix}"})
    if any(x["result"] == "FAIL" and x["severity"] == "fail" for x in lines_out):
        verdict = "FAIL"
    elif any(x["result"] == "UNKNOWN" for x in lines_out) or not lines_out:
        verdict = "UNKNOWN"
    else:
        verdict = "PASS"
    sp = spec.get("spec") or {}
    report = {
        "schema": "fcc.qc_report@1",
        "report_id": f"QC-{aid}-{sp.get('id', 'spec')}".replace(" ", "_"),
        "date": str(measured.get("date") or date.today().isoformat()),
        "asset": {k: asset[k] for k in ("id", "path", "sha256", "version", "unit") if k in asset}
        | {"id": aid, "sha256": asset.get("sha256", "UNKNOWN")},
        "deliverable_spec": {"id": str(sp.get("id", "unknown")), "version": str(sp.get("version", "unknown")),
                             "source": str(sp.get("source", "unknown"))} | ({"date": sp["date"]} if "date" in sp else {}),
        "measured_by": measured.get("measured_by") or [{"capability": "qc.technical", "tool": "unknown"}],
        "lines": lines_out,
        "screens": [],
        "verdict": verdict,
        "not_proven": NOT_PROVEN + (["file identity: asset sha256 UNKNOWN"] if asset.get("sha256", "UNKNOWN") ==
                                    "UNKNOWN" else []),
        "routing": [{"finding": x["finding"], "origin": x["finding"].split("origin=")[1].split(" |")[0],
                     "route_to": "owner of origin (references/verdicts-and-routing.md)", "artifact": x["line_id"]}
                    for x in lines_out if x["result"] == "FAIL" and x["severity"] == "fail"],
    }
    return report


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    if len(args) != 2 or any(a not in ("--json",) for a in argv if a.startswith("--")):
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    try:
        spec = json.loads(Path(args[0]).read_text(encoding="utf-8"))
        meas = json.loads(Path(args[1]).read_text(encoding="utf-8"))
        report = check(spec, meas)
    except (OSError, json.JSONDecodeError, ValueError, KeyError, TypeError) as exc:
        print(f"usage/input error: {exc}", file=sys.stderr)
        return 2
    if "--json" in argv:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        for x in report["lines"]:
            if x["finding"]:
                print(x["finding"])
        npass = sum(1 for x in report["lines"] if x["result"] == "PASS")
        print(f"{npass}/{len(report['lines'])} line results PASS")
        print("A pass does not prove: " + "; ".join(report["not_proven"]))
        print(f"VERDICT: {report['verdict']}")
    return 0 if report["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
