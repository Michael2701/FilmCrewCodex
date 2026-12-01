#!/usr/bin/env python3
"""Enable Jev in a film project bound to OpenMontage (owner runs this; FCC 0.9.0+). Usage:

    python3 build/jev_enable.py <project root>

Adds to .fcc/bindings.json the `analysis.external` capability (bin/om typesafe_jev) and a forbidden_mcp_tools pattern
for TypeSafe MCP tools, and to .fcc/project.json the `jev` block (context: shadow, review: active, routing/visual: off,
data allowlist: production_spec only, caps 1 USD / 500 requests). Changing these files voids the current config
approval until the owner signs a new one (docs/JEV.md § 3). Idempotent.
"""
import json
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
pp, bp = root / ".fcc/project.json", root / ".fcc/bindings.json"
p, b = json.loads(pp.read_text()), json.loads(bp.read_text())
p["jev"] = {"mode": "active",
            "features": {"context": "shadow", "review": "active", "routing": "off", "visual": "off"},
            "send": ["production_spec"],
            "max_usd": 1.0, "max_requests": 500, "model": "jev-latest", "unit": "fcc/jev", "timeout_s": 90,
            "context_min_chars": 4000}
b["capabilities"]["analysis.external"] = {
    "cost": {"fixed": 0.01, "resource": "usd"},
    "cost_class": "paid",
    "entries": [
        {"args": {"dry_run_flags": ["--dry-run"],
                  "value_flags": ["--unit", "--inputs", "--stage", "--skill", "--attempt"]},
         "entry": {"program": ["bin/om"], "subcommand": ["typesafe_jev"]}, "unit": "{--unit}"},
        {"entry": {"instrument": "openmontage"}}],
    "instrument_enforced": True,
    "requires": ["authorization", "budget", "retry_limit"]}
pat = {"pattern": "mcp__.*typesafe.*", "reason": "provider MCP tools bypass the instrument boundary"}
if pat not in b.setdefault("forbidden_mcp_tools", []):
    b["forbidden_mcp_tools"].append(pat)
pp.write_text(json.dumps(p, indent=2, ensure_ascii=False) + "\n")
bp.write_text(json.dumps(b, indent=2, ensure_ascii=False) + "\n")
print(f"Jev enabled in {root}: analysis.external bound to bin/om typesafe_jev; jev block written.")

# drafts for the owner's batch signature (FCC runtime of this repository, the project's own owner store)
import subprocess
fcc = [sys.executable, "-I", str(Path(__file__).resolve().parent.parent / "runtime/fcc.py")]
for args in (["owner", "draft-approval", "--unit", "CONFIG", "--kind", "config", "--artifact", ".fcc/bindings.json",
              "--artifact", ".fcc/project.json", "--statement",
              "Enable Jev (TypeSafe AI): analysis.external bound to bin/om typesafe_jev; context in shadow, "
              "review prechecks active, routing and visual off; only production specs may be sent."],
             ["owner", "draft-delegation", "--units", "fcc/jev", "--operations", "analysis.external",
              "--budget", "1", "usd", "analysis.external", "--retry-limit", "500", "--days", "30",
              "--statement", "Jev checks: review prechecks of production specs, nothing else is sent."]):
    r = subprocess.run(fcc + args + ["--project", str(root)], cwd=root, capture_output=True, text=True)
    print((r.stdout or r.stderr).strip())
    if r.returncode:
        sys.exit(r.returncode)
