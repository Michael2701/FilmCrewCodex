"""Tests for fcc-casting-identity/scripts/check_identity_scale.py (stdlib + pytest, no network)."""

from __future__ import annotations

import copy
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "src/skills/fcc-casting-identity/scripts/check_identity_scale.py"
SCHEMA = ROOT / "runtime/schemas/identity_spec.schema.json"

_spec = importlib.util.spec_from_file_location("check_identity_scale", SCRIPT)
cis = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cis)  # type: ignore[union-attr]


def adult(cid: str, h: float, **kw) -> dict:
    c = {
        "id": cid, "name": cid, "age": {"years": 35, "life_stage": "adult"}, "stature_m": h,
        "proportions": {"basis": "adult", "source": "S-P3-casting-01", "eye_offset_m": 0.11,
                        "sitting_height_ratio": 0.53, "landmarks_ratio": {"waist": 0.62, "chest": 0.72}},
        "pose_heights": {"standing": {}, "seated": {"seat_height_m": 0.45}},
        "invariants": [{"id": f"INV-{cid}", "feature": "face", "description": "x", "check": "J"}],
        "allowed_variation": [{"feature": "wardrobe", "range": "per look sheet"}],
        "likeness": {"kind": "synthetic", "identities": [], "hand_off": "fcc-provenance-consent"},
        "casting": {"status": "open"},
    }
    c.update(kw)
    return c


def child(cid: str, h: float, **kw) -> dict:
    c = adult(cid, h)
    c["age"] = {"years": 6, "life_stage": "child"}
    c["proportions"] = {"basis": "age-specific", "source": "measured", "eye_offset_m": 0.10,
                        "sitting_height_ratio": 0.56, "landmarks_ratio": {"waist": 0.6}}
    c.update(kw)
    return c


def spec(*chars, relations=None, **kw) -> dict:
    s = {"schema": "fcc.identity_spec@1", "spec_id": "IDS-T", "project_id": "t", "version": 1, "status": "draft",
         "units": {"length": "metres", "angle": "degrees"}, "characters": list(chars), "relations": relations or []}
    s.update(kw)
    return s


def run(s: dict) -> cis.Checker:
    ch = cis.Checker(s)
    ch.run()
    return ch


def blocking(ch: cis.Checker) -> list[str]:
    return [f for f in ch.findings if f[:2] in ("F1", "F2", "F3")]


def test_clean_spec_passes():
    ch = run(spec(adult("CH-A", 1.70), child("CH-B", 1.15)))
    assert blocking(ch) == []


@pytest.mark.parametrize("h,seat", [(1.03, 0.45), (1.15, 0.30), (1.52, 0.45), (1.65, 0.45), (1.84, 0.48)])
def test_seated_height_regression_for_different_statures(h, seat):
    """RM-H2: seated head top = seat + ratio × stature, never a fixed fraction of standing height."""
    c = adult("CH-X", h) if h > 1.4 else child("CH-X", h)
    c["pose_heights"]["seated"]["seat_height_m"] = seat
    ch = run(spec(c))
    d = ch.derived["CH-X"]["seated"]
    ratio = c["proportions"]["sitting_height_ratio"]
    assert d["head_top_m"] == pytest.approx(seat + ratio * h)
    assert d["eye_m"] == pytest.approx(seat + ratio * h - c["proportions"]["eye_offset_m"])
    assert d["head_top_m"] < h  # seated is lower than standing
    # the old fixed-fraction rule (0.72 × H) would differ by more than tolerance for a child at an adult chair
    if h < 1.2:
        assert abs(0.72 * h - d["head_top_m"]) > 0.02


def test_hand_written_pose_height_mismatch_is_f1():
    c = adult("CH-A", 1.65)
    c["pose_heights"]["seated"]["head_top_m"] = 0.72 * 1.65  # the retired fixed-fraction rule
    ch = run(spec(c))
    assert any("CH-A.pose_heights.seated.head_top_m" in f and f.startswith("F1") for f in ch.findings)


def test_child_with_adult_proportions_is_f1():
    c = child("CH-K", 1.03)
    c["proportions"]["basis"] = "adult"
    ch = run(spec(c))
    assert any("CI-D3" in f and f.startswith("F1") for f in ch.findings)


def test_child_adult_eye_offset_is_advisory():
    c = child("CH-K", 1.20)
    c["proportions"]["eye_offset_m"] = 0.078  # 0.065 of stature: adult-like
    ch = run(spec(c))
    assert any(f.startswith("F4") and "eye_offset" in f for f in ch.findings)
    assert blocking(ch) == []


def test_missing_stature_blocks():
    c = adult("CH-A", 1.7)
    c["stature_m"] = None
    ch = run(spec(c))
    assert any("CI-D1" in f for f in blocking(ch))


