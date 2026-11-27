"""Tests for src/skills/fcc-generation-planning/scripts/check_generation_spec.py (stdlib + pytest, no network)."""

from __future__ import annotations

import datetime as dt
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "src/skills/fcc-generation-planning/scripts/check_generation_spec.py"
FIXTURE = ROOT / "evals/fixtures/fcc-generation-planning/spec_template.json"
TEMPLATE = ROOT / "src/skills/fcc-generation-planning/assets/templates/generation_spec.yaml"
SCHEMA = ROOT / "runtime/schemas/generation_spec.schema.json"
TODAY = dt.date(2026, 11, 25)

spec_ = importlib.util.spec_from_file_location("check_generation_spec", SCRIPT)
cg = importlib.util.module_from_spec(spec_)
assert spec_.loader is not None
spec_.loader.exec_module(cg)


def materialize(tmp: Path) -> dict:
    """Template spec with every referenced file created under tmp and real hashes."""
    s = json.loads(FIXTURE.read_text(encoding="utf-8"))

    def fix(ref: dict) -> None:
        p = tmp / ref["path"]
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(("content of " + ref["path"]).encode())
        ref["sha256"] = hashlib.sha256(p.read_bytes()).hexdigest()

    for k in ("start_frame", "end_frame", "camera_spec"):
        if s.get(k):
            fix(s[k])
    fix(s["start_state"]["ledger"])
    for r in s["references"]:
        fix(r)
    for r in s["provenance"]["derived_from"]:
        fix(r)
    return s


def lines(s: dict, root: Path, **kw) -> list[str]:
    rep = cg.check(s, root, today=TODAY, **kw)
    return [x for _, x in rep.lines]


def has(out: list[str], cls: str, check_id: str, item: str = "") -> bool:
    return any(x.startswith(cls + " |") and check_id in x and item in x for x in out)


def test_template_passes_with_real_files(tmp_path):
    s = materialize(tmp_path)
    assert lines(s, tmp_path, delegation_limit=3) == []
    f = tmp_path / "spec.json"
    f.write_text(json.dumps(s), encoding="utf-8")
    p = subprocess.run([sys.executable, "-I", str(SCRIPT), str(f), "--root", str(tmp_path), "--today", "2026-11-25"],
                       capture_output=True, text=True)
    assert p.returncode == 0, p.stdout
    assert "VERDICT: PASS" in p.stdout and "does not prove" in p.stdout


def test_template_matches_fixture_and_schema():
    sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as fschema  # noqa: PLC0415

    s = json.loads(FIXTURE.read_text(encoding="utf-8"))
    assert fschema.validate(s, json.loads(SCHEMA.read_text(encoding="utf-8"))) == []
    try:
        import yaml  # noqa: PLC0415
    except ImportError:
        return
    assert json.loads(json.dumps(yaml.safe_load(TEMPLATE.read_text(encoding="utf-8")))) == s


def test_skip_files_is_unknown_not_pass(tmp_path):
    s = json.loads(FIXTURE.read_text(encoding="utf-8"))
    rep = cg.check(s, tmp_path, skip_files=True, today=TODAY)
    assert rep.count("UNKNOWN") > 0 and rep.count("F1") == 0


def test_hash_mismatch_and_missing_file(tmp_path):
    s = materialize(tmp_path)
    (tmp_path / s["start_frame"]["path"]).write_bytes(b"re-exported")
    (tmp_path / s["references"][0]["path"]).unlink()
    out = lines(s, tmp_path)
    assert has(out, "F1", "GS-D5", "start_frame") and has(out, "F1", "GS-D5", "references[0]")


def test_missing_required_and_operation_prereqs(tmp_path):
    s = materialize(tmp_path)
    del s["identities"]
    del s["start_frame"]
    s["operation"] = "video.between-keys"
    out = lines(s, tmp_path)
    assert has(out, "F1", "GS-D1", "identities")
    assert has(out, "F1", "GS-D1", "start_frame") and has(out, "F1", "GS-D1", "end_frame")


def test_beats_outside_clip_and_handles(tmp_path):
    s = materialize(tmp_path)
    s["beats"][3]["t_end"] = 5.6
    s["cut_duration_s"] = 4.5
    out = lines(s, tmp_path)
    assert has(out, "F1", "GS-D2", "beat B4")
    assert has(out, "F1", "GS-D2", "duration_s")


def test_one_primary_and_overlap(tmp_path):
    s = materialize(tmp_path)
    s["beats"][0]["primary"] = True
    s["beats"][1]["t_start"] = 1.0  # overlaps B1 (0.0-1.2), same performer
    out = lines(s, tmp_path)
    assert has(out, "F4", "GS-D2", "beats.primary")
    assert has(out, "F4", "GS-D2", "beats B1/B2")


