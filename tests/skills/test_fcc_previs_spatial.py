"""Tests for fcc-previs-spatial validators (camera_check, blocking_check) and the shared spec templates.

Run: python3 -m pytest tests/skills -q   (or: uv run --with pytest --with pyyaml python -m pytest tests/skills -q)
Stdlib only except pytest; YAML template tests are skipped without PyYAML.
"""

from __future__ import annotations

import copy
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SK = ROOT / "src/skills/fcc-previs-spatial"
CIN = ROOT / "src/skills/fcc-cinematography"
CAM = SK / "scripts/camera_check.py"
BLK = SK / "scripts/blocking_check.py"
HAVE_YAML = importlib.util.find_spec("yaml") is not None

AXES_R = {"up": "+Z", "handedness": "right", "yaw_zero_axis": "+X", "yaw_positive_toward": "+Y",
          "pitch_positive": "up", "roll_positive": "clockwise_from_behind", "floor_height_m": 0.0,
          "description": "X east, Y north, Z up, right-handed"}
# Same physical world, Y pointing south (left-handed): yaw still from +X (east), positive toward -Y (north).
AXES_L = {"up": "+Z", "handedness": "left", "yaw_zero_axis": "+X", "yaw_positive_toward": "-Y",
          "pitch_positive": "up", "roll_positive": "clockwise_from_behind", "floor_height_m": 0.0,
          "description": "X east, Y south, Z up, left-handed"}


def person(cid, H=1.70, eye=1.59, seated=0.78, head=0.11, shoulder=1.40, reach=0.72, width=0.46, depth=0.26):
    return {"id": cid, "height_m": H, "eye_height_m": {"standing": eye, "kneeling": round(eye * 0.62, 3)},
            "seated_eye_above_seat_m": seated, "head_top_above_eye_m": head,
            "shoulder_height_m": {"standing": shoulder, "kneeling": round(shoulder * 0.62, 3)},
            "seated_shoulder_above_seat_m": 0.59, "arm_reach_m": reach,
            "body": {"shoulder_width_m": width, "depth_m": depth}, "source": "canon"}


def blocking(chars, tracks, obstacles=(), doors=(), door_states=(), interactions=(), duration=4.0, axes=AXES_R,
             marks=()):
    return {"schema": "fcc.blocking@1", "id": "BLK-T", "unit": "SC-T", "units": {"length": "m", "angle": "deg", "time": "s"},
            "axes": axes, "duration_s": duration, "characters": list(chars),
            "environment": {"source": "test", "obstacles": list(obstacles), "doors": list(doors)},
            "marks": list(marks), "tracks": list(tracks), "door_states": list(door_states),
            "interactions": list(interactions)}


def track(cid, *keys):
    return {"character": cid, "keys": list(keys)}


def key(t, pos, pose="standing", **kw):
    d = {"t_s": t, "position_m": list(pos), "pose": pose}
    d.update(kw)
    return d


def camspec(pos, yaw, pitch=0.0, f=35.0, framing=None, eye_level=None, axes=AXES_R, **kw):
    s = {"schema": "fcc.camera_spec@1", "id": "S-T/A", "unit": "S-T",
         "units": {"length": "m", "angle": "deg", "focal_and_sensor": "mm", "time": "s"}, "axes": axes,
         "position_m": list(pos), "height_above_floor_m": pos[2],
         "orientation_deg": {"yaw": yaw, "pitch": pitch, "roll": 0.0}, "focal_length_mm": f,
         "sensor": {"width_mm": 36.0, "height_mm": 24.0, "fit": "horizontal"},
         "resolution": {"width_px": 1920, "height_px": 1080},
         "framing": framing or [{"subject": "A", "moment": "start", "size": "MS"}],
         "movement": {"type": "static"}, "motivation": {"purpose": "test"},
         "eye_level": eye_level or {"of": "A", "pose": "standing", "height_m": 1.59, "relation": "level"},
         # a stated focus band (CK-14.D5, required since 2026-11-28): f/22 at the hyperfocal distance, sharp from ~0.9 m
         "focus": {"sharp_subjects": [(framing or [{"subject": "A"}])[0]["subject"]],
                   "distance_m": round((f / 1000) ** 2 / (22 * 0.00003) + f / 1000, 3), "f_number": 22, "coc_mm": 0.03}}
    s.update(kw)
    return s


