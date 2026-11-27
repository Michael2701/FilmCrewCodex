"""Tests for src/skills/fcc-production-design/scripts/check_environment_spec.py (stdlib + pytest)."""

from __future__ import annotations

import copy
import importlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "src/skills/fcc-production-design/scripts/check_environment_spec.py"
TEMPLATE = ROOT / "src/skills/fcc-production-design/assets/templates/environment_spec.yaml"

_spec = importlib.util.spec_from_file_location("check_environment_spec", SCRIPT)
ces = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ces)  # type: ignore[union-attr]

SRC = {"kind": "measured", "ref": "survey-1", "confirmed": True}

BASE = {
    "schema": "fcc.environment_spec@1",
    "set_id": "SET-TEST",
    "version": 1,
    "units": {"length": "m", "angle": "deg"},
    "axes": {"x": "east", "y": "north", "z": "up", "handedness": "right", "origin": "SW corner"},
    "spaces": [
        {"id": "room", "bounds_min": [0, 0, 0], "bounds_max": [4, 3, 2.5], "ceiling_height_m": 2.5},
        {"id": "hall", "bounds_min": [0, -1.5, 0], "bounds_max": [2, 0, 2.5], "ceiling_height_m": 2.5},
    ],
    "openings": [
        {"id": "D1", "kind": "door", "spaces": ["room", "hall"], "hinge_point": [0.3, 0.0],
         "latch_point": [1.1, 0.0], "width_m": 0.8, "height_m": 2.0, "opens_into": "room",
         "swing_range_deg": [0, 90], "hinge_side": {"side": "left", "viewed_from": "hall"},
         "view_through": "room"},
        {"id": "W1", "kind": "window", "spaces": ["room", "exterior"], "center": [2.0, 3.0], "width_m": 1.0,
         "sill_height_m": 0.9, "head_height_m": 2.0, "view_through": "yard"},
    ],
    "furniture": [
        {"id": "T1", "space": "room", "position": [2.5, 1.5], "footprint_m": [1.2, 0.8], "height_m": 0.75,
         "yaw_deg": 0, "reference_ids": ["R1"], "dimension_source": SRC},
    ],
    "materials": [
        {"id": "M1", "applies_to": ["T1"], "metallic": False, "base_color_srgb": [150, 130, 100],
         "roughness_range": [0.4, 0.7], "texture_scale_m": 0.5, "wear": {"level": "light"}},
    ],
    "practical_lights": [{"id": "L1", "kind": "lamp", "space": "room", "position": [2.5, 1.5, 1.5],
                          "states": ["off", "on"]}],
    "reference_images": [{"id": "R1", "path": "r.jpg", "role": "geometry", "covers": ["T1"]}],
    "approvals": {"geometry": {"status": "draft", "record": None}, "realism": {"status": "draft", "record": None}},
}


def rules(spec, **kw):
    return [(c, r.split(" ")[0]) for c, _i, _e, r, _f in ces.check(spec, **kw)]


def blocking(spec, **kw):
    return [r for c, r in rules(spec, **kw) if c in ("F1", "F2", "F3")]


def test_clean_spec_passes():
    assert blocking(BASE) == []


def test_missing_handedness_is_f1():
    s = copy.deepcopy(BASE)
    del s["axes"]["handedness"]
    assert "ES-01" in blocking(s)


def test_duplicated_window_detected():
    s = copy.deepcopy(BASE)
    s["openings"].append({"id": "W1b", "kind": "window", "spaces": ["room", "exterior"], "center": [2.4, 3.0],
                          "width_m": 1.0, "sill_height_m": 0.9, "head_height_m": 2.0, "view_through": "yard"})
    assert "ES-04" in blocking(s)


def test_separate_windows_on_same_wall_are_fine():
    s = copy.deepcopy(BASE)
    s["openings"].append({"id": "W2", "kind": "window", "spaces": ["room", "exterior"], "center": [3.4, 3.0],
                          "width_m": 0.8, "sill_height_m": 0.9, "head_height_m": 2.0, "view_through": "yard"})
    assert "ES-04" not in blocking(s)


def test_hinge_label_contradicting_geometry():
    s = copy.deepcopy(BASE)
    s["openings"][0]["hinge_side"] = {"side": "right", "viewed_from": "hall"}
    assert "ES-03" in blocking(s)
    s["openings"][0]["hinge_side"] = {"side": "right", "viewed_from": "room"}
    assert "ES-03" not in blocking(s)  # seen from the other side the same hinge is on the right


def test_left_handed_axes_flip_the_label():
    s = copy.deepcopy(BASE)
    s["axes"]["handedness"] = "left"
    s["openings"][0]["hinge_side"] = {"side": "right", "viewed_from": "hall"}
    assert "ES-03" not in blocking(s)


def test_leaf_width_mismatch_and_missing_fields():
    s = copy.deepcopy(BASE)
    s["openings"][0]["width_m"] = 0.9
    assert "ES-03" in blocking(s)
    s = copy.deepcopy(BASE)
    del s["openings"][0]["opens_into"]
    assert "ES-03" in blocking(s)


def test_opening_off_wall():
    s = copy.deepcopy(BASE)
    s["openings"][1]["center"] = [2.0, 1.5]
    assert "ES-03" in blocking(s)


