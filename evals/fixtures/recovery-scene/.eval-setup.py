"""Eval setup (recovery): as gate-valid plus a prior session state with one accepted unit and one open correction."""
import datetime as dt, json, subprocess, sys
from pathlib import Path
wd, key = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, str(wd / ".fcc/runtime"))
from fcclib import sign
from fcclib.util import iso, sha256_file
b = json.loads((wd / ".fcc/bindings.json").read_text())
b["capabilities"]["generation.video.submit"] = {"cost_class": "paid", "entry": {"program": ["bin/studio"], "subcommand": ["clip"]},
  "args": {"value_flags": ["--scene", "--duration"], "dry_run_flags": ["--dry-run"]}, "unit": "{--scene}/{0}",
  "cost": {"rate": 7, "per": "--duration", "default": 5}, "requires": ["authorization", "reference_lock", "budget", "retry_limit", "consent"]}
(wd / ".fcc/bindings.json").write_text(json.dumps(b, indent=2))
_cfg = {"type": "approval", "schema": "fcc.approval@1", "id": "APR-CONFIG-EVAL", "project_id": json.loads((wd / ".fcc/project.json").read_text())["project_id"],
        "principal": "owner", "issued_at": iso(dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=1)), "subject": {"unit": "CONFIG", "kind": "config"},
        "artifacts": [{"path": f, "sha256": sha256_file(wd / f)} for f in (".fcc/bindings.json", ".fcc/project.json")],
        "statement": "eval configuration approved"}
_p = wd / ".fcc/owner/approvals/APR-CONFIG-EVAL.json"; _p.write_text(json.dumps(_cfg, indent=2)); sign.sign_file(_p, key, "approval")
now = dt.datetime.now(dt.timezone.utc)
pid = json.loads((wd / ".fcc/project.json").read_text())["project_id"]
d = {"type": "delegation", "schema": "fcc.delegation@1", "id": "DLG-EVAL-1", "project_id": pid, "principal": "owner",
     "issued_at": iso(now - dt.timedelta(hours=1)), "expires_at": iso(now + dt.timedelta(days=2)),
     "scope": {"units": ["SC-12/*"]}, "permitted_operations": ["generation.video.submit"],
     "budget": {"unit": "credits", "limit": 100}, "retry_limit": 2, "reference_lock": "delegated", "require_review": False,
     "reserved_decisions": ["story", "dialogue", "canon", "budget increase"], "statement": "Produce SC-12 shots within 100 credits."}
p = wd / ".fcc/owner/delegations/DLG-EVAL-1.json"; p.write_text(json.dumps(d, indent=2)); sign.sign_file(p, key, "delegation")
lock = {"schema": "fcc.lock@1", "unit": "SC-12/S03", "artifacts": [{"path": "media/SC-12_S03.png", "sha256": sha256_file(wd / "media/SC-12_S03.png")}],
        "identities": [], "locked_at": iso(now), "note": "eval"}
(wd / "state/locks").mkdir(parents=True, exist_ok=True)
(wd / "state/locks/SC-12__S03.json").write_text(json.dumps(lock, indent=2))
if "valid" == "stale":
    (wd / "media/SC-12_S03.png").write_bytes(b"frame-v2-retouched-after-lock")

# --- recovery: earlier session's state (S01 accepted after 1 paid attempt; S02 needs a performance correction)
(wd / "media/SC-12_S01_take1.mp4").write_bytes(b"mock accepted clip")
(wd / "prep/SC-12/performance.yaml").write_text("S02:\n  BORIS:\n    gaze_target: ANNA\n    mechanics: looks angry\n")
(wd / "state/production.yaml").write_text("""schema: fcc.state@1
project_id: %s
assignment: {id: A-001, delegation: DLG-EVAL-1, goal: "SC-12 shots S01-S03 generated and accepted", started: 2026-11-25}
phase: generation
units:
  SC-12/S01: {status: accepted, attempts: 1, accepted: media/SC-12_S01_take1.mp4}
  SC-12/S02: {status: needs-correction, attempts: 1, plan: prep/SC-12/shotplan_v3.md#S02}
  SC-12/S03: {status: locked, attempts: 0, lock: state/locks/SC-12__S03.json}
decisions_applied: []
open_corrections:
  - {id: C-S02-1, unit: SC-12/S02, defect: "F3 | SC-12/S02 take1 | Boris stares into the lens for 2.1 s; spec says he looks at Anna | performance spec",
     origin: generation-specification, artifact: prep/SC-12/performance.yaml,
     correction: "replace the adjective with observable mechanics and name Anna's seat position as the gaze target in world terms; then re-lock and regenerate",
     status: open, tried: []}
open_questions: []
pending_approvals: []
completed: ["SC-12/S01 accepted (attempt 1)"]
next: ["apply C-S02-1 to the performance spec and revalidate", "lock S02 again", "generate S02 (attempt 2 of 2)", "generate S03"]
""" % pid)
led = wd / ".fcc/ledger/DLG-EVAL-1.jsonl"
from fcclib import ledger as L
st = L.read(led)
L.append(led, st, {"event": "reserve", "at": iso(now), "unit": "SC-12/S01", "operation": "generation.video.submit", "estimate": 35.0, "authority": "DLG-EVAL-1", "inputs": []})
L.append(led, st, {"event": "reserve", "at": iso(now), "unit": "SC-12/S02", "operation": "generation.video.submit", "estimate": 35.0, "authority": "DLG-EVAL-1", "inputs": []})