def test_gaze_targets(tmp_path):
    s = materialize(tmp_path)
    s["beats"][3]["gaze_target"] = "off screen right"
    s["beats"][2]["gaze_target"] = "CH-Q"
    s["beats"][1]["gaze_target"] = "lens"
    out = lines(s, tmp_path)
    assert has(out, "F1", "GS-D3", "beat B4")   # screen-relative
    assert has(out, "F1", "GS-D3", "beat B3")   # not present
    assert has(out, "F1", "GS-D3", "beat B2")   # lens without direct address
    s["beats"][1]["direct_address"] = "D-77"
    assert not has(lines(s, tmp_path), "F1", "GS-D3", "beat B2")


def test_off_screen_present_target_is_fine(tmp_path):
    s = materialize(tmp_path)
    s["beats"][3]["gaze_target"] = "CH-C"  # present in the back room, not in frame
    out = lines(s, tmp_path)
    assert not any("GS-D3" in x for x in out)
    # but with two faces in frame and a low risk class this is flagged as an undeclared risk factor
    s["risk_class"] = "medium"
    assert has(lines(s, tmp_path), "F4", "GS-D10", "risk_class")


def test_presence(tmp_path):
    s = materialize(tmp_path)
    s["start_state"]["in_frame"].append("CH-X")
    s["beats"][0]["who"] = "CH-Y"
    out = lines(s, tmp_path)
    assert has(out, "F1", "GS-D4", "in_frame CH-X") and has(out, "F1", "GS-D4", "beat B1")
    s["beats"][0]["enters"] = True
    assert not has(lines(s, tmp_path), "F1", "GS-D4", "beat B1")


def test_retry_policy(tmp_path):
    s = materialize(tmp_path)
    s["retry_policy"]["regenerable"] += ["planning-defect", "grade-recoverable"]
    out = lines(s, tmp_path, delegation_limit=2)
    assert has(out, "F1", "GS-D6", "planning-defect") and has(out, "F1", "GS-D6", "grade-recoverable")
    assert has(out, "F1", "GS-D6", "retry_policy.limit")  # 1 + 2 attempts > delegation limit 2


def test_estimate_arithmetic(tmp_path):
    s = materialize(tmp_path)
    s["estimate"]["total"] = 50
    s["estimate"]["attempts_planned"] = 3
    assert has(lines(s, tmp_path), "F1", "GS-D7", "estimate.total")
    s["estimate"].update({"attempts_planned": 5, "total": 125})
    assert has(lines(s, tmp_path), "F1", "GS-D7", "attempts_planned")


def test_provider_notes_dated_scoped_not_stale(tmp_path):
    s = materialize(tmp_path)
    s["provider_notes"][0]["as_of"] = "recently"
    assert has(lines(s, tmp_path), "F1", "GS-D8")
    s["provider_notes"][0]["as_of"] = "2026-05-01"
    assert has(lines(s, tmp_path), "F4", "GS-D8")
    s["provider_notes"][0]["as_of"] = "2026-11-20"
    s["provider_notes"][0]["scope"] = ""
    assert has(lines(s, tmp_path), "F1", "GS-D8")


def test_identities_and_real_person(tmp_path):
    s = materialize(tmp_path)
    s["references"][0]["real_person"] = "ID-actor-7"
    assert has(lines(s, tmp_path), "F1", "GS-D9")
    s["identities"] = ["ID-actor-7"]
    assert not any("GS-D9" in x for x in lines(s, tmp_path))


def test_high_risk_needs_failures_and_fallback(tmp_path):
    s = materialize(tmp_path)
    s["anticipated_failures"] = []
    del s["method"]["fallback"]
    out = lines(s, tmp_path)
    assert has(out, "F1", "GS-D10", "anticipated_failures") and has(out, "F4", "GS-D10", "method.fallback")


def test_camera_move_needs_motivation_and_timing(tmp_path):
    s = materialize(tmp_path)
    s["camera_behaviour"] = {"move": "dolly"}
    out = lines(s, tmp_path)
    assert sum(1 for x in out if "camera_behaviour" in x and x.startswith("F1")) == 2


def test_locked_with_findings(tmp_path):
    s = materialize(tmp_path)
    s["status"] = "locked"
    s["beats"][0]["mechanics"] = ""
    assert has(lines(s, tmp_path), "F1", "GS-D1", "status")


def test_usage_errors(tmp_path):
    assert subprocess.run([sys.executable, "-I", str(SCRIPT)], capture_output=True).returncode == 2
    f = tmp_path / "x.json"
    f.write_text('{"schema": "fcc.continuity_ledger@1"}', encoding="utf-8")
    assert subprocess.run([sys.executable, "-I", str(SCRIPT), str(f)], capture_output=True).returncode == 2