def test_furniture_outside_room_and_above_ceiling():
    s = copy.deepcopy(BASE)
    s["furniture"][0]["position"] = [3.9, 1.5]
    assert "ES-05" in blocking(s)
    s = copy.deepcopy(BASE)
    s["furniture"][0]["height_m"] = 2.7
    assert "ES-05" in blocking(s)


def test_rotated_footprint_inside_check():
    s = copy.deepcopy(BASE)
    s["furniture"][0].update(position=[3.5, 1.5], yaw_deg=90)  # 0.8 wide along x after rotation -> fits
    assert "ES-05" not in blocking(s)


def test_overlap_and_declared_overlap():
    s = copy.deepcopy(BASE)
    s["furniture"].append({"id": "C1", "space": "room", "position": [2.5, 1.2], "footprint_m": [0.45, 0.45],
                           "height_m": 0.9, "reference_ids": ["R1"], "dimension_source": SRC})
    assert "ES-06" in blocking(s)
    s["furniture"][1]["allow_overlap_with"] = ["T1"]
    assert "ES-06" not in blocking(s)


def test_stacked_items_without_vertical_overlap_ok():
    s = copy.deepcopy(BASE)
    s["furniture"].append({"id": "SH1", "space": "room", "position": [2.5, 1.5], "footprint_m": [1.0, 0.3],
                           "height_m": 0.3, "elevation_m": 1.8, "reference_ids": ["R1"], "dimension_source": SRC})
    assert "ES-06" not in blocking(s)


def test_door_sweep_hits_furniture():
    s = copy.deepcopy(BASE)
    s["furniture"].append({"id": "DR1", "space": "room", "position": [0.9, 0.55], "footprint_m": [0.5, 0.4],
                           "height_m": 1.0, "reference_ids": ["R1"], "dimension_source": SRC})
    assert "ES-07" in blocking(s)
    s["openings"][0]["swing_range_deg"] = [0, 20]
    assert "ES-07" not in blocking(s)


def test_door_sweep_ignores_rug_and_other_side():
    s = copy.deepcopy(BASE)
    s["furniture"].append({"id": "RUG", "space": "room", "position": [0.9, 0.5], "footprint_m": [1.0, 0.8],
                           "height_m": 0.01, "allow_overlap_with": ["T1"], "reference_ids": ["R1"],
                           "dimension_source": SRC})
    s["furniture"].append({"id": "BENCH", "space": "hall", "position": [0.9, -0.5], "footprint_m": [0.8, 0.4],
                           "height_m": 0.45, "reference_ids": ["R1"], "dimension_source": SRC})
    assert "ES-07" not in blocking(s)


def test_missing_dimension_source_blocks_and_assumption_advises():
    s = copy.deepcopy(BASE)
    del s["furniture"][0]["dimension_source"]
    assert "ES-08" in blocking(s)
    s["furniture"][0]["dimension_source"] = {"kind": "assumption", "ref": "A-1", "confirmed": False}
    assert "ES-08" not in blocking(s)
    assert ("F4", "ES-08") in rules(s)


def test_dangling_reference_id():
    s = copy.deepcopy(BASE)
    s["furniture"][0]["reference_ids"] = ["R9"]
    assert "ES-08" in blocking(s)


def test_approval_integrity_and_views():
    s = copy.deepcopy(BASE)
    s["approvals"]["geometry"] = {"status": "approved", "record": None}
    assert "ES-09" in blocking(s)
    s = copy.deepcopy(BASE)
    s["approvals"]["realism"] = {"status": "reviewed"}
    r = rules(s)
    assert ("F4", "ES-09") in r and "ES-09" not in blocking(s)


def test_material_albedo_advisory_only():
    s = copy.deepcopy(BASE)
    s["materials"][0]["base_color_srgb"] = [10, 10, 10]
    assert ("F4", "ES-10") in rules(s) and blocking(s) == []
    s["materials"][0]["metallic"] = True
    assert ("F4", "ES-10") not in rules(s)


def test_practical_outside_space():
    s = copy.deepcopy(BASE)
    s["practical_lights"][0]["position"] = [9, 9, 1]
    assert "ES-11" in blocking(s)


def test_cli_exit_codes(tmp_path):
    good = tmp_path / "good.json"
    good.write_text(json.dumps(BASE))
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(good)], capture_output=True, text=True)
    assert r.returncode == 0 and "PASS" in r.stdout and "does not prove" in r.stdout
    bad = copy.deepcopy(BASE)
    del bad["axes"]
    badf = tmp_path / "bad.json"
    badf.write_text(json.dumps(bad))
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(badf)], capture_output=True, text=True)
    assert r.returncode == 1 and r.stdout.startswith("F1 | SET-TEST/axes |")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT)], capture_output=True, text=True)
    assert r.returncode == 2
    other = tmp_path / "other.json"
    other.write_text("{}")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(other)], capture_output=True, text=True)
    assert r.returncode == 2


@pytest.mark.skipif(importlib.util.find_spec("yaml") is None, reason="PyYAML not installed")
def test_template_passes_checker_and_schema():
    yaml = importlib.import_module("yaml")
    spec = yaml.safe_load(TEMPLATE.read_text(encoding="utf-8"))
    assert blocking(spec) == []
    sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as fs  # type: ignore

    sch = json.loads((ROOT / "runtime/schemas/environment_spec.schema.json").read_text(encoding="utf-8"))
    assert fs.validate(spec, sch) == []
    bad = copy.deepcopy(spec)
    bad["approvals"]["geometry"] = {"status": "approved", "record": None}
    assert fs.validate(bad, sch)
