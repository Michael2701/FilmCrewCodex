#!/usr/bin/env python3
"""Production economics from a paid-attempt ledger (fcc-producing; definitions in fcc-production-economics).

Usage:
  python3 -I cost_report.py LEDGER.(jsonl|json|csv) [--budget N] [--reserved N] [--retry-limit N]
                            [--remaining-units N] [--completed SEQ[,SEQ...]] [--cut-seconds S] [--json]

Ledger (read-only), one row per paid attempt, exported from the instrument's ledger (never retyped):
  unit           production unit id, e.g. SC-12/S03                          (required)
  attempt        1-based attempt number per unit (and operation)            (required)
  credits        actual spend of the attempt, >= 0                          (required)
  outcome        accepted | rejected | superseded                           (required)
  waste_class    superseded-upstream | rejected-before-lock | planning-defect | model-limitation | stochastic |
                 editorial  (required for rejected/superseded; for accepted only when unused -> editorial)
  origin         defect origin (fcc-correction-loop taxonomy) for rejected/superseded attempts
  seconds_used   seconds of this attempt used in the cut (0 if none)
  optional       sequence (default: unit prefix before '/'), operation, class (shot/risk class), date
A .json file may hold a list of rows. CSV empty cells are treated as missing.

Options:
  --budget N           delegated budget in the ledger's unit -> consumption, headroom and EFC checks (PRD-D3)
  --reserved N         open gate reservations not yet reconciled (commitments)
  --retry-limit N      paid attempts allowed per unit and operation (PRD-D4)
  --remaining-units N  units still to produce -> estimate to complete = N x cost per accepted shot; EFC
  --completed SEQS     sequences whose cut is complete -> cost per completed sequence
  --cut-seconds S      duration of the locked cut; enables cost per finished minute from the cut and flags accepted
                       attempts with seconds_used 0 and no waste class (editorial waste must be tagged)

Checks: PRD-D1 waste class present and valid · PRD-D2 rejects counted (always, by construction) · PRD-D3 budget
headroom / EFC · PRD-D4 attempts <= retry limit · PRD-D5 same non-stochastic origin rejected twice in a row
(re-design, not retry; F4) · PRD-D6 ledger integrity.

Exit: 0 = no findings (NOTE lines allowed), 1 = findings (F1/F4), 2 = usage or input error.

What a pass does not prove: that the ledger is complete or matches the instrument (reconcile first); that waste classes
and defect origins were diagnosed correctly; that accepted means owner/director acceptance (check the records); that
any shot is good; that the next segment will cost the same (rates are measurements of this method, model and class).
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path
from typing import Any

WASTE = ["superseded-upstream", "rejected-before-lock", "planning-defect", "model-limitation", "stochastic", "editorial"]
PREVENTABLE = {"superseded-upstream", "rejected-before-lock", "planning-defect"}
OUTCOMES = {"accepted", "rejected", "superseded"}
ORIGINS = {"screenplay-interpretation", "directorial-intent", "canon-ambiguity", "environment-geometry",
           "character-proportions", "character-placement", "blocking", "camera-placement", "framing", "lighting",
           "continuity", "performance", "reference-preparation", "generation-specification", "model-limitation",
           "editing", "sound", "technical-execution", "unknown"}
NOT_PROVEN = [
    "ledger completeness and agreement with the instrument (reconcile reservations and actuals first)",
    "correct diagnosis of waste classes and defect origins",
    "that 'accepted' rows are owner/director acceptances (RQ-21)",
    "shot quality, and that future segments will cost the same",
]


class UsageError(Exception):
    pass


def _num(v: Any) -> float | None:
    if v is None or v == "":
        return None
    if isinstance(v, bool):
        raise ValueError("boolean is not a number")
    return float(v)


def _str(v: Any) -> str | None:
    if v is None:
        return None
    s = str(v).strip()
    return s or None


def load(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        raise UsageError(f"ledger {path} not found")
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".csv":
        return [dict(r) for r in csv.DictReader(text.splitlines())]
    if path.suffix.lower() == ".json":
        data = json.loads(text)
        if not isinstance(data, list):
            raise UsageError("a .json ledger must be a list of rows")
        return data
    rows = []
    for n, line in enumerate(text.splitlines(), 1):
        if line.strip():
            try:
                rows.append(json.loads(line))
            except ValueError as e:
                raise UsageError(f"line {n}: not JSON ({e})") from e
    return rows


def normalise(raw: list[dict[str, Any]], findings: list[str]) -> list[dict[str, Any]]:
    out, seen = [], set()
    for i, r in enumerate(raw, 1):
        if not isinstance(r, dict):
            findings.append(f"F1 | ledger row {i} | not an object | PRD-D6 ledger integrity | fix=re-export the row")
            continue
        unit = _str(r.get("unit"))
        try:
            attempt = _num(r.get("attempt"))
            credits = _num(r.get("credits"))
            seconds = _num(r.get("seconds_used"))
        except (TypeError, ValueError):
            findings.append(f"F1 | ledger row {i} ({unit}) | non-numeric attempt/credits/seconds_used | PRD-D6 | "
                            "fix=re-export numbers from the instrument")
            continue
        outcome = (_str(r.get("outcome")) or "").lower()
        item = f"{unit or 'row ' + str(i)}#{int(attempt) if attempt is not None else '?'}"
        bad = []
        if not unit:
            bad.append("unit missing")
        if attempt is None or attempt < 1 or attempt != int(attempt):
            bad.append(f"attempt {r.get('attempt')!r} is not a positive integer")
        if credits is None or credits < 0:
            bad.append(f"credits {r.get('credits')!r} missing or negative")
        if seconds is not None and seconds < 0:
            bad.append(f"seconds_used {seconds} < 0")
        if outcome not in OUTCOMES:
            bad.append(f"outcome {r.get('outcome')!r} not in accepted|rejected|superseded")
        op = _str(r.get("operation")) or ""
        key = (unit, op, attempt)
        if key in seen and unit and attempt is not None:
            bad.append("duplicate (unit, operation, attempt)")
        seen.add(key)
        if bad:
            findings.append(f"F1 | {item} | {'; '.join(bad)} | PRD-D6 ledger integrity | "
                            "fix=correct the export from the instrument ledger; never edit spend by hand")
            if not unit or credits is None or credits < 0 or outcome not in OUTCOMES or attempt is None:
                continue
        seq = _str(r.get("sequence")) or unit.split("/")[0]
        out.append({"unit": unit, "attempt": int(attempt), "credits": credits, "outcome": outcome,
                    "waste_class": _str(r.get("waste_class")), "origin": _str(r.get("origin")),
                    "seconds_used": seconds or 0.0, "sequence": seq, "operation": op,
                    "class": _str(r.get("class")), "item": item})
    return out


def _ratio(a: float, b: float) -> float | None:
    return round(a / b, 4) if b else None


def analyse(rows: list[dict[str, Any]], budget: float | None = None, reserved: float = 0.0,
            retry_limit: int | None = None, remaining_units: int | None = None,
            completed: list[str] | None = None, cut_seconds: float | None = None,
            findings: list[str] | None = None) -> dict[str, Any]:
    findings = findings if findings is not None else []
    notes: list[str] = []
    total = sum(r["credits"] for r in rows)
    units: dict[str, list[dict[str, Any]]] = {}
    for r in rows:
        units.setdefault(r["unit"], []).append(r)
    accepted_units = {u for u, rs in units.items() if any(x["outcome"] == "accepted" for x in rs)}
    first_ok = {u for u, rs in units.items() if min(rs, key=lambda x: x["attempt"])["outcome"] == "accepted"}
    seconds = sum(r["seconds_used"] for r in rows if r["outcome"] == "accepted")

    # waste (PRD-D1)
    waste = {c: 0.0 for c in WASTE}
    unclassified = 0.0
    for r in rows:
        wc = r["waste_class"]
        is_waste = r["outcome"] in ("rejected", "superseded") or (r["outcome"] == "accepted" and wc == "editorial")
        if r["outcome"] == "accepted" and wc is None and cut_seconds is not None and r["seconds_used"] == 0:
            findings.append(f"F1 | {r['item']} | accepted, 0 s in the locked cut, no waste class | PRD-D1 every unused "
                            "paid attempt carries a waste class | fix=tag waste_class=editorial")
            unclassified += r["credits"]
            continue
        if not is_waste:
            if wc is not None and wc != "editorial":
                findings.append(f"F1 | {r['item']} | accepted attempt tagged {wc!r} | PRD-D1 waste class only on unused "
                                "attempts | fix=remove the tag or correct the outcome")
            continue
        if wc not in WASTE:
            findings.append(f"F1 | {r['item']} | outcome {r['outcome']}, waste_class {wc!r} | PRD-D1 waste class from "
                            f"{'|'.join(WASTE)} | fix=classify at rejection time (fcc-production-economics)")
            unclassified += r["credits"]
            continue
        if r["outcome"] == "superseded" and wc != "superseded-upstream":
            findings.append(f"F4 | {r['item']} | outcome superseded but waste_class {wc} | PRD-D1 consistency | "
                            "fix=check whether the inputs changed after spend (superseded-upstream)")
        waste[wc] += r["credits"]
        if r["outcome"] in ("rejected", "superseded") and r["origin"] is None:
            notes.append(f"NOTE | {r['item']} | rejected without origin | PRD-D1 origin recorded for rejects | "
                         "fix=diagnose with fcc-correction-loop or record 'unknown'")
        elif r["origin"] is not None and r["origin"] not in ORIGINS:
            notes.append(f"NOTE | {r['item']} | origin {r['origin']!r} not in the fcc-correction-loop taxonomy | "
                         "PRD-D1 | fix=map to a taxonomy origin")
    waste_total = sum(waste.values()) + unclassified

    origins: dict[str, dict[str, float]] = {}
    for r in rows:
        if r["outcome"] in ("rejected", "superseded"):
            o = origins.setdefault(r["origin"] or "unknown", {"attempts": 0, "credits": 0.0})
            o["attempts"] += 1
            o["credits"] += r["credits"]

    # retry limit (PRD-D4) and repeated origin (PRD-D5)
    by_op: dict[tuple[str, str], list[dict[str, Any]]] = {}
    for r in rows:
        by_op.setdefault((r["unit"], r["operation"]), []).append(r)
    for (u, op), rs in by_op.items():
        rs.sort(key=lambda x: x["attempt"])
        if retry_limit is not None and len(rs) > retry_limit:
            findings.append(f"F1 | {u}{' ' + op if op else ''} | {len(rs)} paid attempts | PRD-D4 retry limit "
                            f"{retry_limit} per unit and operation | fix=stop; method change or escalation packet")
        for a, b in zip(rs, rs[1:]):
            if (a["outcome"] == b["outcome"] == "rejected" and a["origin"] and a["origin"] == b["origin"]
                    and a["origin"] not in ("unknown", "technical-execution")
                    and "stochastic" not in (a["waste_class"], b["waste_class"])):
                findings.append(f"F4 | {u} attempts {a['attempt']}-{b['attempt']} | rejected twice, origin "
                                f"{a['origin']} | PRD-D5 repeated non-stochastic failure: re-design, not retry "
                                "(RM-M3) | fix=correct the earliest artifact for that origin before another attempt")
                break

    cpa = _ratio(total, len(accepted_units))
    seqs: dict[str, dict[str, Any]] = {}
    for r in rows:
        s = seqs.setdefault(r["sequence"], {"credits": 0.0, "units": set(), "accepted_units": set(), "seconds_used": 0.0})
        s["credits"] += r["credits"]
        s["units"].add(r["unit"])
        if r["outcome"] == "accepted":
            s["accepted_units"].add(r["unit"])
            s["seconds_used"] += r["seconds_used"]
    seq_out = {k: {"credits": v["credits"], "units": len(v["units"]), "accepted_units": len(v["accepted_units"]),
                   "seconds_used": v["seconds_used"]} for k, v in sorted(seqs.items())}
    done = [s for s in (completed or []) if s]
    for s in done:
        if s not in seqs:
            notes.append(f"NOTE | {s} | listed as completed but not in the ledger | PRD-D2 | fix=check the sequence id")
        elif seqs[s]["accepted_units"] != seqs[s]["units"]:
            notes.append(f"NOTE | {s} | completed, but units without an accepted attempt: "
                         f"{sorted(seqs[s]['units'] - seqs[s]['accepted_units'])} | PRD-D2 | fix=confirm the cut")
    done_present = [s for s in done if s in seqs]
    per_seq = _ratio(sum(seqs[s]["credits"] for s in done_present), len(done_present)) if done_present else None

    classes: dict[str, dict[str, Any]] = {}
    for u, rs in units.items():
        c = rs[0]["class"] or "unclassified"
        e = classes.setdefault(c, {"credits": 0.0, "attempts": 0, "units": 0, "accepted_units": 0})
        e["credits"] += sum(x["credits"] for x in rs)
        e["attempts"] += len(rs)
        e["units"] += 1
        e["accepted_units"] += 1 if u in accepted_units else 0
    for e in classes.values():
        e["cost_per_accepted_shot"] = _ratio(e["credits"], e["accepted_units"])
        e["attempts_per_accepted_shot"] = _ratio(e["attempts"], e["accepted_units"])

    finished = cut_seconds if cut_seconds is not None else seconds
    metrics = {
        "total_credits": total, "attempts": len(rows), "units": len(units), "accepted_units": len(accepted_units),
        "cost_per_accepted_shot": cpa,
        "attempts_per_accepted_shot": _ratio(len(rows), len(accepted_units)),
        "first_attempt_acceptance": _ratio(len(first_ok), len(units)),
        "seconds_used_accepted": seconds,
        "cost_per_accepted_used_second": _ratio(total, seconds),
        "finished_seconds": finished, "finished_seconds_source": "cut" if cut_seconds is not None else "ledger",
        "cost_per_finished_minute": round(total / finished * 60, 2) if finished else None,
        "cost_per_completed_sequence": per_seq, "completed_sequences": done_present,
        "waste_by_class": {c: {"credits": v, "share": _ratio(v, total)} for c, v in waste.items()},
        "unclassified_waste_credits": unclassified,
        "waste_share": _ratio(waste_total, total),
        "preventable_share": _ratio(sum(waste[c] for c in PREVENTABLE), total),
        "rejects_by_origin": {k: {"attempts": int(v["attempts"]), "credits": v["credits"],
                                  "share_of_credits": _ratio(v["credits"], total)} for k, v in sorted(origins.items())},
        "by_class": dict(sorted(classes.items())),
        "by_sequence": seq_out,
    }
    budget_out = None
    if budget is not None or remaining_units is not None:
        etc = round(remaining_units * cpa, 2) if remaining_units is not None and cpa is not None else None
        efc = round(total + reserved + etc, 2) if etc is not None else None
        budget_out = {"limit": budget, "spent": total, "reserved": reserved, "estimate_to_complete": etc,
                      "efc": efc, "basis": f"measured cost per accepted shot {cpa} (n={len(accepted_units)})"}
        if remaining_units is not None and cpa is None:
            notes.append("NOTE | estimate to complete | no accepted unit yet, cost per accepted shot UNKNOWN | "
                         "PRD-D3 | fix=run a vertical slice before estimating")
        if budget is not None:
            used = total + reserved
            budget_out["consumption"] = _ratio(used, budget)
            budget_out["variance"] = round(efc - budget, 2) if efc is not None else None
            if used > budget:
                findings.append(f"F1 | budget | spent {total:g} + reserved {reserved:g} = {used:g} > limit {budget:g} | "
                                "PRD-D3 budget headroom (G-BUDGET) | fix=stop paid work; escalation packet to the owner")
            elif efc is not None and efc > budget:
                findings.append(f"F1 | budget forecast | EFC {efc:g} > limit {budget:g} | PRD-D3 EFC within the "
                                "delegated budget | fix=descope, change method or draft a budget-increase request")
            elif budget and used / budget >= 0.8:
                notes.append(f"NOTE | budget | consumption {used / budget:.0%} | PRD-D3 warn at 80 % | "
                             "fix=recompute EFC before releasing the next batch")
    return {"schema": "fcc.cost_report@1", "metrics": metrics, "budget": budget_out,
            "findings": findings, "notes": notes, "not_proven": NOT_PROVEN}


def _fmt(v: Any) -> str:
    return "UNKNOWN" if v is None else (f"{v:g}" if isinstance(v, float) else str(v))


def render(rep: dict[str, Any]) -> str:
    m = rep["metrics"]
    out = ["COST REPORT (fcc-production-economics definitions; all attempts counted, rejects included)",
           f"  credits {_fmt(m['total_credits'])} · attempts {m['attempts']} · units {m['units']} · accepted units "
           f"{m['accepted_units']}",
           f"  cost per accepted shot {_fmt(m['cost_per_accepted_shot'])} · attempts per accepted shot "
           f"{_fmt(m['attempts_per_accepted_shot'])} · first-attempt acceptance {_fmt(m['first_attempt_acceptance'])}",
           f"  cost per accepted used second {_fmt(m['cost_per_accepted_used_second'])} · cost per finished minute "
           f"{_fmt(m['cost_per_finished_minute'])} ({m['finished_seconds_source']} seconds {_fmt(m['finished_seconds'])})",
           f"  cost per completed sequence {_fmt(m['cost_per_completed_sequence'])} {m['completed_sequences'] or ''}",
           f"  waste share {_fmt(m['waste_share'])} · preventable share {_fmt(m['preventable_share'])} · "
           f"unclassified waste {_fmt(m['unclassified_waste_credits'])}"]
    out += [f"    {c}: {_fmt(v['credits'])} ({_fmt(v['share'])})" for c, v in m["waste_by_class"].items() if v["credits"]]
    out.append("  rejects by origin:")
    out += [f"    {o}: {v['attempts']} attempts, {_fmt(v['credits'])} credits" for o, v in m["rejects_by_origin"].items()]
    out.append("  by class:")
    out += [f"    {c}: cost/accepted {_fmt(v['cost_per_accepted_shot'])}, attempts/accepted "
            f"{_fmt(v['attempts_per_accepted_shot'])} (n={v['accepted_units']})" for c, v in m["by_class"].items()]
    b = rep["budget"]
    if b:
        out.append(f"  budget limit {_fmt(b['limit'])} · spent {_fmt(b['spent'])} · reserved {_fmt(b['reserved'])} · "
                   f"ETC {_fmt(b['estimate_to_complete'])} · EFC {_fmt(b['efc'])} · consumption "
                   f"{_fmt(b.get('consumption'))} · variance {_fmt(b.get('variance'))}")
    out += rep["findings"] + rep["notes"]
    out.append("VERDICT: " + ("FINDINGS" if rep["findings"] else "PASS"))
    out.append("Not proven: " + "; ".join(rep["not_proven"]))
    return "\n".join(out)


def main(argv: list[str]) -> int:
    args = list(argv)
    opts: dict[str, str] = {}
    flags = {"--budget", "--reserved", "--retry-limit", "--remaining-units", "--completed", "--cut-seconds"}
    as_json = "--json" in args
    args = [a for a in args if a != "--json"]
    pos = []
    i = 0
    while i < len(args):
        if args[i] in flags:
            if i + 1 >= len(args):
                print(f"usage error: {args[i]} needs a value", file=sys.stderr)
                return 2
            opts[args[i]] = args[i + 1]
            i += 2
        elif args[i].startswith("--"):
            print(f"usage error: unknown option {args[i]}\n{__doc__}", file=sys.stderr)
            return 2
        else:
            pos.append(args[i])
            i += 1
    if len(pos) != 1:
        print(__doc__, file=sys.stderr)
        return 2
    try:
        budget = float(opts["--budget"]) if "--budget" in opts else None
        reserved = float(opts.get("--reserved", 0))
        retry = int(opts["--retry-limit"]) if "--retry-limit" in opts else None
        remaining = int(opts["--remaining-units"]) if "--remaining-units" in opts else None
        cut = float(opts["--cut-seconds"]) if "--cut-seconds" in opts else None
        completed = opts["--completed"].split(",") if "--completed" in opts else None
        findings: list[str] = []
        rows = normalise(load(Path(pos[0])), findings)
    except (UsageError, ValueError) as e:
        print(f"usage/input error: {e}", file=sys.stderr)
        return 2
    if not rows and not findings:
        print("usage/input error: ledger has no rows", file=sys.stderr)
        return 2
    rep = analyse(rows, budget, reserved, retry, remaining, completed, cut, findings)
    print(json.dumps(rep, indent=2, ensure_ascii=False) if as_json else render(rep))
    return 1 if rep["findings"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
