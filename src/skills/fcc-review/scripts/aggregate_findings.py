#!/usr/bin/env python3
"""Merge review records of one artifact (Phase 2 `11` §4).

Usage: aggregate_findings.py review1.md [review2.md ...]
Parses `F<n> | item | evidence | rule ...` lines, keys by (item, rule), keeps the highest *cited* class, demotes uncited
F1-F3 to F4, prints the merged findings and verdict. Exit 0 PASS, 1 FAIL, 3 UNKNOWN.
A PASS here does not prove the artifact is good: it only reflects what the reviewers recorded and cited.
"""
import re
import sys

LINE = re.compile(r"^\s*(?:[-*]\s*)?F([1-5])\s*\|\s*([^|]+)\|\s*([^|]+)\|\s*([^|\n]*)(.*)$")
CITE = re.compile(r"(CK-\d{2}\.[DMJE]\d|decision|D-\d|canon|spec|[A-Z]{2,}-\d+|\.md|\.yaml)", re.I)


def parse(text):
    out = []
    for line in text.splitlines():
        m = LINE.match(line)
        if m:
            cls, item, ev, rule, rest = int(m.group(1)), m.group(2).strip(), m.group(3).strip(), m.group(4).strip(), m.group(5)
            out.append({"cls": cls, "item": item, "evidence": ev, "rule": rule, "rest": rest.strip()})
    return out


def main(paths):
    merged = {}
    unknown = False
    for p in paths:
        text = open(p, encoding="utf-8").read()
        if re.search(r"VERDICT:\s*UNKNOWN", text):
            unknown = True
        for f in parse(text):
            if f["cls"] <= 3 and not CITE.search(f["rule"]):
                f["cls"], f["rest"] = 4, (f["rest"] + " | demoted: no citation").strip()
            key = (f["item"].lower(), f["rule"].split()[0].lower() if f["rule"] else "")
            if key not in merged or f["cls"] < merged[key]["cls"]:
                merged[key] = f
    blocking = [f for f in merged.values() if f["cls"] <= 3]
    for f in sorted(merged.values(), key=lambda x: x["cls"]):
        print(f"F{f['cls']} | {f['item']} | {f['evidence']} | {f['rule']} {f['rest']}".rstrip())
    verdict = "FAIL" if blocking else ("UNKNOWN" if unknown else "PASS")
    print(f"VERDICT: {verdict}  ({len(blocking)} blocking, {len(merged)} total)")
    print("Note: a merged PASS does not prove quality; it reflects only cited findings in the records given.")
    return {"PASS": 0, "FAIL": 1, "UNKNOWN": 3}[verdict]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1:]))
