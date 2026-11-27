"""Tests for src/skills/fcc-vfx-supervision/scripts/check_repair_sheet.py (stdlib + pytest, no network)."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/skills/fcc-vfx-supervision"
SCRIPT = SKILL / "scripts/check_repair_sheet.py"
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(SKILL / "scripts"))

import check_repair_sheet as crs  # noqa: E402
from fcclib import schema as fcc_schema  # noqa: E402

SCHEMA = json.loads((ROOT / "runtime/schemas/repair_sheet.schema.json").read_text(encoding="utf-8"))

BASE = {
    "schema": "fcc.repair_sheet@1", "sheet_id": "RS-T-01", "date": "2026-11-25", "unit": "SC-01/S01",
    "asset": {"id": "A-1", "version": 1, "sha256": "UNKNOWN"},
    "defect": {"finding": "F1 | SC-01/S01 v1 | x | y", "interval_s": [1.0, 2.0], "used_interval_s": [0.5, 3.0],
               "origin": "stochastic"},
    "policy": {"checked": True, "rules": [
        {"id": "P-1", "date": "2026-11-01", "verdict": "allowed", "applies_to": ["composite-element", "composite"]}]},
    "media": {"native_px": [1920, 1080], "output_px": [1920, 1080], "fps": "24/1"},
    "method": {"kind": "repair-cleanup", "rung": "trim", "executor": "fcc-editing"},
    "alternatives": [], "acceptance": [{"criterion": "defect gone", "class": "J"}], "status": "planned",
}


def sheet(**over) -> dict:
    s = copy.deepcopy(BASE)
    for k, v in over.items():
        s[k] = v
    return s


def ids(findings: list[str]) -> str:
    return "\n".join(findings)


def test_template_is_valid_and_passes():
    yaml = __import__("yaml")
    t = yaml.safe_load((SKILL / "assets/templates/repair_sheet.yaml").read_text(encoding="utf-8"))
    assert fcc_schema.validate(t, SCHEMA) == []
    assert crs.check(t) == []


def test_base_valid_against_schema():
    assert fcc_schema.validate(sheet(), SCHEMA) == []
    assert crs.check(sheet()) == []


def test_banned_method_newest_rule_wins():
    rules = [{"id": "P-2", "date": "2026-11-12", "verdict": "allowed", "applies_to": ["composite-element"]},
             {"id": "P-7", "date": "2026-11-15", "verdict": "banned", "applies_to": ["composite-element"]}]
    s = sheet(policy={"checked": True, "rules": rules},
              method={"kind": "composite", "rung": "composite-element", "executor": "op"},
              alternatives=[{"rung": r, "rejected_because": "no good"} for r in ("trim", "reframe", "cleanup-paint")])
    s["integration"] = [{"check_id": f"VFX-I{n}", "target": "t"} for n in range(1, 9)]
    out = ids(crs.check(s))
    assert "F3" in out and "P-7" in out and "VFX-P1" in out


def test_newer_allow_supersedes_older_ban():
    rules = [{"id": "P-1", "date": "2026-10-01", "verdict": "banned", "applies_to": ["cleanup-paint"]},
             {"id": "P-9", "date": "2026-11-20", "verdict": "allowed", "applies_to": ["cleanup-paint"]}]
    s = sheet(policy={"checked": True, "rules": rules},
              method={"kind": "repair-cleanup", "rung": "cleanup-paint", "executor": "op"},
              alternatives=[{"rung": "trim", "rejected_because": "beat"}, {"rung": "reframe", "rejected_because": "coi"}],
              integration=[{"check_id": f"VFX-I{n}", "target": "t"} for n in range(1, 9)])
    assert crs.check(s) == []


def test_policy_not_checked():
    assert "VFX-P1" in ids(crs.check(sheet(policy={"checked": False, "rules": []})))


def test_ladder_requires_cheaper_rungs():
    s = sheet(method={"kind": "generate", "rung": "full-regeneration", "executor": "fcc-generation-planning"},
              handoff={"to": "fcc-generation-planning", "failure_class": "stochastic", "observation": "o",
                       "hypothesis": "h", "changed_variable": "seed", "impact": []})
    out = ids(crs.check(s))
    for r in ("trim", "reframe", "cleanup-paint", "composite-element", "partial-regeneration"):
        assert f"'{r}'" in out


def test_planning_origin_must_route_upstream():
    s = sheet()
    s["defect"]["origin"] = "generation-specification"
    assert "VFX-L2" in ids(crs.check(s))
    s["method"]["rung"] = "route-upstream"
    assert "VFX-L2" not in ids(crs.check(s))


def test_outside_used_interval_is_note_only():
    s = sheet()
    s["defect"]["interval_s"] = [0.8, 2.4]
    s["defect"]["used_interval_s"] = [2.6, 4.8]
    f = crs.check(s)
    assert f and all(x.startswith("NOTE") for x in f)


def test_reframe_upscale_flagged():
    s = sheet(method={"kind": "editorial", "rung": "reframe", "executor": "fcc-editing"},
              alternatives=[{"rung": "trim", "rejected_because": "beat"}])
    s["media"]["crop_px"] = [1477, 831]
    assert "VFX-L3" in ids(crs.check(s))
    s["media"]["crop_px"] = [1920, 1080]
    assert crs.check(s) == []


def test_handoff_required_for_regeneration():
    alts = [{"rung": r, "rejected_because": "x y z"} for r in ("trim", "reframe", "cleanup-paint", "composite-element")]
    s = sheet(method={"kind": "generate", "rung": "partial-regeneration", "executor": "fcc-generation-planning"},
              alternatives=alts, integration=[{"check_id": f"VFX-I{n}", "target": "t"} for n in range(1, 9)])
    assert "VFX-L4" in ids(crs.check(s))


def test_integration_targets_required_for_pixel_rungs():
    s = sheet(method={"kind": "repair-cleanup", "rung": "cleanup-paint", "executor": "op"},
              alternatives=[{"rung": "trim", "rejected_because": "beat"}, {"rung": "reframe", "rejected_because": "coi"}],
              integration=[{"check_id": "VFX-I1", "target": "edges"}, {"check_id": "VFX-I6", "target": "n/a"}])
    out = ids(crs.check(s))
    assert "VFX-I6" in out and "VFX-I2" in out


def test_review_on_stills_fails():
    s = sheet(status="review-pass",
              review={"version_reviewed": {"id": "A-1v2", "sha256": "UNKNOWN"}, "rate_fps": "0",
                      "resolution_px": [1920, 1080], "interval_s": [0.5, 3.0], "whole_frame": True,
                      "before_after_diff": False, "in_cut": False, "results": [], "verdict": "PASS"},
              result_version={"id": "A-1v2", "parent": "A-1"})
    assert fcc_schema.validate(s, SCHEMA) == []
    out = ids(crs.check(s))
    assert "VFX-R1" in out and "VFX-R6" in out and "before after diff" in out


def test_consent_required():
    s = sheet()
    s["policy"]["consent_required"] = True
    assert "VFX-P2" in ids(crs.check(s))


def test_cli_exit_codes(tmp_path):
    good = tmp_path / "good.json"
    good.write_text(json.dumps(sheet()), encoding="utf-8")
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(sheet(policy={"checked": False, "rules": []})), encoding="utf-8")
    junk = tmp_path / "junk.json"
    junk.write_text("{}", encoding="utf-8")
    run = lambda p: subprocess.run([sys.executable, "-I", str(SCRIPT), str(p)], capture_output=True, text=True)  # noqa: E731
    assert run(good).returncode == 0
    r = run(bad)
    assert r.returncode == 1 and "does not prove" in r.stdout
    assert run(junk).returncode == 2