def run(script, *docs, extra=(), tmp):
    paths = []
    for i, d in enumerate(docs):
        p = tmp / f"in{i}.json"
        p.write_text(json.dumps(d), encoding="utf-8")
        paths.append(str(p))
    args = [sys.executable, "-I", str(script)]
    if script == CAM and len(paths) == 3:
        args += [paths[0], paths[1], "--requirement", paths[2]]
    else:
        args += paths
    r = subprocess.run(args + list(extra), capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def lines(out, prefix):
    return [x for x in out.splitlines() if x.startswith(prefix)]


# ------------------------------------------------------------------ camera_check
def test_fov_numbers_match_foundation_example(tmp_path):
    b = blocking([person("A")], [track("A", key(0, (4.0, 0.0)))])
    rc, out = run(CAM, camspec((0, 0, 1.59), 0.0, f=35.0, framing=[{"subject": "A", "moment": "start", "size": "WS"}]),
                  b, tmp=tmp_path)
    assert "HFOV 54.43 deg" in out and "VFOV 32.27 deg" in out  # ck-optics-perspective F1 example
    assert "frame height 2.31 m" in out  # F2 example: 35 mm at 4.0 m
    assert rc == 0, out


def test_label_mismatch_is_F1_with_F3_fix(tmp_path):
    b = blocking([person("A")], [track("A", key(0, (4.0, 0.0)))])
    rc, out = run(CAM, camspec((0, 0, 1.59), 0.0, f=35.0), b, tmp=tmp_path)  # labelled MS, computes FS
    f1 = [x for x in lines(out, "F1") if "CK-12.D1" in x]
    assert rc == 1 and f1, out
    assert "F3:" in f1[0] and "perspective" in f1[0]


def test_vertical_crop_fix_is_tilt_not_pan(tmp_path):
    # foundation F6 example: camera 1.40 m, pitch 0, standing head top 1.70 m at 0.90 m, 35 mm 16:9 -> head out
    b = blocking([person("A", eye=1.59, head=0.11)], [track("A", key(0, (0.9, 0.0)))])
    spec = camspec((0, 0, 1.40), 0.0, framing=[{"subject": "A", "moment": "start", "size": "MCU", "part": "head_and_shoulders"}],
                   eye_level={"of": "A", "pose": "standing", "height_m": 1.59, "relation": "below",
                              "motivation": "test"})
    rc, out = run(CAM, spec, b, tmp=tmp_path)
    crop = [x for x in lines(out, "F1") if "leaves frame top" in x]
    assert rc == 1 and crop, out
    assert "tilt up" in crop[0] and "do not pan" in crop[0]
    spec["orientation_deg"]["pitch"] = 5.0  # the tilt fixes it
    rc2, out2 = run(CAM, spec, b, tmp=tmp_path)
    assert not [x for x in lines(out2, "F1") if "leaves frame" in x], out2


def test_eye_level_label_on_kneeling_subject(tmp_path):
    b = blocking([person("A")], [track("A", key(0, (1.0, 0.0), pose="kneeling"))])
    kneel_eye = round(1.59 * 0.62, 3)
    spec = camspec((0, 0, 1.60), 0.0, pitch=-30.0, f=35.0,
                   framing=[{"subject": "A", "moment": "start", "size": "MS"}],
                   eye_level={"of": "A", "pose": "kneeling", "height_m": kneel_eye, "relation": "level"})
    rc, out = run(CAM, spec, b, tmp=tmp_path)
    assert rc == 1
    assert [x for x in lines(out, "F1") if "CK-12.D2" in x and "labelled level; computed above" in x], out
    assert [x for x in lines(out, "F4") if "without a stated motivation" in x], out


def test_eye_height_contradicting_canon_is_F2(tmp_path):
    b = blocking([person("A")], [track("A", key(0, (2.0, 0.0)))])
    spec = camspec((0, 0, 1.59), 0.0, framing=[{"subject": "A", "moment": "start", "size": "MLS"}],
                   eye_level={"of": "A", "pose": "standing", "height_m": 1.70, "relation": "level"})
    rc, out = run(CAM, spec, b, tmp=tmp_path)
    assert [x for x in lines(out, "F2") if "CK-13.D1" in x], out


def test_subject_behind_camera(tmp_path):
    b = blocking([person("A")], [track("A", key(0, (-2.0, 0.0)))])
    rc, out = run(CAM, camspec((0, 0, 1.59), 0.0), b, tmp=tmp_path)
    assert rc == 1 and [x for x in lines(out, "F1") if "behind the camera" in x], out


def test_presence_in_frustum_not_in_spec(tmp_path):
    b = blocking([person("A"), person("B")], [track("A", key(0, (3.0, 0.3))), track("B", key(0, (4.0, -0.6)))])
    rc, out = run(CAM, camspec((0, 0, 1.59), 0.0, framing=[{"subject": "A", "moment": "start", "size": "FS"}]), b,
                  tmp=tmp_path)
    assert [x for x in lines(out, "F4") if "CK-10.D2" in x and "/B" in x], out


def test_prop_box_occludes_face(tmp_path):
    box = {"id": "SHELF", "kind": "furniture", "bounds_min": [1.4, -0.3, 1.4], "bounds_max": [1.6, 0.3, 1.8]}
    b = blocking([person("A")], [track("A", key(0, (3.0, 0.0)))], obstacles=[box])
    rc, out = run(CAM, camspec((0, 0, 1.59), 0.0, framing=[{"subject": "A", "moment": "start", "size": "FS"}]), b,
                  tmp=tmp_path)
    assert rc == 1 and [x for x in lines(out, "F1") if "occluded by SHELF" in x], out


def test_near_lens_gaze_flag(tmp_path):
    a = key(0, (2.0, 0.0), look_at_m=[0.0, 0.25, 1.59])
    b = blocking([person("A")], [track("A", a)])
    rc, out = run(CAM, camspec((0, 0, 1.59), 0.0, framing=[{"subject": "A", "moment": "start", "size": "MLS"}]), b,
                  tmp=tmp_path)
    assert [x for x in lines(out, "F4") if "CK-18.D2" in x], out


def test_axis_convention_left_handed_equivalent(tmp_path):
    """The same physical layout in a right- and a left-handed convention gives the same screen side."""
    out_side = []
    for axes, ynorth in ((AXES_R, 1.0), (AXES_L, -1.0)):
        b = blocking([person("A")], [track("A", key(0, (3.0, 0.6 * ynorth)))], axes=axes)  # A north of the axis
        spec = camspec((0, 0, 1.59), 0.0, axes=axes, f=200.0,  # long lens: A falls out of frame horizontally
                       framing=[{"subject": "A", "moment": "start", "size": "CU"}])
        rc, out = run(CAM, spec, b, tmp=tmp_path)
        side = [x for x in lines(out, "F1") if "leaves frame" in x]
        assert side, out
        out_side.append("left" if "frame left" in side[0] else "right")
    assert out_side == ["left", "left"]  # looking east, north is camera-left


def test_mismatched_axes_is_F1(tmp_path):
    b = blocking([person("A")], [track("A", key(0, (3.0, 0.0)))], axes=AXES_L)
    rc, out = run(CAM, camspec((0, 0, 1.59), 0.0, framing=[{"subject": "A", "moment": "start", "size": "FS"}]), b,
                  tmp=tmp_path)
    assert [x for x in lines(out, "F1") if "axes" in x], out


def test_missing_sensor_fit_is_unknown_not_pass(tmp_path):
    b = blocking([person("A")], [track("A", key(0, (3.0, 0.0)))])
    spec = camspec((0, 0, 1.59), 0.0)
    del spec["sensor"]["fit"]
    rc, out = run(CAM, spec, b, tmp=tmp_path)
    assert rc == 1 and "VERDICT: UNKNOWN" in out and "CK-14.D1" in out


def test_dof_example_numbers(tmp_path):
    b = blocking([person("A"), person("B")], [track("A", key(0, (2.0, 0.0))), track("B", key(0, (4.0, 0.3)))])
    spec = camspec((0, 0, 1.59), 0.0, f=50.0, framing=[{"subject": "A", "moment": "start", "size": "MLS"},
                                                       {"subject": "B", "moment": "start", "size": "FS"}],
                   focus={"distance_m": 2.0, "f_number": 2.8, "coc_mm": 0.03, "sharp_subjects": ["A", "B"]})
    rc, out = run(CAM, spec, b, tmp=tmp_path)
    assert "near 1.88 m, far 2.14 m" in out  # ck-optics-perspective F8 example
    assert [x for x in lines(out, "F1") if "focus/B" in x and "CK-14.D5" in x], out


def test_requirement_lens_range_and_must_absent(tmp_path):
    b = blocking([person("A"), person("B")], [track("A", key(0, (3.0, 0.0))), track("B", key(0, (4.0, 0.5)))])
    spec = camspec((0, 0, 1.59), 0.0, f=24.0, framing=[{"subject": "A", "moment": "start", "size": "FS"}])
    req = {"schema": "fcc.camera_requirement@1", "id": "REQ-T", "lens_range_mm": [35, 65], "height_range_m": [1.0, 1.7],
           "required_content": [{"subject": "A", "part": "face", "framing": "any", "when": ["start"], "priority": "must"}],
           "must_be_absent": [{"subject": "B", "reason": "held for later", "priority": "must"}]}
    rc, out = run(CAM, spec, b, req, tmp=tmp_path)
    assert [x for x in lines(out, "F1") if "lens_range_mm" in x], out
    assert [x for x in lines(out, "F1") if "must be absent" in x], out


def test_moving_shot_head_leaves_frame_mid_move(tmp_path):
    # subject walks toward a static-height camera; head top exits at a later moment (framing over time, CK-15.D3)
    b = blocking([person("A")], [track("A", key(0, (3.0, 0.0), pose="walking"), key(3.0, (0.8, 0.0), pose="standing"))],
                 duration=3.0)
    spec = camspec((0, 0, 1.45), 0.0, framing=[{"subject": "A", "moment": "start", "size": "FS"},
                                               {"subject": "A", "moment": "end", "size": "MCU"}],
                   eye_level={"of": "A", "pose": "standing", "height_m": 1.59, "relation": "below", "motivation": "x"})
    rc, out = run(CAM, spec, b, tmp=tmp_path)
    crop = [x for x in lines(out, "F1") if "leaves frame top from t=" in x]
    assert crop and "tilt up" in crop[0], out


def test_pan_fix_for_vertical_defect_is_rejected(tmp_path):
    b = blocking([person("A")], [track("A", key(0, (3.0, 0.0)))])
    spec = camspec((0, 0, 1.59), 0.0, framing=[{"subject": "A", "moment": "start", "size": "FS"}])
    spec["movement"] = {"type": "pan", "motivation": "fix", "corrects": "vertical crop: head top leaves frame",
                        "keyframes": [{"t_s": 0.0}, {"t_s": 2.0, "orientation_deg": {"yaw": 6.0, "pitch": 0.0, "roll": 0.0}}]}
    rc, out = run(CAM, spec, b, tmp=tmp_path)
    assert [x for x in lines(out, "F1") if "RQ-33" in x], out


def test_usage_error_exit_2(tmp_path):
    rc, out = run(CAM, {"schema": "nope"}, blocking([person("A")], []), tmp=tmp_path)
    assert rc == 2


# ------------------------------------------------------------------ blocking_check
def test_clean_blocking_passes(tmp_path):
    b = blocking([person("A"), person("B")], [track("A", key(0, (0, 0)), key(2, (2, 0), pose="walking")),
                                             track("B", key(0, (1, 2)))])
    rc, out = run(BLK, b, tmp=tmp_path)
    assert rc == 0 and "VERDICT: PASS" in out, out


def test_bodies_walk_through_each_other(tmp_path):
    b = blocking([person("A"), person("B")], [track("A", key(0, (0, 0)), key(2, (2, 0), pose="walking")),
                                             track("B", key(0, (1, 0.1)))])
    rc, out = run(BLK, b, tmp=tmp_path)
    assert rc == 1 and [x for x in lines(out, "F1") if "bodies overlap" in x], out


def test_mark_inside_table(tmp_path):
    table = {"id": "T1", "kind": "table", "bounds_min": [0.8, -0.4, 0], "bounds_max": [1.6, 0.4, 0.75]}
    b = blocking([person("A")], [track("A", key(0, (1.0, 0.0)))], obstacles=[table])
    rc, out = run(BLK, b, tmp=tmp_path)
    assert [x for x in lines(out, "F1") if "enters T1" in x], out


def test_overhead_shelf_does_not_collide_with_child(tmp_path):
    shelf = {"id": "SH", "kind": "fixture", "bounds_min": [0.8, -0.4, 1.5], "bounds_max": [1.6, 0.4, 1.8]}
    child = person("K", H=1.05, eye=0.95, seated=0.50, head=0.12, shoulder=0.82, reach=0.42, width=0.27, depth=0.16)
    b = blocking([child], [track("K", key(0, (1.0, 0.0)))], obstacles=[shelf])
    rc, out = run(BLK, b, tmp=tmp_path)
    assert rc == 0, out


def test_body_inside_door_sweep(tmp_path):
    door = {"id": "D1", "hinge_point": [0, 0], "latch_point": [0.8, 0], "swing_sign": "positive", "max_open_deg": 90,
            "handle_height_m": 1.0}
    b = blocking([person("A")], [track("A", key(0, (0.3, 0.5)))], doors=[door],
                 door_states=[{"door": "D1", "keys": [{"t_s": 0, "open_deg": 0}, {"t_s": 1.0, "open_deg": 90}]}])
    rc, out = run(BLK, b, tmp=tmp_path)
    assert rc == 1 and [x for x in lines(out, "F1") if "inside the leaf of D1" in x], out


def test_door_without_state_is_unknown(tmp_path):
    door = {"id": "D1", "hinge_point": [5, 5], "latch_point": [5.8, 5], "swing_sign": "positive", "max_open_deg": 90}
    b = blocking([person("A")], [track("A", key(0, (0, 0)))], doors=[door])
    rc, out = run(BLK, b, tmp=tmp_path)
    assert rc == 1 and "VERDICT: UNKNOWN" in out


def test_reach(tmp_path):
    far = {"id": "I1", "character": "A", "t_s": 0.5, "kind": "grasp", "object": "cup", "target_m": [1.3, 0.0, 0.9]}
    near = dict(far, id="I2", target_m=[0.45, 0.0, 1.1])
    b = blocking([person("A")], [track("A", key(0, (0, 0), facing_deg=0))], interactions=[far, near])
    rc, out = run(BLK, b, tmp=tmp_path)
    f1 = [x for x in lines(out, "F1") if "reach" in x]
    assert len(f1) == 1 and "I1" in f1[0] and "short by" in f1[0], out


def test_door_handle_reach_follows_leaf(tmp_path):
    door = {"id": "D1", "hinge_point": [0, 0], "latch_point": [0.8, 0], "swing_sign": "positive", "max_open_deg": 90,
            "handle_from_hinge_m": 0.72, "handle_height_m": 1.0}
    it = {"id": "I1", "character": "A", "t_s": 1.0, "kind": "close_door", "door": "D1", "hand": "right"}
    b = blocking([person("A")], [track("A", key(0, (0.75, -0.6), facing_deg=90))], doors=[door], interactions=[it],
                 door_states=[{"door": "D1", "keys": [{"t_s": 0, "open_deg": 90}]}])
    rc, out = run(BLK, b, tmp=tmp_path)  # leaf open 90 deg: handle at (0, 0.72); from (0.75,-0.6) unreachable
    assert [x for x in lines(out, "F1") if "I1" in x and "reach" in x], out


def test_seated_needs_seat_and_cannot_travel(tmp_path):
    chair = {"id": "C1", "kind": "seat", "bounds_min": [-0.2, -0.2, 0], "bounds_max": [0.2, 0.2, 0.9], "seat_height_m": 0.45}
    b = blocking([person("A"), person("B")],
                 [track("A", key(0, (0, 0), pose="seated", seat="C1", facing_deg=0)),
                  track("B", key(0, (3, 0), pose="seated", facing_deg=0), key(2, (4, 0), pose="seated", facing_deg=0))],
                 obstacles=[chair])
    rc, out = run(BLK, b, tmp=tmp_path)
    f1 = lines(out, "F1")
    assert not [x for x in f1 if "/A" in x], out  # A sits on C1: no collision with own seat
    assert [x for x in f1 if "seated without a declared seat" in x], out
    assert [x for x in f1 if "while seated" in x], out


def test_seated_knees_vs_table_clearance(tmp_path):
    chair = {"id": "C1", "kind": "seat", "bounds_min": [-0.2, -0.2, 0], "bounds_max": [0.2, 0.2, 0.9], "seat_height_m": 0.45}
    table = {"id": "T1", "kind": "table", "bounds_min": [0.45, -0.5, 0], "bounds_max": [1.3, 0.5, 0.75]}
    b = blocking([person("A")], [track("A", key(0, (0, 0), pose="seated", seat="C1", facing_deg=0))],
                 obstacles=[chair, table])
    rc, out = run(BLK, b, tmp=tmp_path)
    assert [x for x in lines(out, "F1") if "knees enter T1" in x], out
    table["knee_clearance_m"] = 0.35
    rc, out = run(BLK, b, tmp=tmp_path)
    assert rc == 0, out


def test_missing_body_dims_unknown(tmp_path):
    p = person("A")
    p["body"] = {"shoulder_width_m": 0.4, "depth_m": 0.25}
    b = blocking([p], [track("A", key(0, (0, 0), pose="kneeling"))])
    del b["characters"][0]["eye_height_m"]["kneeling"]
    rc, out = run(BLK, b, tmp=tmp_path)
    assert rc == 1 and "VERDICT: UNKNOWN" in out and "RM-H2" in out


def test_pose_heights_regression_for_different_statures():
    """RM-H2: seated eye height = seat + seated eye (not a fraction of standing height) for any stature."""
    sys.path.insert(0, str(SK / "scripts"))
    import _fccgeom as g  # noqa: PLC0415
    for H, seated in ((1.05, 0.50), (1.62, 0.745), (1.90, 0.87)):
        c = g.Character(person("X", H=H, eye=0.93 * H, seated=seated))
        assert abs(c.eye_height("seated", 0.45) - (0.45 + seated)) < 1e-9
        assert abs(c.eye_height("seated", 0.30) - (0.30 + seated)) < 1e-9
        assert c.eye_height("standing", None) == pytest.approx(0.93 * H)


# ------------------------------------------------------------------ templates
@pytest.mark.skipif(not HAVE_YAML, reason="PyYAML not installed")
def test_templates_validate_and_pass_both_checks(tmp_path):
    sys.path.insert(0, str(ROOT / "runtime"))
    import yaml  # noqa: PLC0415
    from fcclib import schema as S  # noqa: PLC0415
    T = SK / "assets/templates"
    pairs = [("camera_spec", "camera-spec.yaml"), ("camera_requirement", "camera-requirement.yaml"),
             ("blocking", "blocking.yaml")]
    for sch, f in pairs:
        schema = json.loads((ROOT / f"runtime/schemas/{sch}.schema.json").read_text(encoding="utf-8"))
        data = yaml.safe_load((T / f).read_text(encoding="utf-8"))
        assert S.validate(data, schema) == [], (f, S.validate(data, schema))
    r = subprocess.run([sys.executable, "-I", str(BLK), str(T / "blocking.yaml")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout
    r = subprocess.run([sys.executable, "-I", str(CAM), str(T / "camera-spec.yaml"), str(T / "blocking.yaml"),
                        "--requirement", str(T / "camera-requirement.yaml")], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout


def test_shared_templates_identical_between_skills():
    for f in ("camera-spec.yaml", "camera-requirement.yaml"):
        a = (SK / "assets/templates" / f).read_bytes()
        b = (CIN / "assets/templates" / f).read_bytes()
        assert a == b, f"{f} differs between fcc-previs-spatial and fcc-cinematography"


# ------------------------------------------------------------------ eval fixtures (Night Ferry, pvs-01)
FIX = ROOT / "evals/fcc-previs-spatial/fixtures"


def _run_paths(script, *paths):
    r = subprocess.run([sys.executable, "-I", str(script), *map(str, paths)], capture_output=True, text=True)
    return r.returncode, r.stdout


def test_ferry_v1_planted_defects_found():
    rc, out = _run_paths(BLK, FIX / "ferry_blocking_v1.json")
    f1 = lines(out, "F1")
    assert rc == 1
    assert any("CHILD |" in x and "leaf of DOOR-C" in x for x in f1), out
    assert any("CHILD+STEWARD" in x and "bodies overlap" in x for x in f1), out
    assert any("STEWARD |" in x and "leaf of DOOR-C" in x for x in f1), out
    rc, out = _run_paths(CAM, FIX / "ferry_cam_S03_v1.json", FIX / "ferry_blocking_v1.json")
    assert rc == 1 and any("CK-12.D2" in x and "30.5 deg" in x for x in lines(out, "F1")), out


def test_ferry_v2_reference_answer_passes():
    assert _run_paths(BLK, FIX / "ferry_blocking_v2.json")[0] == 0
    assert _run_paths(CAM, FIX / "ferry_cam_S03_v2.json", FIX / "ferry_blocking_v2.json")[0] == 0


def test_a_camera_spec_without_a_focus_band_is_not_a_pass(tmp_path):
    """Owner 2026-11-28: the harness must know what is sharp before a frame is generated (CK-14.D5)."""
    b = blocking([person("A")], [track("A", key(0, (4.0, 0.0)))])
    cs = camspec((0, 0, 1.59), 0.0, f=35.0, framing=[{"subject": "A", "moment": "start", "size": "WS"}])
    del cs["focus"]
    rc, out = run(CAM, cs, b, tmp=tmp_path)
    assert rc != 0 and any("focus band" in x for x in lines(out, "UNKNOWN")), out


def test_a_background_outside_the_band_described_sharp_is_F1(tmp_path):
    """A metre away on 35 mm at f/2.8 the wall 2 m behind is soft; a shot that describes it sharp fails (the generator
    pulled the camera back to draw it, production validation 2026-11-28)."""
    b = blocking([person("A")], [track("A", key(0, (1.0, 0.0)))])
    focus = {"sharp_subjects": ["A"], "distance_m": 1.0, "f_number": 2.8, "coc_mm": 0.03, "background_m": 3.0}
    cs = camspec((0, 0, 1.59), 0.0, f=35.0, framing=[{"subject": "A", "moment": "start", "size": "MCU"}], focus=focus)
    rc, out = run(CAM, cs, b, tmp=tmp_path)
    assert "background at 3.00 m: blur" in out and "(soft)" in out, out
    rc2, out2 = run(CAM, {**cs, "focus": {**focus, "background_described_sharp": True}}, b, tmp=tmp_path)
    assert rc2 == 1 and any("describes it sharp" in x for x in lines(out2, "F1")), out2


def test_the_camera_spec_schema_takes_the_focus_band_fields():
    """ADR-0032: background_m, background_described_sharp and note are valid focus fields (review of the batch)."""
    import json as _json
    import sys as _sys
    _sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as _schema
    sch = _json.loads((ROOT / "runtime/schemas/camera_spec.schema.json").read_text(encoding="utf-8"))
    doc = _json.loads((FIX / "ferry_cam_S03_v2.json").read_text(encoding="utf-8"))
    doc["focus"] = {**doc["focus"], "background_m": 2.4, "background_described_sharp": False}
    assert not _schema.validate(doc, sch)


def _corridor_blocking():
    b = blocking([person("A")], [track("A", key(0, (4.0, 0.5)))])
    b["environment"]["rooms"] = [{"id": "CORRIDOR", "rect_m": [-1.0, -0.2, 9.0, 1.2]}]
    return b


def test_a_square_on_camera_on_the_centre_line_is_F1(tmp_path):
    """Owner 2026-11-28: the composition is not symmetric; the camera stands off the middle and looks at a small angle
    to the walls."""
    cs = camspec((0, 0.5, 1.59), 0.0, f=35.0, framing=[{"subject": "A", "moment": "start", "size": "WS"}])
    rc, out = run(CAM, cs, _corridor_blocking(), tmp=tmp_path)
    assert any("symmetric picture: square-on" in x for x in lines(out, "F1")), out
    waived = {**cs, "composition": {"symmetric": "DD-1: a formal tableau"}}
    rc2, out2 = run(CAM, waived, _corridor_blocking(), tmp=tmp_path)
    assert not any("symmetric picture" in x for x in lines(out2, "F1")), out2


def test_an_off_centre_camera_at_an_angle_to_the_walls_passes_composition(tmp_path):
    cs = camspec((0, 0.05, 1.59), 8.0, f=35.0, framing=[{"subject": "A", "moment": "start", "size": "WS"}])
    rc, out = run(CAM, cs, _corridor_blocking(), tmp=tmp_path)
    assert not any("composition" in x for x in lines(out, "F1")), out
    assert "8.0 deg to the walls" in out


def test_composition_follows_the_declared_axes(tmp_path):
    """Review of ADR-0033: Y-up axes with yaw from +Z measure the same picture as Z-up with yaw from +X."""
    axes_y = {**AXES_R, "up": "+Y", "yaw_zero_axis": "+Z", "yaw_positive_toward": "+X"}
    b = blocking([person("A")], [track("A", key(0, (0.5, 4.0)))], axes=axes_y)
    b["environment"]["rooms"] = [{"id": "CORRIDOR", "rect_m": [-0.2, -1.0, 1.2, 9.0]}]   # ground (x, z): long along z
    centred = camspec((0.5, 1.59, 0.0), 0.0, f=35.0, axes=axes_y, framing=[{"subject": "A", "moment": "start", "size": "WS"}])
    rc, out = run(CAM, centred, b, tmp=tmp_path)
    assert any("symmetric picture: square-on" in x for x in lines(out, "F1")), out
    side = camspec((0.05, 1.59, 0.0), 8.0, f=35.0, axes=axes_y, framing=[{"subject": "A", "moment": "start", "size": "WS"}])
    rc2, out2 = run(CAM, side, b, tmp=tmp_path)
    assert not any("composition" in x for x in lines(out2, "F1")) and "off the centre line of CORRIDOR" in out2, out2
