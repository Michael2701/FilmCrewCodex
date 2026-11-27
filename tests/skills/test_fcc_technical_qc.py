"""Tests for src/skills/fcc-technical-qc/scripts/check_qc.py (stdlib + pytest, no network)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/skills/fcc-technical-qc"
SCRIPT = SKILL / "scripts/check_qc.py"
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(SKILL / "scripts"))

import check_qc  # noqa: E402
from fcclib import schema as fcc_schema  # noqa: E402

SCHEMA = json.loads((ROOT / "runtime/schemas/qc_report.schema.json").read_text(encoding="utf-8"))


def spec(*lines: dict) -> dict:
    return {"spec": {"id": "DS-T", "version": "1", "source": "test"}, "lines": list(lines)}


def meas(**m) -> dict:
    return {"date": "2026-11-25", "asset": {"id": "A1", "sha256": "0" * 64},
            "measured_by": [{"capability": "qc.technical", "tool": "meter"}], "measurements": m}


LOUD = {"id": "L1", "check_id": "TQC-A1", "metric": "audio.loudness", "op": "range", "target": -23.0,
        "tolerance": 0.2, "unit": "LUFS", "method": "BS.1770-5 programme", "source": "S-P3-tqc-01", "origin": "sound"}
TP = {"id": "L2", "check_id": "TQC-A2", "metric": "audio.tp", "op": "le", "value": -1, "unit": "dBTP",
      "source": "S-P3-tqc-01", "origin": "sound"}
FPS = {"id": "L3", "check_id": "TQC-V1", "metric": "video.fps", "op": "eq", "value": "24000/1001", "unit": "fps",
       "source": "spec"}


def run(s: dict, m: dict) -> dict:
    r = check_qc.check(s, m)
    assert fcc_schema.validate(r, SCHEMA) == [], fcc_schema.validate(r, SCHEMA)
    return r


def test_pass_within_tolerance():
    r = run(spec(LOUD, TP), meas(**{"audio.loudness": {"value": -23.1, "unit": "LUFS", "method": "BS.1770-5 programme"},
                                    "audio.tp": {"value": -1.4, "unit": "dBTP"}}))
    assert r["verdict"] == "PASS"
    assert all(x["result"] == "PASS" for x in r["lines"])


def test_loudness_outside_tolerance_fails_with_route():
    r = run(spec(LOUD), meas(**{"audio.loudness": {"value": -23.3, "unit": "LUFS", "method": "BS.1770-5 programme"}}))
    assert r["verdict"] == "FAIL"
    f = r["lines"][0]["finding"]
    assert f.startswith("F1 |") and "TQC-A1 L1" in f and "origin=sound" in f
    assert r["routing"][0]["origin"] == "sound"


def test_missing_measurement_is_unknown_not_pass():
    r = run(spec(LOUD, TP), meas(**{"audio.tp": {"value": -2.0, "unit": "dBTP"}}))
    assert r["verdict"] == "UNKNOWN"
    assert r["lines"][0]["result"] == "UNKNOWN" and "not measured" in r["lines"][0]["finding"]


def test_method_mismatch_is_unknown():
    r = run(spec(LOUD), meas(**{"audio.loudness": {"value": -23.0, "unit": "LUFS", "method": "BS.1770-1 dialogue-gated"}}))
    assert r["lines"][0]["result"] == "UNKNOWN" and "method mismatch" in r["lines"][0]["finding"]


def test_unit_mismatch_is_unknown():
    r = run(spec(TP), meas(**{"audio.tp": {"value": -1.5, "unit": "dBFS"}}))
    assert r["verdict"] == "UNKNOWN"


def test_note_severity_does_not_fail_verdict():
    note = dict(TP, id="L2n", value=-2, severity="note")
    r = run(spec(TP, note), meas(**{"audio.tp": {"value": -1.6, "unit": "dBTP"}}))
    assert r["verdict"] == "PASS"
    assert any(x["finding"] and x["finding"].startswith("NOTE |") for x in r["lines"])


def test_frame_rate_exact_rational():
    assert run(spec(FPS), meas(**{"video.fps": {"value": "24000/1001", "unit": "fps"}}))["verdict"] == "PASS"
    assert run(spec(FPS), meas(**{"video.fps": {"value": 24, "unit": "fps"}}))["verdict"] == "FAIL"
    r = run(spec(FPS), meas(**{"video.fps": {"value": 23.976, "unit": "fps"}}))
    assert r["verdict"] == "UNKNOWN" and "exact rational" in r["lines"][0]["finding"]


def test_per_item_values_report_each_failure():
    cps = {"id": "L8", "check_id": "TQC-C5", "metric": "captions.cps", "op": "le", "value": 20, "unit": "cps",
           "source": "S-GAP-16"}
    r = run(spec(cps), meas(**{"captions.cps": {"unit": "cps", "values": [
        {"value": 18, "location": "e1"}, {"value": 21, "location": "e2"}, {"value": 25, "location": "e3"}]}}))
    fails = [x for x in r["lines"] if x["result"] == "FAIL"]
    assert [x["location"] for x in fails] == ["e2", "e3"]


def test_in_and_between_ops():
    tag = {"id": "L10", "check_id": "TQC-V3", "metric": "video.primaries", "op": "in", "value": ["bt709"],
           "unit": "tag", "source": "S-PR2-42"}
    lra = {"id": "L11", "check_id": "TQC-A3", "metric": "audio.lra", "op": "between", "min": 4, "max": 18,
           "unit": "LU", "source": "S-GAP-06"}
    r = run(spec(tag, lra), meas(**{"video.primaries": {"value": "bt2020", "unit": "tag"},
                                    "audio.lra": {"value": 12, "unit": "LU"}}))
    assert [x["result"] for x in r["lines"]] == ["FAIL", "PASS"]


def test_empty_spec_is_unknown():
    assert run(spec(), meas())["verdict"] == "UNKNOWN"


def test_cli_exit_codes_and_disclaimer(tmp_path: Path):
    sp, mp = tmp_path / "s.json", tmp_path / "m.json"
    sp.write_text(json.dumps(spec(TP)), encoding="utf-8")
    mp.write_text(json.dumps(meas(**{"audio.tp": {"value": -0.5, "unit": "dBTP"}})), encoding="utf-8")
    p = subprocess.run([sys.executable, "-I", str(SCRIPT), str(sp), str(mp)], capture_output=True, text=True)
    assert p.returncode == 1 and "does not prove" in p.stdout and "VERDICT: FAIL" in p.stdout
    mp.write_text(json.dumps(meas(**{"audio.tp": {"value": -1.5, "unit": "dBTP"}})), encoding="utf-8")
    p = subprocess.run([sys.executable, "-I", str(SCRIPT), str(sp), str(mp)], capture_output=True, text=True)
    assert p.returncode == 0
    p = subprocess.run([sys.executable, "-I", str(SCRIPT), str(sp)], capture_output=True, text=True)
    assert p.returncode == 2
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps(spec({"id": "X", "op": "approx"})), encoding="utf-8")
    p = subprocess.run([sys.executable, "-I", str(SCRIPT), str(bad), str(mp)], capture_output=True, text=True)
    assert p.returncode == 2


def test_templates_round_trip():
    s = json.loads((SKILL / "assets/templates/spec_lines.json").read_text(encoding="utf-8"))
    m = json.loads((SKILL / "assets/templates/measurements.json").read_text(encoding="utf-8"))
    r = run(s, m)
    assert r["verdict"] == "FAIL"
    assert "file identity: asset sha256 UNKNOWN" in r["not_proven"]


def test_inputs_not_modified(tmp_path: Path):
    sp, mp = tmp_path / "s.json", tmp_path / "m.json"
    sp.write_text(json.dumps(spec(TP)), encoding="utf-8")
    mp.write_text(json.dumps(meas(**{"audio.tp": {"value": -3, "unit": "dBTP"}})), encoding="utf-8")
    before = (sp.read_bytes(), mp.read_bytes())
    subprocess.run([sys.executable, "-I", str(SCRIPT), str(sp), str(mp), "--json"], capture_output=True, text=True)
    assert (sp.read_bytes(), mp.read_bytes()) == before
