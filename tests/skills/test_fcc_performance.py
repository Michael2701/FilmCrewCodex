"""Tests for src/skills/fcc-performance/scripts/check_performance_spec.py (stdlib + pytest; no network)."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/skills/fcc-performance"
SCRIPT = SKILL / "scripts/check_performance_spec.py"
TEMPLATE = SKILL / "assets/templates/performance-spec.yaml"
SCHEMA = ROOT / "runtime/schemas/performance_spec.schema.json"

BASE = {
    "schema": "fcc.performance_spec@1",
    "scene": "SC-90",
    "version": 1,
    "units": {"time": "seconds", "time_origin": "beat_start"},
    "register": {"tone": "grounded comedy", "source": "STY-9 (2026-11-01)"},
    "characters": [{"id": "CH-NELL"}, {"id": "CH-BO"}],
    "targets": [{"id": "OBJ-KEY", "kind": "prop"}, {"id": "OBJ-CUP", "kind": "prop"}],
    "beats": [
        {
            "id": "B1", "duration_s": 4.0, "timing_source": "animatic",
            "performances": [{
                "character": "CH-NELL",
                "intention": "to get the key back without him noticing",
                "stimulus": {"source": "CH-BO", "description": "he pockets the key", "at_s": 0.5},
                "reaction": {"description": "her eyes follow his hand to the pocket, then return to his face",
                             "onset_s": 0.8},
                "gaze": [{"target": "CH-BO.hands", "from_s": 0.8, "to_s": 1.6},
                         {"target": "CH-BO.eyes", "from_s": 1.6, "to_s": 4.0}],
                "mechanics": {"face": "mouth closed, eyelids lowered slightly",
                              "body": "weight shifts onto the front foot",
                              "hands": "right fingers tap the counter twice"},
                "continuity_in": {"posture": "standing at the counter", "energy": "low"},
                "continuity_out": {"posture": "standing at the counter", "energy": "medium"},
            }],
        },
        {
            "id": "B2", "duration_s": 3.0, "timing_source": "estimate",
            "performances": [{
                "character": "CH-NELL",
                "intention": "to distract him",
                "stimulus": {"source": "internal", "at_s": 0.0},
                "reaction": {"description": "she pushes the cup toward him", "onset_s": 0.2},
                "gaze": [{"target": "OBJ-CUP", "from_s": 0.0, "to_s": 1.0}],
                "mechanics": {"face": "brows raise once", "body": "leans in over the counter",
                              "hands": "left hand pushes the cup"},
                "interactions": [{"object": "OBJ-CUP", "hand": "left", "action": "push", "from_s": 0.2, "to_s": 1.0}],
                "continuity_in": {"posture": "standing at the counter", "energy": "medium"},
                "continuity_out": {"posture": "leaning on the counter", "energy": "medium"},
            }],
        },
    ],
}


def run(tmp_path: Path, spec: dict, *extra: str) -> tuple[int, str]:
    p = tmp_path / "spec.json"
    p.write_text(json.dumps(spec), encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(p), *extra], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def perf(spec: dict, beat: int = 0) -> dict:
    return spec["beats"][beat]["performances"][0]


def test_clean_spec_passes(tmp_path):
    code, out = run(tmp_path, BASE)
    assert code == 0, out
    assert "does not prove" in out


def test_adjective_only_mechanics_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s)["mechanics"]["face"] = "sad and worried"
    code, out = run(tmp_path, s)
    assert code == 1
    assert "mechanics.face" in out and "CK-31.D1" in out and out.startswith("F1")


def test_emotion_word_with_mechanics_is_advisory(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s)["mechanics"]["face"] = "sad; eyelids lower and the mouth closes"
    code, out = run(tmp_path, s)
    assert code == 0
    assert "F4 |" in out


def test_state_intention_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s)["intention"] = "to be angry"
    code, out = run(tmp_path, s)
    assert code == 1 and "intention" in out


def test_screen_relative_gaze_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s)["gaze"][0]["target"] = "off-screen left"
    code, out = run(tmp_path, s)
    assert code == 1 and "CK-18.D3" in out and "screen terms" in out


def test_gaze_target_not_in_scene_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s)["gaze"][0]["target"] = "OBJ-CLOCK"
    code, out = run(tmp_path, s)
    assert code == 1 and "present in the scene" in out


def test_lens_gaze_needs_declared_departure(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s)["gaze"][0]["target"] = "lens"
    code, _ = run(tmp_path, s)
    assert code == 1
    perf(s)["declared_departures"] = [{"check": "CK-18", "decision": "D-4 direct address (2026-11-02)"}]
    code, out = run(tmp_path, s)
    assert code == 0, out


def test_missing_gaze_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s)["gaze"] = []
    code, out = run(tmp_path, s)
    assert code == 1 and "gaze" in out


def test_reaction_before_stimulus_and_after_cut(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s)["reaction"]["onset_s"] = 0.2
    code, out = run(tmp_path, s)
    assert code == 1 and "after its trigger" in out
    perf(s)["stimulus"]["at_s"] = 0.0
    perf(s)["reaction"]["onset_s"] = 5.0
    code, out = run(tmp_path, s)
    assert code == 1 and "before the cut" in out


def test_unknown_stimulus_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s)["stimulus"]["source"] = "a noise"
    code, out = run(tmp_path, s)
    assert code == 1 and "stimulus" in out


def test_continuity_mismatch_and_declared_break(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s, 1)["continuity_in"]["posture"] = "sitting on the stool"
    code, out = run(tmp_path, s)
    assert code == 1 and "CK-24" in out
    perf(s, 1)["continuity_break"] = {"reason": "time cut", "decision": "D-7"}
    code, out = run(tmp_path, s)
    assert code == 0, out


def test_same_hand_two_objects_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s, 1)["interactions"].append({"object": "OBJ-KEY", "hand": "left", "action": "grasp",
                                       "from_s": 0.5, "to_s": 1.5})
    code, out = run(tmp_path, s)
    assert code == 1 and "left hand" in out


def test_emotion_classifier_field_flagged(tmp_path):
    s = copy.deepcopy(BASE)
    perf(s)["emotion_score_target"] = 0.9
    code, out = run(tmp_path, s)
    assert code == 1 and "CK-32" in out


def test_known_ledger_cross_check(tmp_path):
    led = tmp_path / "ledger.json"
    led.write_text(json.dumps({"entities": ["CH-NELL", "CH-BO", "OBJ-KEY"]}), encoding="utf-8")
    code, out = run(tmp_path, BASE, "--known", str(led))
    assert code == 1 and "OBJ-CUP" in out and "ledger" in out


def test_usage_errors(tmp_path):
    r = subprocess.run([sys.executable, "-I", str(SCRIPT)], capture_output=True, text=True)
    assert r.returncode == 2
    bad = tmp_path / "bad.json"
    bad.write_text("{not json", encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(bad)], capture_output=True, text=True)
    assert r.returncode == 2


def test_input_is_not_modified(tmp_path):
    p = tmp_path / "spec.json"
    p.write_text(json.dumps(BASE), encoding="utf-8")
    before = p.read_bytes()
    subprocess.run([sys.executable, "-I", str(SCRIPT), str(p)], capture_output=True, text=True)
    assert p.read_bytes() == before


def test_template_valid_against_schema_and_checker():
    yaml = pytest.importorskip("yaml")
    sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as fschema  # type: ignore

    data = yaml.safe_load(TEMPLATE.read_text(encoding="utf-8"))
    sch = json.loads(SCHEMA.read_text(encoding="utf-8"))
    assert fschema.validate(data, sch) == []
    assert fschema.validate(BASE, sch) == []
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(TEMPLATE)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


ACTION = {
    "kind": "fight",
    "performers": ["CH-NELL", "CH-BO"],
    "phases": [
        {"phase": "preparation", "by": "CH-BO", "t_start": 0.5, "t_end": 1.0, "mechanics": "weight drops onto the back foot"},
        {"phase": "action", "by": "CH-BO", "t_start": 1.0, "t_end": 1.3, "mechanics": "right cross toward her jaw"},
        {"phase": "reaction", "by": "CH-NELL", "t_start": 1.25, "t_end": 2.0, "mechanics": "head snaps away from the fist"},
    ],
    "contact": {"type": "cheat", "sell_angle_note": "camera behind CH-BO's right shoulder hides the gap"},
}


def with_action(**changes) -> dict:
    s = copy.deepcopy(BASE)
    act = copy.deepcopy(ACTION)
    act.update(changes)
    s["beats"][0]["action"] = act
    return s


def test_action_block_clean_passes_and_is_schema_valid(tmp_path):
    s = with_action()
    code, out = run(tmp_path, s)
    assert code == 0, out
    sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as fschema  # type: ignore

    assert fschema.validate(s, json.loads(SCHEMA.read_text(encoding="utf-8"))) == []


def test_action_phases_out_of_order_or_outside_beat(tmp_path):
    phases = copy.deepcopy(ACTION["phases"])
    phases[2]["t_start"], phases[2]["t_end"] = 0.2, 0.4      # reaction listed after, but starts before the action
    code, out = run(tmp_path, with_action(phases=phases))
    assert code == 1 and "phases in time order" in out
    phases = copy.deepcopy(ACTION["phases"])
    phases[2]["t_end"] = 6.0                                  # beat is 4.0 s
    code, out = run(tmp_path, with_action(phases=phases))
    assert code == 1 and "action inside the beat" in out


def test_reaction_without_cause_flagged(tmp_path):
    phases = [p for p in copy.deepcopy(ACTION["phases"]) if p["phase"] != "action"]
    code, out = run(tmp_path, with_action(phases=phases))
    assert code == 1 and "reaction follows its cause" in out


def test_contact_without_reaction_or_consequence_flagged(tmp_path):
    phases = [p for p in copy.deepcopy(ACTION["phases"]) if p["phase"] != "reaction"]
    code, out = run(tmp_path, with_action(phases=phases, contact={"type": "contact"}))
    assert code == 1 and "CK-33" in out and "no reaction or consequence" in out
    code, out = run(tmp_path, with_action(phases=phases, contact={"type": "non-contact"}))
    assert code == 0, out


def test_action_advisories_missing_preparation_and_sell_note(tmp_path):
    phases = [p for p in copy.deepcopy(ACTION["phases"]) if p["phase"] != "preparation"]
    code, out = run(tmp_path, with_action(phases=phases, contact={"type": "cheat"}))
    assert code == 0, out
    assert "anticipation" in out and "sell-angle" in out and "F4 |" in out


def test_action_unknown_performer_flagged(tmp_path):
    code, out = run(tmp_path, with_action(performers=["CH-NELL", "CH-ZED"]))
    assert code == 1 and "CH-ZED" in out
