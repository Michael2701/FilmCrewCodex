"""Cross-repository conformance of the owner-record contract (ADR-0018): the FilmCrewCodex gate and the OpenMontage
execution boundary must reach the same allow/deny decision for the same signed records.

Runs only when an OpenMontage checkout with `lib/production_control` is available (env FCC_OPENMONTAGE_ROOT, default
the Phase 4 integration worktree). Provider calls are a local test double; nothing is billed.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import subprocess
from pathlib import Path

import pytest

from conftest import NOW, iso, sha256_file  # type: ignore

OM = Path(os.environ.get("FCC_OPENMONTAGE_ROOT", "/nonexistent/OpenMontage"))
PY = OM / ".venv/bin/python"
pytestmark = pytest.mark.skipif(not (OM / "lib/production_control/guard.py").is_file() or not PY.exists(),
                                reason="OpenMontage with production control not available")

PROBE = r"""
import json, sys
sys.path.insert(0, sys.argv[1])
from tools.base_tool import BaseTool, ToolResult, ToolRuntime
class ContractProbe(BaseTool):
    name = "contract_probe"; capability = "video_generation"; runtime = ToolRuntime.API
    def execute(self, inputs):
        return ToolResult(success=True)
r = ContractProbe().execute({"image": sys.argv[2], "attempt": int(sys.argv[4]),
                             "production": {"unit": sys.argv[3]}})
pc = (r.data or {}).get("production_control") or {}
print(json.dumps({"allowed": bool(r.success), "gate": pc.get("gate", "ALL" if r.success else "?"),
                  "error": r.error}))
