"""Tests for src/skills/fcc-editing/scripts/check_coverage.py (stdlib + pytest, no network)."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/skills/fcc-editing"
SCRIPT = SKILL / "scripts/check_coverage.py"
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(SKILL / "scripts"))

import check_coverage  # noqa: E402
from fcclib import schema as fcc_schema  # noqa: E402

PLAN_SCHEMA = json.loads((ROOT / "runtime/schemas/coverage_plan.schema.json").read_text(encoding="utf-8"))
EDL_SCHEMA = json.loads((ROOT / "runtime/schemas/edl.schema.json").read_text(encoding="utf-8"))


def setup(sid, purpose="single", subject="CH-A", covers=(), reacts=(), handles=0.5, planned=4.0, source=None,
          risk="low", alternate=None, status="planned"):
    s = {"id": sid, "purpose": purpose, "size": "MCU", "subject": subject, "covers_lines": list(covers),
         "handles_s": handles, "planned_duration_s": planned, "risk": risk, "alternate": alternate, "status": status}
    if reacts:
        s["reacts_to"] = list(reacts)
    if source is not None:
        s["source_length_s"] = source
    return s


def plan(*beats, family="master_coverage", departures=None):
    p = {"schema": "fcc.coverage_plan@1", "scene": "SC-T", "version": 1, "status": "draft",
         "units": {"time": "seconds"}, "coverage_family": family,
         "defaults": {"min_handle_s": 0.5, "reaction_space_s": 1.0, "min_overlap_s": 0.5,
                      "alternates_required_for": ["high"]},
         "sources": [{"role": "screenplay", "path": "script.fountain"}], "beats": list(beats)}
    if departures is not None:
        p["declared_departures"] = departures
    assert fcc_schema.validate(p, PLAN_SCHEMA) == [], fcc_schema.validate(p, PLAN_SCHEMA)
    return p


def line(lid, speaker="CH-A", dur=2.0, src="recorded_take", off=False):
    ln = {"id": lid, "speaker": speaker, "duration_s": dur, "duration_source": src}
    if off:
        ln["off_screen"] = True
    return ln


def beat(bid, lines, setups, reaction=(), cuts=()):
    return {"id": bid, "lines": lines, "setups": setups, "reaction_needed": list(reaction),
            "cut_motivation": list(cuts)}


INSERT = setup("9I", purpose="insert", subject="PR-x", planned=1.5)


def good():
    return plan(beat("B1", [line("L01", dur=2.0)],
                     [setup("1A", purpose="master", subject="CH-A, CH-B", covers=["L01"], planned=3.5, source=4.5),
                      setup("1B", purpose="reaction", subject="CH-B", covers=["L01"], reacts=["L01"], planned=3.0),
                      INSERT],
                     reaction=["L01"], cuts=[{"from": "1A", "to": "1B", "motivation": "line"}]))


def classes(rep, check=None):
    return [i["class"] for i in rep.items if check is None or i["check"] == check]


def test_template_passes_and_validates():
    tpl = SKILL / "assets/templates/coverage_plan.yaml"
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(tpl)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "VERDICT: PASS" in r.stdout and "does not prove" in r.stdout


def test_good_plan_passes():
    rep = check_coverage.check(good())
    assert not rep.blocking(), [i["line"] for i in rep.items]


def test_uncovered_line_fails():
    p = good()
    p["beats"][0]["lines"].append(line("L02", speaker="CH-B"))
    rep = check_coverage.check(p)
    f = [i for i in rep.items if i["check"] == "CV-D1" and i["class"] == "F1"]
    assert f and "L02" in f[0]["line"] and "origin=editing" in f[0]["line"] and "fix=" in f[0]["line"]


def test_line_covered_only_by_rejected_setup_fails():
    p = good()
    p["beats"][0]["setups"][0]["status"] = "rejected"
    p["beats"][0]["setups"][1]["status"] = "dropped"
    rep = check_coverage.check(p)
    assert "F1" in classes(rep, "CV-D1")
    assert any("only unusable" in i["line"] for i in rep.items)


def test_missing_reaction_fails():
    p = good()
    del p["beats"][0]["setups"][1]["reacts_to"]
    rep = check_coverage.check(p)
    assert "F1" in classes(rep, "CV-D2")


def test_reaction_needed_true_means_all_lines():
    p = good()
    p["beats"][0]["lines"].append(line("L02"))
    p["beats"][0]["setups"][0]["covers_lines"].append("L02")
    p["beats"][0]["setups"][0]["planned_duration_s"] = 6.0
    p["beats"][0]["setups"][0]["source_length_s"] = 7.0
    p["beats"][0]["reaction_needed"] = True
    rep = check_coverage.check(p)
    assert any("L02" in i["line"] for i in rep.items if i["check"] == "CV-D2")


def test_handles_below_minimum_fail():
    p = good()
    p["beats"][0]["setups"][1]["handles_s"] = 0.2
    rep = check_coverage.check(p)
    assert "F1" in classes(rep, "CV-D3")


def test_handles_missing_is_unknown_not_pass():
    p = good()
    p["beats"][0]["setups"][1]["handles_s"] = None
    rep = check_coverage.check(p)
    assert "UNKNOWN" in classes(rep, "CV-D3") and rep.blocking()


def test_source_length_must_include_both_handles():
    p = good()
    p["beats"][0]["setups"][0]["source_length_s"] = 4.0  # planned 3.5 + 2 x 0.5 = 4.5
    rep = check_coverage.check(p)
    assert any("source length" in i["line"] for i in rep.items if i["class"] == "F1")


def test_duration_shorter_than_line_plus_reaction_space_fails():
    p = good()
    p["beats"][0]["setups"][0]["planned_duration_s"] = 2.5  # L01 2.0 + space 1.0 = 3.0
    p["beats"][0]["setups"][0]["source_length_s"] = 3.5
    rep = check_coverage.check(p)
    f = [i["line"] for i in rep.items if i["check"] == "CV-D4" and i["class"] == "F1"]
    assert f and "3 s" in f[0] and "never speed up" in f[0]


def test_beat_reaction_space_override():
    p = good()
    p["beats"][0]["reaction_space_s"] = 2.0  # 1B: 2.0 + 2.0 = 4.0 > 3.0
    rep = check_coverage.check(p)
    assert any(i["item"] == "1B" for i in rep.items if i["check"] == "CV-D4" and i["class"] == "F1")


def test_unknown_line_duration_is_unknown():
    p = good()
    p["beats"][0]["lines"][0]["duration_s"] = None
    p["beats"][0]["lines"][0]["duration_source"] = "UNKNOWN"
    rep = check_coverage.check(p)
    assert "UNKNOWN" in classes(rep, "CV-D4")


def test_estimated_duration_is_recommendation_only():
    p = good()
    p["beats"][0]["lines"][0]["duration_source"] = "estimate"
    rep = check_coverage.check(p)
    assert "F4" in classes(rep, "CV-D4") and not rep.blocking()


def test_high_risk_needs_alternate_covering_same_lines():
    p = good()
    p["beats"][0]["setups"][0]["risk"] = "high"
    rep = check_coverage.check(p)
    assert "F1" in classes(rep, "CV-D5")
    # an alternate that covers the line clears it
    p["beats"][0]["setups"].append(setup("1C", subject="CH-A", covers=["L01"], planned=3.5, source=4.5))
    p["beats"][0]["setups"][0]["alternate"] = "1C"
    rep = check_coverage.check(p)
    assert "F1" not in classes(rep, "CV-D5")


def test_alternate_must_exist():
    p = good()
    p["beats"][0]["setups"][0]["alternate"] = "ZZ"
    rep = check_coverage.check(p)
    assert any("alternate ZZ" in i["line"] for i in rep.items if i["check"] == "CV-D0")


def test_action_cut_needs_overlap():
    p = good()
    p["beats"][0]["cut_motivation"] = [{"from": "1A", "to": "1B", "motivation": "action"}]
    rep = check_coverage.check(p)
    assert "UNKNOWN" in classes(rep, "CV-D6")
    p["beats"][0]["cut_motivation"][0]["overlap_s"] = 0.2
    rep = check_coverage.check(p)
    assert "F1" in classes(rep, "CV-D6")


def test_no_insert_or_cutaway_is_recommendation_but_long_take_exempt():
    p = good()
    p["beats"][0]["setups"] = p["beats"][0]["setups"][:2]
    rep = check_coverage.check(p)
    assert "F4" in classes(rep, "CV-D7") and not rep.blocking()
    p["coverage_family"] = "long_take"
    rep = check_coverage.check(p)
    assert "F4" not in classes(rep, "CV-D7")


def test_declared_departure_turns_defect_into_info():
    p = good()
    del p["beats"][0]["setups"][1]["reacts_to"]
    p["declared_departures"] = [{"check": "CV-D2", "beats": ["B1"], "decision": "D-014 (2026-11-20) withhold"}]
    assert fcc_schema.validate(p, PLAN_SCHEMA) == []
    rep = check_coverage.check(p)
    assert "INFO" in classes(rep, "CV-D2") and not rep.blocking()


def test_unknown_reference_flagged():
    p = good()
    p["beats"][0]["setups"][1]["covers_lines"].append("L99")
    rep = check_coverage.check(p)
    assert any("L99" in i["line"] for i in rep.items if i["check"] == "CV-D0")


def test_cli_exit_codes_and_json(tmp_path):
    p = good()
    f = tmp_path / "plan.json"
    f.write_text(json.dumps(p), encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(f), "--json"], capture_output=True, text=True)
    assert r.returncode == 0 and json.loads(r.stdout)["verdict"] == "PASS"
    p["beats"][0]["setups"][1]["handles_s"] = 0.1
    f.write_text(json.dumps(p), encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(f)], capture_output=True, text=True)
    assert r.returncode == 1 and "VERDICT: FAIL" in r.stdout
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(f), "--min-handle", "0.05"], capture_output=True,
                       text=True)
    assert r.returncode == 0
    r = subprocess.run([sys.executable, "-I", str(SCRIPT)], capture_output=True, text=True)
    assert r.returncode == 2
    bad = tmp_path / "x.json"
    bad.write_text('{"schema": "other"}', encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(bad)], capture_output=True, text=True)
    assert r.returncode == 2


def test_input_not_modified(tmp_path):
    p = good()
    f = tmp_path / "plan.json"
    f.write_text(json.dumps(p), encoding="utf-8")
    before = f.read_bytes()
    subprocess.run([sys.executable, "-I", str(SCRIPT), str(f)], capture_output=True, text=True)
    assert f.read_bytes() == before


def test_edl_template_validates():
    import yaml  # noqa: PLC0415  (pyyaml available in the test environment)
    data = yaml.safe_load((SKILL / "assets/templates/edl.yaml").read_text(encoding="utf-8"))
    assert fcc_schema.validate(data, EDL_SCHEMA) == [], fcc_schema.validate(data, EDL_SCHEMA)
    bad = copy.deepcopy(data)
    bad["events"][0]["track"] = "video1"
    assert fcc_schema.validate(bad, EDL_SCHEMA)


def test_coverage_size_is_an_intended_size_verified_against_the_camera_later():
    """Blind review A-7: coverage now runs before the cameras (fcc-wf-scene-prep), so the coverage plan's `size` is an
    intended size that the camera spec verifies later, never one computed from a camera spec that does not exist yet."""
    def find(node):
        if isinstance(node, dict):
            if isinstance(node.get("size"), dict) and "description" in node["size"]:
                yield node["size"]["description"]
            for v in node.values():
                yield from find(v)
        elif isinstance(node, list):
            for v in node:
                yield from find(v)
    descs = list(find(PLAN_SCHEMA))
    assert descs and all("computed from the camera spec" not in d for d in descs)
    assert any("Intended" in d and "verified against the camera spec later" in d for d in descs)
