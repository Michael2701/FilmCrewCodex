"""Contract: events written by the real FCC hooks are ingested by OpenMontage's collector (portable interface).
FilmCrewCodex never imports OpenMontage; this test runs OpenMontage in its own interpreter and is skipped without it."""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path

import pytest

from conftest import VIDEO

OM = Path(os.environ.get("FCC_OPENMONTAGE_ROOT", "/nonexistent/OpenMontage"))
PY = OM / ".venv/bin/python"
pytestmark = pytest.mark.skipif(not (OM / "lib/prod_analytics/sources/fcc.py").is_file() or not PY.exists(),
                                reason="OpenMontage with the FCC analytics collector not available")

CODE = """
import json, sys
from lib.prod_analytics import db, report_fcc as R
from lib.prod_analytics.sources import fcc
con = db.connect(sys.argv[1])
fcc.collect(con)
print(json.dumps({"events": [dict(r) for r in con.execute("SELECT type, skill, skill_sha256, gate, packet, start_source FROM fcc_event ORDER BY ts")],
                  "issues": con.execute("SELECT COUNT(*) FROM fcc_ingest_issue").fetchone()[0],
                  "skills": R.skills(con)["skills"], "gates": R.gates(con)["all_denials_by_hook"]}))
"""


def test_hook_events_are_ingested_by_openmontage(proj, tmp_path):
    proj.hook("", {}, event="session-start", extra={"hook_event_name": "SessionStart", "source": "startup"})
    proj.hook("", {}, event="user-prompt", extra={"hook_event_name": "UserPromptSubmit", "prompt": "/fcc-wf-previs SC-12"})
    proj.hook("Skill", {"skill": "fcc-core:fcc-previs-spatial"}, extra={"tool_use_id": "t1"})
    proj.hook("Agent", {"subagent_type": "fcc-core:fcc-reviewer", "prompt": "Review packet: SC-12-plan-1"},
              extra={"tool_use_id": "t2"})
    proj.bash(VIDEO)
    env = {**os.environ, "OPENMONTAGE_FCC_PROJECTS": str(proj.root), "PYTHONPATH": str(OM)}
    r = subprocess.run([str(PY), "-c", CODE, str(tmp_path / "om.db")], cwd=OM, env=env, capture_output=True, text=True,
                       timeout=120)
    assert r.returncode == 0, r.stderr[-2000:]
    out = json.loads(r.stdout.strip().splitlines()[-1])
    man = json.loads((proj.root / ".fcc/runtime/skills_manifest.json").read_text())
    types = [e["type"] for e in out["events"]]
    assert types.count("session.started") == 1 and "prompt.submitted" in types and "agent.requested" in types
    sk = [e for e in out["events"] if e["type"] == "skill.invoked"][0]
    assert sk["skill"] == "fcc-previs-spatial" and sk["skill_sha256"] == man["skills"]["fcc-previs-spatial"]["sha256"]
    assert [e["packet"] for e in out["events"] if e["type"] == "agent.requested"] == ["SC-12-plan-1"]
    assert {"gate": "G-AUTH", "tool": "Bash", "n": 1} in out["gates"]
    assert out["issues"] == 0
    assert {s["skill"] for s in out["skills"]} == {"fcc-previs-spatial", "fcc-wf-previs"}
