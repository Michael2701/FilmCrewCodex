"""Tests for src/skills/fcc-music/scripts/check_spotting.py (stdlib + pytest; no network)."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/skills/fcc-music"
SCRIPT = SKILL / "scripts/check_spotting.py"
TEMPLATE = SKILL / "assets/templates/spotting-notes.yaml"
SCHEMA = ROOT / "runtime/schemas/spotting_notes.schema.json"

BASE = {
    "schema": "fcc.spotting_notes@1",
    "reel": "R1",
    "version": 1,
    "picture": {"version": "cut-v2", "edl_ref": "edit/R1_cut_v2.edl"},
    "themes": [{"id": "TH-sea", "owner": "LOC-harbour", "idea": "the pull of the water"}],
    "cues": [
        {"id": "1M1",
         "in": {"unit": "SC-02/S03", "at_s": 0.8, "motivation": "she sees the boat is gone"},
         "out": {"unit": "SC-02/S05", "at_s": 2.0, "motivation": "door slam; sound-led exit"},
         "function": "support", "diegesis": "score", "theme": "TH-sea", "dialogue_under": [],
         "route": "composer", "rights": {"status": "commissioned", "record": None}, "status": "spotted"},
        {"id": "1M2",
         "in": {"unit": "SC-03/S01", "at_s": 0.0, "motivation": "silence spotted over the argument"},
         "out": {"unit": "SC-03/S04", "at_s": 1.5, "motivation": "he leaves; the room tone returns"},
         "function": "silence", "diegesis": "score", "dialogue_under": ["SC-03/L01", "SC-03/L02"],
         "rights": {"status": "not_applicable"}, "status": "spotted"},
    ],
}


def run(tmp_path: Path, notes: dict, *extra: str) -> tuple[int, str]:
    p = tmp_path / "notes.json"
    p.write_text(json.dumps(notes), encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(p), *extra], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def cue(notes: dict, i: int = 0) -> dict:
    return notes["cues"][i]


def test_clean_notes_pass(tmp_path):
    code, out = run(tmp_path, BASE)
    assert code == 0, out
    assert "does not prove" in out


def test_placeholder_or_missing_motivation_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    cue(s)["out"]["motivation"] = "-"
    code, out = run(tmp_path, s)
    assert code == 1 and "out motivation" in out and "CK-39.D1" in out and out.startswith("F1")
    del cue(s)["in"]
    code, out = run(tmp_path, s)
    assert code == 1 and "1M1 in |" in out


def test_clip_boundary_motivation_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    cue(s)["in"]["motivation"] = "start of the clip"
    code, out = run(tmp_path, s)
    assert code == 1 and "clip boundary" in out


def test_out_before_in_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    cue(s)["out"] = {"unit": "SC-02/S03", "at_s": 0.5, "motivation": "door slam"}
    code, out = run(tmp_path, s)
    assert code == 1 and "in before out" in out


def test_missing_function_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    del cue(s)["function"]
    code, out = run(tmp_path, s)
    assert code == 1 and "function" in out


def test_rights_status_missing_and_final_uncleared(tmp_path):
    s = copy.deepcopy(BASE)
    cue(s)["rights"] = {}
    code, out = run(tmp_path, s)
    assert code == 1 and "rights.status" in out
    s = copy.deepcopy(BASE)
    cue(s)["status"] = "final"
    code, out = run(tmp_path, s)
    assert code == 1 and "no uncleared cue is final" in out
    cue(s)["rights"] = {"status": "cleared", "record": "PRV-12"}
    code, out = run(tmp_path, s)
    assert code == 0, out


def test_generated_music_never_not_applicable(tmp_path):
    s = copy.deepcopy(BASE)
    cue(s)["route"] = "generated"
    cue(s)["rights"] = {"status": "not_applicable"}
    code, out = run(tmp_path, s)
    assert code == 1 and "generated marked not_applicable" in out


def test_picture_binding_missing_and_stale(tmp_path):
    s = copy.deepcopy(BASE)
    del s["picture"]
    code, out = run(tmp_path, s)
    assert code == 1 and "no picture version" in out
    code, out = run(tmp_path, BASE, "--picture", "cut-v3")
    assert code == 1 and "stale" in out and "RM-S4" in out
    code, out = run(tmp_path, BASE, "--picture", "cut-v2")
    assert code == 0, out


def test_cue_level_picture_override(tmp_path):
    s = copy.deepcopy(BASE)
    cue(s)["picture"] = {"version": "cut-v3", "edl_ref": "edit/R1_cut_v3.edl"}
    code, out = run(tmp_path, s, "--picture", "cut-v3")
    assert code == 1 and "1M2 picture" in out and "1M1 picture" not in out


def test_dialogue_under_flagged_for_masking_handoff(tmp_path):
    s = copy.deepcopy(BASE)
    cue(s)["dialogue_under"] = ["SC-02/L04"]
    code, out = run(tmp_path, s)
    assert code == 0, out                                   # advisory, not blocking
    assert "F4 |" in out and "CK-39.D2" in out and "masking hand-off to fcc-sound" in out
    cue(s)["masking_handoff"] = {"to": "fcc-sound", "ref": "CS-02 v1"}
    code, out = run(tmp_path, s)
    assert "F4 |" not in out and "R1/1M1: SC-02/L04" in out


def test_silence_with_dialogue_is_not_a_masking_risk(tmp_path):
    code, out = run(tmp_path, BASE)
    assert "1M2" not in out


def test_unknown_theme_and_duplicate_id(tmp_path):
    s = copy.deepcopy(BASE)
    cue(s)["theme"] = "TH-missing"
    cue(s, 1)["id"] = "1M1"
    code, out = run(tmp_path, s)
    assert code == 1 and "TH-missing" in out and "duplicate id" in out


def test_usage_errors(tmp_path):
    r = subprocess.run([sys.executable, "-I", str(SCRIPT)], capture_output=True, text=True)
    assert r.returncode == 2
    bad = tmp_path / "bad.json"
    bad.write_text("{not json", encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(bad)], capture_output=True, text=True)
    assert r.returncode == 2
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(bad), "--picture"], capture_output=True, text=True)
    assert r.returncode == 2


def test_input_is_not_modified(tmp_path):
    p = tmp_path / "notes.json"
    p.write_text(json.dumps(BASE), encoding="utf-8")
    before = p.read_bytes()
    subprocess.run([sys.executable, "-I", str(SCRIPT), str(p)], capture_output=True, text=True)
    assert p.read_bytes() == before


def test_template_valid_against_schema_and_checker():
    yaml = pytest.importorskip("yaml")
    sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as fschema  # type: ignore

    sch = json.loads(SCHEMA.read_text(encoding="utf-8"))
    assert fschema.validate(yaml.safe_load(TEMPLATE.read_text(encoding="utf-8")), sch) == []
    assert fschema.validate(BASE, sch) == []
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(TEMPLATE)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_schema_rejects_unmotivated_point():
    sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as fschema  # type: ignore

    sch = json.loads(SCHEMA.read_text(encoding="utf-8"))
    s = copy.deepcopy(BASE)
    del cue(s)["out"]["motivation"]
    assert fschema.validate(s, sch)