def test_stature_in_centimetres_is_caught():
    ch = run(spec(adult("CH-A", 165)))
    assert any("unit error" in f for f in ch.findings)


def test_relation_wording_is_computed_and_mismatch_flagged():
    """RM-H5: 'head at her waist' vs computed numbers."""
    rel = {"id": "REL-1", "subject": "CH-B", "subject_point": "head_top", "subject_pose": "standing",
           "reference": "CH-A", "reference_point": "waist", "reference_pose": "standing", "stated": "at", "tolerance_m": 0.05}
    ok = run(spec(adult("CH-A", 1.65), child("CH-B", 1.03), relations=[rel]))
    # 1.03 vs 0.62*1.65 = 1.023 -> at
    assert blocking(ok) == [] and "is at" in ok.relations_out[0]
    bad = run(spec(adult("CH-A", 1.65), child("CH-B", 1.25), relations=[rel]))
    assert any("REL-1" in f and "CI-D4" in f for f in blocking(bad))


def test_relation_against_furniture():
    rel = {"id": "REL-2", "subject": "CH-B", "subject_point": "eye", "subject_pose": "seated", "reference": "table",
           "reference_point": "surface", "reference_pose": "fixed", "reference_height_m": 0.75, "stated": "below"}
    c = child("CH-B", 1.03)
    c["pose_heights"]["seated"]["seat_height_m"] = 0.45  # adult chair: eyes 0.45+0.5768-0.10 = 0.927 > 0.75
    ch = run(spec(c, relations=[rel]))
    assert any("REL-2" in f for f in blocking(ch))


def test_uncomputable_relation_is_not_pass():
    rel = {"id": "REL-3", "subject": "CH-B", "subject_point": "head_top", "subject_pose": "standing",
           "reference": "CH-A", "reference_point": "shoulder", "reference_pose": "standing", "stated": "at"}
    ch = run(spec(adult("CH-A", 1.7), child("CH-B", 1.2), relations=[rel]))
    assert any("UNKNOWN is not PASS" in f for f in ch.findings)


def test_invariant_and_variation_conflict():
    c = adult("CH-A", 1.7)
    c["allowed_variation"].append({"feature": "face", "range": "any"})
    ch = run(spec(c))
    assert any("CI-D5" in f for f in blocking(ch))


def test_change_to_invariant_needs_decision():
    c = adult("CH-A", 1.7, intended_changes=[{"feature": "face", "from": "a", "to": "b", "at": "D3"}])
    ch = run(spec(c))
    assert any(f.startswith("F2") and "reserved" in f for f in ch.findings)


def test_real_person_likeness_needs_consent_handoff():
    c = adult("CH-A", 1.7, likeness={"kind": "real-person", "identities": []})
    ch = run(spec(c))
    assert sum("CI-D6" in f for f in blocking(ch)) == 2


def test_agent_cannot_cast_or_approve():
    c = adult("CH-A", 1.7, casting={"status": "cast"})
    ch = run(spec(c, status="approved"))
    assert any("CI-D7" in f and "cast" in f for f in ch.findings)
    assert any("spec.status" in f for f in ch.findings)


def test_stylised_needs_decision():
    c = adult("CH-A", 1.7)
    c["proportions"]["basis"] = "stylised"
    ch = run(spec(c))
    assert any(f.startswith("F3") for f in ch.findings)


def test_cli_template_passes_and_exit_codes(tmp_path):
    tpl = ROOT / "src/skills/fcc-casting-identity/assets/templates/identity_spec.yaml"
    pytest.importorskip("yaml")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(tpl), "--table"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout
    assert "does not prove" in r.stdout and "CH-SON | seated" in r.stdout
    bad = spec(child("CH-K", 1.03))
    bad["characters"][0]["proportions"]["basis"] = "adult"
    p = tmp_path / "s.json"
    p.write_text(json.dumps(bad))
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(p)], capture_output=True, text=True)
    assert r.returncode == 1 and "F1 |" in r.stdout
    r = subprocess.run([sys.executable, "-I", str(SCRIPT)], capture_output=True, text=True)
    assert r.returncode == 2


def test_template_validates_against_schema():
    pytest.importorskip("yaml")
    sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as fs  # noqa: E402
    import yaml  # noqa: E402
    data = yaml.safe_load((ROOT / "src/skills/fcc-casting-identity/assets/templates/identity_spec.yaml").read_text())
    assert fs.validate(data, json.loads(SCHEMA.read_text())) == []
    broken = copy.deepcopy(data)
    broken["characters"][0].pop("invariants")
    assert fs.validate(broken, json.loads(SCHEMA.read_text()))