"""

BINDINGS = {
    "schema": "fcc.bindings@1",
    "capabilities": {
        "generation.video.submit": {
            "cost_class": "paid", "entry": {"instrument": "openmontage"}, "instrument_enforced": True,
            "cost": {"resource": "credits", "fixed": 30},
            "requires": ["authorization", "reference_lock", "budget", "retry_limit", "consent"]}},
}


def om_decide(proj, frame: Path, unit: str, attempt: int, tmp_path: Path) -> dict:
    env = {"PATH": os.environ["PATH"], "HOME": os.environ.get("HOME", ""),
           "OPENMONTAGE_CONTROL_INSECURE_TEST": "1", "OPENMONTAGE_CONTROL_TEST_ANCHOR": str(proj.anchor),
           "ROOMS_ANALYTICS_OPS": str(tmp_path / "ops.jsonl"), "ROOMS_ANALYTICS_DB": str(tmp_path / "a.db")}
    r = subprocess.run([str(PY), "-c", PROBE, str(OM), str(frame), unit, str(attempt)], cwd=str(proj.root),
                       capture_output=True, text=True, env=env, timeout=120)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout.strip().splitlines()[-1])


def fcc_decide(proj, unit: str) -> bool:
    r = proj.fcc("check", "generation.video.submit", unit)
    return r.returncode == 0


@pytest.fixture
def cproj(proj):
    proj.set_bindings(BINDINGS)
    return proj


def both(cproj, tmp_path, frame, unit="SC-12/S03", attempt=1):
    om = om_decide(cproj, frame, unit, attempt, tmp_path)
    return fcc_decide(cproj, unit), om


def test_valid_delegation_both_allow(cproj, tmp_path):
    f = cproj.frame()
    cproj.delegation()
    cproj.lock("SC-12/S03", [f], [])
    fcc, om = both(cproj, tmp_path, f)
    assert fcc and om["allowed"], om


def test_agent_signed_delegation_both_deny(cproj, tmp_path):
    from conftest import keygen  # type: ignore
    f = cproj.frame()
    agent = keygen(tmp_path / "agent")
    cproj.record("delegation", {"type": "delegation", "schema": "fcc.delegation@1", "id": "DLG-AGENT",
                                "project_id": "testfilm", "principal": "owner",
                                "issued_at": iso(NOW - dt.timedelta(hours=1)),
                                "expires_at": iso(NOW + dt.timedelta(days=3)), "scope": {"units": ["**"]},
                                "permitted_operations": ["generation.video.submit"],
                                "budget": {"unit": "credits", "limit": 10 ** 6}, "retry_limit": 9,
                                "reference_lock": "delegated", "reserved_decisions": [], "statement": "x"}, key=agent)
    cproj.lock("SC-12/S03", [f], [])
    fcc, om = both(cproj, tmp_path, f)
    assert not fcc and not om["allowed"] and om["gate"] == "G-AUTH"


def test_expired_newest_delegation_both_deny_without_fallback(cproj, tmp_path):
    f = cproj.frame()
    cproj.delegation(id="DLG-OLD", issued_at=iso(NOW - dt.timedelta(days=2)))
    cproj.delegation(id="DLG-NEW", issued_at=iso(NOW - dt.timedelta(hours=2)),
                     expires_at=iso(NOW - dt.timedelta(minutes=5)))
    cproj.lock("SC-12/S03", [f], [])
    fcc, om = both(cproj, tmp_path, f)
    assert not fcc and not om["allowed"] and "DLG-NEW" in om["error"]


def test_revoked_and_superseded_both_deny(cproj, tmp_path):
    f = cproj.frame()
    cproj.delegation(id="DLG-A", issued_at=iso(NOW - dt.timedelta(hours=3)))
    cproj.lock("SC-12/S03", [f], [])
    cproj.record("revocation", {"type": "revocation", "schema": "fcc.revocation@1", "id": "REV-1",
                                "project_id": "testfilm", "principal": "owner", "issued_at": iso(NOW),
                                "revokes": ["DLG-A"], "statement": "stop"})
    fcc, om = both(cproj, tmp_path, f)
    assert not fcc and not om["allowed"]
    cproj.delegation(id="DLG-B", issued_at=iso(NOW - dt.timedelta(hours=2)), scope={"units": ["SC-99/*"]},
                     supersedes=["DLG-C"])
    cproj.delegation(id="DLG-C", issued_at=iso(NOW - dt.timedelta(hours=4)))
    fcc, om = both(cproj, tmp_path, f, attempt=2)
    assert not fcc and not om["allowed"]


def test_stale_lock_and_changed_config_both_deny(cproj, tmp_path):
    f = cproj.frame()
    cproj.delegation()
    cproj.lock("SC-12/S03", [f], [])
    f.write_bytes(b"repainted")
    fcc, om = both(cproj, tmp_path, f)
    assert not fcc and not om["allowed"] and om["gate"] == "G-LOCK"
    f.write_bytes(b"frame-v1")
    b = json.loads((cproj.root / ".fcc/bindings.json").read_text())
    b["capabilities"]["generation.video.submit"]["cost"]["fixed"] = 0.01
    (cproj.root / ".fcc/bindings.json").write_text(json.dumps(b))
    fcc, om = both(cproj, tmp_path, f, attempt=2)
    assert not fcc and not om["allowed"] and om["gate"] == "G-CONFIG"


def test_multi_resource_budgets_are_accepted_by_both(cproj, tmp_path):
    f = cproj.frame()
    cproj.delegation(budget=None, budgets=[{"unit": "credits", "limit": 100}, {"unit": "usd", "limit": 2}])
    p = cproj.root / ".fcc/owner/delegations/DLG-1.json"
    d = json.loads(p.read_text())
    d.pop("budget")
    p.write_text(json.dumps(d, indent=2))
    from fcclib import sign  # type: ignore
    sign.sign_file(p, cproj.key, "delegation")
    cproj.lock("SC-12/S03", [f], [])
    fcc, om = both(cproj, tmp_path, f)
    assert fcc and om["allowed"], om


def test_multi_unit_approval_same_decision_per_unit(cproj, tmp_path):
    """ADR-0031: one approval covering S03 and S04; each unit is locked with only its own file in both gates."""
    f3, f4 = cproj.frame("SC-12_S03.png", b"s03"), cproj.frame("SC-12_S04.png", b"s04")
    cproj.delegation(reference_lock="owner")
    cproj.record("approval", {"type": "approval", "schema": "fcc.approval@1", "id": "APR-BATCH",
                              "project_id": "testfilm", "principal": "owner", "issued_at": iso(NOW),
                              "subject": {"units": ["SC-12/S03", "SC-12/S04"], "kind": "reference_frame"},
                              "artifacts": [{"path": "media/SC-12_S03.png", "sha256": sha256_file(f3), "unit": "SC-12/S03"},
                                            {"path": "media/SC-12_S04.png", "sha256": sha256_file(f4), "unit": "SC-12/S04"}],
                              "identities": [], "statement": "Start frames of SC-12 approved."})
    fcc, om = both(cproj, tmp_path, f3)
    assert fcc and om["allowed"], om
    fcc, om = both(cproj, tmp_path, f4, unit="SC-12/S03", attempt=2)     # S04's frame is not S03's input
    assert not om["allowed"] and om["gate"] == "G-LOCK"
    f4.write_bytes(b"s04 repainted")
    fcc, om = both(cproj, tmp_path, f4, unit="SC-12/S04")
    assert not fcc and not om["allowed"] and om["gate"] == "G-LOCK"
    fcc, om = both(cproj, tmp_path, f3, attempt=3)
    assert fcc and om["allowed"], om
