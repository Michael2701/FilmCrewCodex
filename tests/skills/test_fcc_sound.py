"""Tests for src/skills/fcc-sound/scripts/check_cue_coverage.py (stdlib + pytest, no network)."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/skills/fcc-sound"
SCRIPT = SKILL / "scripts/check_cue_coverage.py"
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(SKILL / "scripts"))

import check_cue_coverage as ccc  # noqa: E402
from fcclib import schema as fcc_schema  # noqa: E402

SCHEMA = json.loads((ROOT / "runtime/schemas/cue_sheet.schema.json").read_text(encoding="utf-8"))

BLOCKING = {
    "schema": "fcc.blocking@1", "id": "BL-1", "unit": "SC-07/S01",
    "interactions": [{"id": "I-01", "character": "CH-A", "t_s": 6.0, "kind": "place", "object": "PR-keys"}],
    "door_states": [{"door": "DOOR-1", "keys": [{"t_s": 0.0, "open_deg": 0}, {"t_s": 1.2, "open_deg": 80}]}],
    "tracks": [{"character": "CH-A", "keys": [{"t_s": 0.0, "pose": "standing", "position_m": [0, 0]},
                                              {"t_s": 1.5, "pose": "standing", "position_m": [1.0, 0]}]}],
}
PERF = {
    "schema": "fcc.performance_spec@1", "scene": "SC-07",
    "targets": [{"id": "TGT-radio", "kind": "sound_source", "description": "radio next door"}],
    "beats": [{"id": "B1", "shot_refs": ["SC-07/S01"], "performances": [
        {"character": "CH-A", "stimulus": {"source": "sound:OS-radio-01", "at_s": 3.0},
         "interactions": [{"object": "PR-cup", "hand": "right", "action": "grasp", "from_s": 3.5}]}]}],
}


def sheet() -> dict:
    return {
        "schema": "fcc.cue_sheet@1", "scene": "SC-07", "version": 1,
        "units": {"time": "seconds", "time_origin": "unit_start"},
        "picture": {"version": "anim-1", "picks": {"SC-07/S01": "P1", "SC-07/S02": "P2"}},
        "sources": {"blocking": "BL-1@1"},
        "ambience": [{"id": "AMB-1", "space": "SET-flat", "time": "night", "units": ["SC-07/S01", "SC-07/S02"]}],
        "cues": [
            {"id": "FX-door", "unit": "SC-07/S01", "at_s": 1.2, "dur_s": 0.8, "source": "DOOR-1", "on_screen": True,
             "perspective": {"distance": "medium"}, "covers": ["door:DOOR-1@1.2"], "pick": "P1"},
            {"id": "FOL-steps", "unit": "SC-07/S01", "at_s": 0.0, "dur_s": 1.5, "source": "CH-A", "on_screen": True,
             "perspective": {"distance": "medium"}, "covers": ["move:CH-A@0.0"], "pick": "P1"},
            {"id": "OS-radio-01", "unit": "SC-07/S01", "at_s": 3.0, "dur_s": 2.0, "source": "offscreen:TGT-radio",
             "on_screen": False, "perspective": {"distance": "far", "position": "WALL-east"}, "pick": "P1"},
            {"id": "FOL-cup", "unit": "SC-07/S01", "at_s": 3.5, "dur_s": 0.5, "source": "PR-cup", "on_screen": True,
             "perspective": {"distance": "close"}, "covers": ["perf:B1/CH-A/1"], "pick": "P1"},
        ],
        "silent": [{"unit": "SC-07/S01", "at_s": 6.0, "reason": "keys placed on a cloth: near-silent, under door tail",
                    "covers": ["blocking:I-01"]}],
    }


def run(s: dict, sources=(BLOCKING, PERF), edl=None, tol=0.5):
    r = ccc.check(s, [(f"src{i}", d) for i, d in enumerate(sources)], edl, tol)
    return r, [line for _, line in r.lines]


def test_template_and_fixture_validate():
    import yaml  # noqa: F401  (template is YAML)
    tpl = (SKILL / "assets/templates/cue_sheet.yaml")
    doc = ccc.load(tpl)
    assert fcc_schema.validate(doc, SCHEMA) == []
    assert fcc_schema.validate(sheet(), SCHEMA) == []


def test_complete_sheet_passes():
    r, lines = run(sheet())
    assert r.blocking() == 0, lines


def test_missing_action_cue_is_f1():
    s = sheet()
    s["silent"] = []
    r, lines = run(s)
    assert any(l.startswith("F1 | blocking:I-01") and "CK-38.D2" in l for l in lines), lines
    assert r.blocking() >= 1


def test_time_match_is_f4_not_blocking():
    s = sheet()
    s["cues"][3]["covers"] = []  # FOL-cup at 3.5 still matches perf interaction at 3.5 by time
    r, lines = run(s)
    assert any(l.startswith("F4 | perf:B1/CH-A/1") for l in lines)
    assert r.blocking() == 0


def test_offscreen_source_without_cue():
    s = sheet()
    del s["cues"][2]
    r, lines = run(s)
    assert any("F1 | offscreen:TGT-radio" in l for l in lines)
    assert any("CS-D6" in l and "OS-radio-01" in l for l in lines)  # stimulus refers to the removed cue


def test_stale_pick_after_picture_change():
    r, lines = run(sheet(), edl={"version": "cut-2", "picks": {"SC-07/S01": "P1b", "SC-07/S02": "P2"}})
    assert any("F1 | picture SC-07/S01" in l and "RM-S4" in l for l in lines)
    s = sheet()
    s["cues"][0]["pick"] = "P0"
    r, lines = run(s)
    assert any("F1 | cue FX-door" in l and "stale" in l for l in lines)


def test_missing_ambience_and_jump():
    s = sheet()
    s["ambience"] = [{"id": "AMB-1", "space": "SET-flat", "time": "night", "units": ["SC-07/S01"]},
                     {"id": "AMB-2", "space": "SET-flat", "time": "night", "units": ["SC-07/S02"]}]
    r, lines = run(s)
    assert any(l.startswith("F4 | cut SC-07/S01->SC-07/S02") for l in lines)
    s["ambience"] = s["ambience"][:1]
    r, lines = run(s)
    assert any(l.startswith("F1 | ambience SC-07/S02") for l in lines)


def test_empty_silent_reason_and_offscreen_position():
    s = sheet()
    s["silent"][0]["reason"] = "n/a"
    s["cues"][2]["perspective"] = {"distance": "far"}
    r, lines = run(s)
    assert any("CS-D5" in l and l.startswith("F1 | silent") for l in lines)
    assert any(l.startswith("F4 | cue OS-radio-01") for l in lines)


def test_missing_picture_binding_and_duplicate_ids():
    s = copy.deepcopy(sheet())
    s["picture"] = {}
    s["cues"][1]["id"] = "FX-door"
    r, lines = run(s)
    assert any("CS-D3" in l and "cue_sheet.picture" in l for l in lines)
    assert any("duplicate id" in l for l in lines)


def test_cli_exit_codes_and_list(tmp_path):
    p_sheet, p_bl, p_pf = tmp_path / "s.json", tmp_path / "b.json", tmp_path / "p.json"
    p_bl.write_text(json.dumps(BLOCKING))
    p_pf.write_text(json.dumps(PERF))
    p_sheet.write_text(json.dumps(sheet()))
    ok = subprocess.run([sys.executable, "-I", str(SCRIPT), str(p_sheet), str(p_bl), str(p_pf)], capture_output=True, text=True)
    assert ok.returncode == 0, ok.stdout
    assert "Not proven" in ok.stdout
    bad = sheet()
    bad["silent"] = []
    p_sheet.write_text(json.dumps(bad))
    fail = subprocess.run([sys.executable, "-I", str(SCRIPT), str(p_sheet), str(p_bl)], capture_output=True, text=True)
    assert fail.returncode == 1
    lst = subprocess.run([sys.executable, "-I", str(SCRIPT), "--list", str(p_sheet), str(p_bl)], capture_output=True, text=True)
    assert lst.returncode == 0 and "door:DOOR-1@1.2" in lst.stdout and "move:CH-A@0.0" in lst.stdout
    usage = subprocess.run([sys.executable, "-I", str(SCRIPT), str(p_sheet)], capture_output=True, text=True)
    assert usage.returncode == 2
