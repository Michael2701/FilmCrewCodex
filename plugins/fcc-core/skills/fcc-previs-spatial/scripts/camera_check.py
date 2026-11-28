#!/usr/bin/env python3
"""Implements the reference production requirements RQ-05 (computed camera language: FOV, framing, visibility, eye level for pose),
RQ-06 (cut-level side-of-line / screen-order checks, geometry layer) and RQ-33 (fix named on the defect's axis).
camera_check: verify what a camera_spec actually frames against a blocking (mock of `camera.verify`).

Usage:
  python3 camera_check.py CAMERA_SPEC BLOCKING [--requirement CAMERA_REQUIREMENT]
         [--step 0.1] [--level-tol-deg 5] [--strong-angle-deg 10] [--gaze-lens-min-deg 20]
         [--min-sep-frac 0.10] [--margin-frac 0.03]
Inputs are JSON, or YAML when PyYAML is installed (schemas camera_spec, blocking, camera_requirement).

Computes (ck-optics-perspective F1-F8; ck-frame-scale CK-12/CK-13; CK-11.D2, CK-15.D1-D3, CK-18.D2, CK-09.D3,
CK-10.D2): HFOV/VFOV/DFOV with the dimension stated; frame coverage and shot-size class at the subject's depth;
projected eye and head-top positions over the whole shot; frustum inclusion; box/disc occlusion; eye-level angle vs
the subject's canon eye height for the pose; gaze-to-lens angle; on-screen separation; perspective ratio; dolly-zoom
consistency; depth of field. Framing defects are reported with the axis of the defect and the parameter that fixes
it (vertical -> tilt or camera height; horizontal -> pan or track; never the other axis).

Exit: 0 = PASS (non-blocking F4/F5 notes may print), 1 = FAIL or UNKNOWN, 2 = usage error.

Limits (what a pass does not prove): bodies are vertical discs and furniture is axis-aligned boxes, so mesh-level
occlusion, hands, hair and props smaller than their box are not seen; the lens is an ideal pinhole (no distortion,
focus breathing or lens shift); thresholds marked project-set are defaults to be replaced by project values; nothing
here judges composition, light, performance or whether the shot serves the beat. Use the bound camera.verify on the
production geometry for the real measurement; this script is class D-arith, not D-measured (fcc-capabilities).
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _fccgeom as g  # noqa: E402

DEFAULT_TABLE = [("ECU", 0.10), ("CU", 0.20), ("MCU", 0.38), ("MS", 0.62), ("MLS", 0.85), ("FS", 1.30),
                 ("WS", 3.00), ("EWS", 1e9)]
CLOSE_CLASSES = {"ECU", "CU"}
NOT_PROVED = ("mesh-level visibility (bodies are discs, furniture boxes), lens distortion, the look of the frame, "
              "composition quality, lighting, performance, or that the shot serves the beat; project-set thresholds "
              "are defaults unless the project supplied them.")


def table_of(spec: dict):
    t = spec.get("shot_scale_table")
    if t and t.get("classes"):
        return [(c["label"], float(c["max_ratio"])) for c in sorted(t["classes"], key=lambda c: c["max_ratio"])], True
    return DEFAULT_TABLE, False


def classify(ratio: float, table) -> str:
    for label, mx in table:
        if ratio <= mx:
            return label
    return table[-1][0]


def target_ratio(label: str, table):
    prev = 0.0
    for i, (lab, mx) in enumerate(table):
        if lab == label:
            if mx >= 1e8:
                return prev * 1.3
            lo = prev if i else mx * 0.7
            return (lo + mx) / 2.0
        prev = mx
    return None


def camera_at(spec: dict, t: float):
    """Camera state at shot time t from movement keyframes (linear), else the static spec."""
    base = {"pos": tuple(spec["position_m"]), "o": dict(spec["orientation_deg"]), "f": float(spec["focal_length_mm"])}
    keys = sorted((spec.get("movement") or {}).get("keyframes") or [], key=lambda k: k["t_s"])
    if not keys:
        return base
    states, cur = ([] if keys[0]["t_s"] <= 0 else [(0.0, base)]), dict(base)
    for k in keys:
        cur = {"pos": tuple(k.get("position_m", cur["pos"])), "o": dict(k.get("orientation_deg", cur["o"])),
               "f": float(k.get("focal_length_mm", cur["f"]))}
        states.append((k["t_s"], cur))
    if t <= states[0][0]:
        return states[0][1]
    for (t0, s0), (t1, s1) in zip(states, states[1:]):
        if t0 <= t <= t1:
            u = 0.0 if t1 == t0 else (t - t0) / (t1 - t0)
            return {"pos": g.lerp(s0["pos"], s1["pos"], u),
                    "o": {k: s0["o"][k] + (s1["o"][k] - s0["o"][k]) * u for k in ("yaw", "pitch", "roll")},
                    "f": s0["f"] + (s1["f"] - s0["f"]) * u}
    return states[-1][1]


def make_cam(axes, st, w, h):
    o = st["o"]
    return g.Camera(axes, st["pos"], o["yaw"], o["pitch"], o["roll"], st["f"], w, h)


def occluder(scene: g.Scene, cam_pos, P, t_block: float, exclude: str | None):
    for oid, o in scene.obstacles.items():
        if o.get("occluder", True) is False:
            continue
        u = g.segment_hits_box(cam_pos, P, tuple(o["bounds_min"]), tuple(o["bounds_max"]))
        if u is not None and u < 1.0 - 1e-3:
            return oid
    L = g.norm(g.sub(P, cam_pos))
    n = max(2, int(L / 0.02))
    for cid, c in scene.chars.items():
        if cid == exclude or c.radius is None:
            continue
        st = scene.state(cid, t_block)
        if st is None:
            continue
        top = c.head_top(st["pose"], scene.seat_height(st["seat"]))
        if top is None:
            continue
        for i in range(1, n):
            q = g.lerp(cam_pos, P, i / n)
            gq = scene.axes.ground(q)
            if math.hypot(gq[0] - st["pos"][0], gq[1] - st["pos"][1]) < c.radius and scene.axes.height(q) <= top:
                return cid
    return None


def facing_class(axes, facing_deg, subj_ground, cam_ground) -> tuple[str, float]:
    to_cam = axes.yaw_of(axes.gvec((cam_ground[0] - subj_ground[0], cam_ground[1] - subj_ground[1])))
    d = abs((to_cam - facing_deg + 180.0) % 360.0 - 180.0)
    if d <= 20:
        return "frontal", d
    if d <= 65:
        return "three_quarter", d
    if d <= 115:
        return "profile", d
    return "back", d


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("camera_spec")
    ap.add_argument("blocking")
    ap.add_argument("--requirement")
    ap.add_argument("--step", type=float, default=0.1, help="sampling step in seconds (default 0.1)")
    ap.add_argument("--level-tol-deg", type=float, default=5.0, help="'level' tolerance on the eyes (project-set)")
    ap.add_argument("--strong-angle-deg", type=float, default=10.0, help="angle needing a motivation (project-set)")
    ap.add_argument("--gaze-lens-min-deg", type=float, default=20.0, help="near-lens look flag (project/provider-set)")
    ap.add_argument("--min-sep-frac", type=float, default=0.10, help="principal separation, frame widths (project-set)")
    ap.add_argument("--margin-frac", type=float, default=0.03, help="safety margin inside frame edges")
    a = ap.parse_args(argv)
    try:
        spec = g.load(a.camera_spec)
        scene = g.Scene(g.load(a.blocking))
        req = g.load(a.requirement) if a.requirement else None
        if not isinstance(spec, dict) or spec.get("schema") != "fcc.camera_spec@1":
            raise g.UsageError("camera spec: schema must be fcc.camera_spec@1")
        for k in ("position_m", "orientation_deg", "focal_length_mm", "framing"):
            if k not in spec:
                raise g.UsageError(f"camera spec lacks {k}")
        axes = g.Axes(spec.get("axes"))
    except (g.UsageError, KeyError, TypeError) as e:
        print(f"usage error: {e}", file=sys.stderr)
        return 2
    return run(spec, scene, req, axes, a)


def run(spec, scene: g.Scene, req, axes: g.Axes, a) -> int:
    R = g.Report("camera_check")
    sid = spec.get("id", "camera")
    if not axes.same_as(scene.axes):
        R.add("F1", f"{sid} axes", f"camera axes {axes.raw.get('description')!r} != blocking axes "
              f"{scene.axes.raw.get('description')!r}", "fcc-capabilities spec contracts; CK-17 shared rules",
              origin="technical-execution", fix="restate both specs in one convention, then re-run")
    u = spec.get("units") or {}
    if u.get("length") != "m" or u.get("focal_and_sensor") != "mm" or u.get("angle") != "deg":
        R.unknown(f"{sid} units", "units block (m, deg, mm)", "fcc-capabilities spec contracts")
    # ---- F1 optics
    try:
        w, h, fit = g.active_dims(spec)
    except KeyError as e:
        R.unknown(f"{sid} sensor", str(e), "CK-14.D1 (FOV needs dimension and sensor fit)")
        return R.emit(NOT_PROVED)
    f0 = float(spec["focal_length_mm"])
    hf, vf, df = g.fov_deg(w, f0), g.fov_deg(h, f0), g.fov_deg(math.hypot(w, h), f0)
    R.note(f"F1 active area {g.fmt(w)} x {g.fmt(h)} mm ({fit} fit); f={g.fmt(f0, 1)} mm: HFOV {g.fmt(hf)} deg, "
           f"VFOV {g.fmt(vf)} deg, DFOV {g.fmt(df)} deg")
    R.note(f"F5 equivalent focal length on a 36 mm-wide reference (horizontal): {g.fmt(f0 * 36.0 / w, 1)} mm")
    if fit == "horizontal" and h > spec["sensor"]["height_mm"] + 0.01:
        R.note(f"picture aspect needs {g.fmt(h)} mm of height; sensor is {spec['sensor']['height_mm']} mm "
               "(instrument will overscan or letterbox: confirm parity)")
    rec = spec.get("fov_deg")
    if rec:
        calc = {"horizontal": hf, "vertical": vf, "diagonal": df}[rec["dimension"]]
        if abs(calc - rec["value"]) > 0.2:
            R.add("F1", f"{sid} fov_deg", f"recorded {rec['value']} deg {rec['dimension']}; F1 gives {g.fmt(calc)}",
                  "CK-14.D1", origin="camera-placement", fix="correct the record or the lens/sensor fields")
    # ---- time base and height
    bt = spec.get("blocking_time_s") or {"start": 0.0, "end": scene.duration}
    t0b, t1b = float(bt["start"]), float(bt["end"])
    if t1b <= t0b:
        print("usage error: blocking_time_s end must be after start", file=sys.stderr)
        return 2
    L = t1b - t0b
    hc = axes.height(tuple(spec["position_m"]))
    if "height_above_floor_m" in spec and abs(hc - spec["height_above_floor_m"]) > 0.01:
        R.add("F1", f"{sid} height", f"position gives {g.fmt(hc)} m above floor; height_above_floor_m = "
              f"{spec['height_above_floor_m']}", "camera_spec contract", origin="camera-placement",
              fix="make position_m and height_above_floor_m agree")
    for oid, o in scene.obstacles.items():
        lo, hi, p = o["bounds_min"], o["bounds_max"], spec["position_m"]
        if all(lo[i] < p[i] < hi[i] for i in range(3)):
            R.add("F1", f"{sid} position", f"lens inside obstacle {oid}", "CK-11.D2 physical camera position",
                  origin="camera-placement", fix="move the camera out of the object (or declare a wild wall)")
    table, own = table_of(spec)
    if not own:
        R.note("shot-scale table: FilmCrewCodex default (frame height / subject height; [AR]) - supply the "
               "production's table for binding classes")
    # ---- framing per subject
    entries: dict[str, list] = {}
    for e in spec["framing"]:
        entries.setdefault(e["subject"], []).append(e)
    framed_chars = [s for s in entries if s in scene.chars]
    absent_req = {m["subject"] for m in (req or {}).get("must_be_absent", [])}
    moment_t = {}
    for subj, es in entries.items():
        for e in es:
            if e["moment"] == "start":
                t = 0.0
            elif e["moment"] == "end":
                t = L
            elif "at_s" in e:
                t = float(e["at_s"])
            else:
                R.unknown(f"{sid}/{subj} key", "at_s for the key moment", "CK-15.D3 framing over time")
                continue
            e["_t"] = min(max(t, 0.0), L)
            moment_t.setdefault(subj, []).append(e)
    for subj, es in moment_t.items():
        check_subject(R, spec, scene, axes, sid, subj, es, w, h, t0b, L, table, a)
    # ---- eye level (CK-12.D2, CK-13.D1)
    check_eye_level(R, spec, scene, axes, sid, w, h, t0b, L, moment_t, a)
    # ---- presence vs frustum (CK-10.D2)
    for cid in scene.chars:
        if cid in entries or cid in absent_req:
            continue
        for t in g.sample_times(0.0, L, a.step):
            cam = make_cam(axes, camera_at(spec, t), w, h)
            P = scene.point_of(cid, t0b + t)
            if P is not None and cam.in_frame(P) and occluder(scene, cam.pos, P, t0b + t, cid) is None:
                R.add("F4", f"{sid}/{cid}", f"present and unoccluded in frustum at t={g.fmt(t, 1)} s but not in the "
                      "shot spec", "CK-10.D2 presence vs frustum (state != visibility, RQ-25)",
                      origin="continuity", fix="add to the shot record's in-view list or confirm it must not be seen")
                break
    if req:
        check_requirement(R, spec, scene, axes, sid, req, w, h, t0b, L, table, a)
    # ---- gaze to lens, separation, perspective
    check_gaze_and_separation(R, spec, scene, axes, sid, framed_chars, w, h, t0b, L, moment_t, a)
    check_dof(R, spec, scene, axes, sid, t0b)
    check_composition(R, spec, scene, axes, sid)
    check_movement(R, spec, scene, axes, sid, w, h, t0b, L, moment_t)
    return R.emit(NOT_PROVED)


def landmarks(scene, axes, cid, t_block, part, close):
    c = scene.chars[cid]
    st = scene.state(cid, t_block)
    if st is None:
        return None, None
    sh = scene.seat_height(st["seat"])
    eye = c.eye_height(st["pose"], sh)
    if eye is None or c.head_above_eye is None:
        return st, {}
    pts = {"eyes": axes.world(st["pos"], eye)}
    if not close or part in ("head_and_shoulders", "upper_body", "full_body"):
        pts["head_top"] = axes.world(st["pos"], eye + c.head_above_eye)
        pts["chin"] = axes.world(st["pos"], max(0.0, eye - c.head_above_eye))
    if part == "full_body":
        pts["feet"] = axes.world(st["pos"], 0.0)
    return st, pts


def check_subject(R, spec, scene, axes, sid, subj, es, w, h, t0b, L, table, a):
    item = f"{sid}/{subj}"
    if subj not in scene.chars:
        if subj in scene.obstacles:
            for e in es:
                cam = make_cam(axes, camera_at(spec, e["_t"]), w, h)
                P = scene.point_of(subj, t0b + e["_t"])
                if not cam.in_frame(P):
                    R.add("F1", item, f"object centre outside frame at {e['moment']} (t={g.fmt(e['_t'], 1)} s)",
                          "CK-11.D2 required-content visibility", origin="camera-placement",
                          fix="re-aim or re-place the camera (camera.solve) or move the object")
            return
        R.unknown(item, "subject in blocking characters or environment obstacles", "CK-11.D2")
        return
    es = sorted(es, key=lambda e: e["_t"])
    t_first, t_last = es[0]["_t"], es[-1]["_t"]
    ts = g.sample_times(t_first, t_last, a.step, extra=[e["_t"] for e in es])
    worst: dict[str, tuple] = {}
    for t in ts:
        cur = [e for e in es if e["_t"] <= t + 1e-9][-1]
        part = cur.get("part", "face")
        close = cur.get("size") in CLOSE_CLASSES
        st_cam = camera_at(spec, t)
        cam = make_cam(axes, st_cam, w, h)
        st, pts = landmarks(scene, axes, subj, t0b + t, part, close)
        if st is None:
            R.add("F1", item, f"not present in the blocking at t={g.fmt(t, 1)} s", "CK-11.D2; CK-22.D1 presence",
                  origin="blocking", fix="align the shot interval with the blocking or the blocking with the plan")
            return
        if not pts:
            R.unknown(item, f"eye/head heights for pose {st['pose']}", "CK-13.D1 (canon pose heights)")
            return
        hm, wm = h / 2 * (1 - a.margin_frac), w / 2 * (1 - a.margin_frac)
        for name, P in pts.items():
            x, y, Z = cam.project(P)
            if x is None:
                worst.setdefault("behind", (t, name, Z, st_cam))
                continue
            for axis, over in (("top", y - hm), ("bottom", -hm - y), ("right", x - wm), ("left", -wm - x)):
                if over > 0:
                    prev = worst.get(axis)
                    if prev is None or over > prev[2]:
                        worst[axis] = (t if prev is None else prev[0], name, over, st_cam, Z, x, y)
        occ = occluder(scene, cam.pos, pts["eyes"], t0b + t, subj)
        if occ:
            worst.setdefault("occluded", (t, occ))
        for e in es:
            if abs(e["_t"] - t) < 1e-6:
                check_size(R, item, e, cam, pts["eyes"], scene.chars[subj], h, table, st, axes)
    report_framing(R, item, worst, axes, h, w, a)


def check_size(R, item, e, cam, eye, char, h, table, st, axes):
    x, y, Z = cam.project(eye)
    if x is None:
        return
    Hf = h * Z / cam.f
    ratio = Hf / char.H
    got = classify(ratio, table)
    R.note(f"{item} {e['moment']}: depth {g.fmt(Z)} m, F2 frame height {g.fmt(Hf)} m = {g.fmt(ratio)} x subject "
           f"height -> {got}; eyes at x={g.fmt(x / (cam.w / 2))}, y={g.fmt(y / h * 2)} of half-frame "
           "(0,0 centre, +y up)")
    want = e.get("size")
    labels = [lab for lab, _ in table]
    if want and want not in labels:
        R.unknown(item, f"size label {want!r} in the shot-scale table", "CK-12.D1")
    elif want and got != want:
        tr = target_ratio(want, table)
        D = Z * tr * char.H / Hf
        f_new = cam.f * Hf / (tr * char.H)
        R.add("F1", f"{item} {e['moment']}", f"labelled {want}; lens {g.fmt(cam.f, 0)} mm at depth {g.fmt(Z)} m frames "
              f"{g.fmt(Hf)} m = {got}", "CK-12.D1 computed shot size (F2)", origin="camera-placement",
              fix=f"F3: keep lens and move to depth ~{g.fmt(D)} m (changes perspective) or keep position and use "
                  f"~{g.fmt(f_new, 0)} mm (keeps perspective); choose by perspective intent (CK-14.D3)")
    if e.get("facing") and e["facing"] != "any" and st.get("facing") is not None:
        fc, d = facing_class(axes, st["facing"], st["pos"], axes.ground(cam.pos))
        if fc != e["facing"]:
            R.add("F1", f"{item} {e['moment']}", f"facing {fc} ({g.fmt(d, 0)} deg off the camera) but spec says "
                  f"{e['facing']}", "CK-11.D2 required content (facing)", origin="camera-placement",
                  fix="move the camera around the subject (or change the blocking facing with directing)")


def report_framing(R, item, worst, axes, h, w, a):
    if "behind" in worst:
        t, name, Z, _ = worst["behind"]
        R.add("F1", item, f"{name} behind the camera plane at t={g.fmt(t, 1)} s", "CK-11.D2 (F6 frustum)",
              origin="camera-placement", fix="re-place or re-aim the camera (camera.solve); not a lens change")
    for axis in ("top", "bottom"):
        if axis in worst:
            t, name, over, stc, Z, x, y = worst[axis]
            f = stc["f"]
            target = (h / 2) * (1 - a.margin_frac)
            yv = y if axis == "top" else -y
            dt = math.degrees(math.atan(yv / f) - math.atan(target / f))
            dh = over * Z / f
            p0 = stc["o"]["pitch"]
            new = p0 + dt if axis == "top" else p0 - dt
            R.add("F1", item, f"{name} leaves frame {axis} from t={g.fmt(t, 1)} s (by {g.fmt(over)} mm on the sensor)",
                  "CK-11.D2; CK-15.D3 framing over time", origin="camera-placement",
                  fix=f"vertical defect: tilt {'up' if axis == 'top' else 'down'} ~{g.fmt(dt, 1)} deg (pitch "
                      f"{g.fmt(p0, 1)} -> {g.fmt(new, 1)}) from ~{g.fmt(max(0.0, t - 0.3), 1)} s, or "
                      f"{'raise' if axis == 'top' else 'lower'} the camera ~{g.fmt(dh)} m (changes the angle on the eyes), "
                      "or widen; do not pan/yaw (RQ-33)")
    for axis in ("left", "right"):
        if axis in worst:
            t, name, over, stc, Z, x, y = worst[axis]
            f = stc["f"]
            target = (w / 2) * (1 - a.margin_frac)
            xv = x if axis == "right" else -x
            dy = math.degrees(math.atan(xv / f) - math.atan(target / f))
            sign = axes.pan_right_sign(stc["o"]["yaw"]) * (1 if axis == "right" else -1)
            R.add("F1", item, f"{name} leaves frame {axis} from t={g.fmt(t, 1)} s (by {g.fmt(over)} mm on the sensor)",
                  "CK-11.D2; CK-15.D3 framing over time", origin="camera-placement",
                  fix=f"horizontal defect: pan {axis} ~{g.fmt(dy, 1)} deg (yaw {'+' if sign > 0 else '-'}{g.fmt(dy, 1)}) "
                      f"or track {g.fmt(over * Z / f)} m {axis}, or widen; do not tilt (RQ-33)")
    if "occluded" in worst:
        t, occ = worst["occluded"]
        R.add("F1", item, f"eyes occluded by {occ} at t={g.fmt(t, 1)} s (box/disc test)", "CK-11.D2 (props count as "
              "occluders)", origin="camera-placement",
              fix=f"move the camera (track or pedestal) to clear {occ}, or move {occ} with production design/directing")


def check_eye_level(R, spec, scene, axes, sid, w, h, t0b, L, moment_t, a):
    el = spec.get("eye_level")
    if not el:
        R.unknown(f"{sid} eye_level", "eye_level block (of, pose, height_m, relation)", "CK-13.D1")
        return
    who = el["of"]
    item = f"{sid} eye_level"
    if who not in scene.chars:
        R.unknown(item, f"character {who!r} in the blocking", "CK-13.D1")
        return
    keys = [e["_t"] for e in moment_t.get(who, []) if e["moment"] == "key"] or \
        [e["_t"] for e in moment_t.get(who, [])] or [0.0]
    t = keys[0]
    st = scene.state(who, t0b + t)
    if st is None:
        R.add("F1", item, f"{who} not present at t={g.fmt(t, 1)} s", "CK-13.D1", origin="blocking")
        return
    c = scene.chars[who]
    pose = st["pose"]
    if (el["pose"] in g.STANDING_POSES) != (pose in g.STANDING_POSES) or \
            (pose not in g.STANDING_POSES and el["pose"] != pose):
        R.add("F1", item, f"spec pose {el['pose']}; blocking pose at t={g.fmt(t, 1)} s is {pose}", "CK-13.D1",
              origin="camera-placement", fix="set eye_level to the pose the blocking has at the key moment")
    he = c.eye_height(pose, scene.seat_height(st["seat"]))
    if he is None:
        R.unknown(item, f"canon eye height of {who} for pose {pose}", "CK-13.D1 (pose heights from canon, RM-H2)")
        return
    if abs(he - el["height_m"]) > 0.03:
        cls = "F2" if c.source == "canon" else "F1"
        R.add(cls, item, f"eye_level.height_m {el['height_m']} but {who} {pose} eye height is {g.fmt(he)} m "
              f"({c.source}{', ' + c.d['canon_ref'] if c.d.get('canon_ref') else ''})", "CK-13.D1; RQ-08 scale canon",
              origin="camera-placement", fix=f"use {g.fmt(he)} m; never a single standing ratio for other poses")
    cam = camera_at(spec, t)
    gc, ge = axes.ground(cam["pos"]), st["pos"]
    dh = math.hypot(gc[0] - ge[0], gc[1] - ge[1])
    hc = axes.height(cam["pos"])
    ang = math.degrees(math.atan2(hc - he, dh)) if dh > 1e-6 else (90.0 if hc > he else -90.0)
    rel = "level" if abs(ang) <= a.level_tol_deg else ("above" if ang > 0 else "below")
    R.note(f"{item}: camera {g.fmt(hc)} m, {who} eyes {g.fmt(he)} m ({pose}) at {g.fmt(dh)} m -> "
           f"{g.fmt(ang, 1)} deg {'down' if ang > 0 else 'up'} onto the eyes ({rel})")
    if rel != el["relation"]:
        R.add("F1", item, f"labelled {el['relation']}; computed {rel}: {g.fmt(abs(ang), 1)} deg "
              f"{'down onto' if ang > 0 else 'up onto'} {who}'s eyes",
              "CK-12.D2 computed angle; CK-13.D1", origin="camera-placement",
              fix=f"pedestal to ~{g.fmt(he)} m for level, or relabel and "
                  "state the motivation")
    mot = spec.get("motivation") or {}
    if abs(ang) > a.strong_angle_deg and not (el.get("motivation") or mot.get("angle") or mot.get("height")):
        R.add("F4", item, f"{g.fmt(abs(ang), 1)} deg {'high' if ang > 0 else 'low'} angle on {who} without a stated "
              "motivation", "CK-12.D3; CK-13.D1 (RM-C4, RM-C6)", origin="camera-placement",
              fix="state why (story/POV) or bring the camera toward the subject's eye height")


def check_requirement(R, spec, scene, axes, sid, req, w, h, t0b, L, table, a):
    rid = req.get("id", "requirement")
    f = float(spec["focal_length_mm"])
    lr, hr = req.get("lens_range_mm"), req.get("height_range_m")
    if lr and not (lr[0] - 1e-6 <= f <= lr[1] + 1e-6):
        R.add("F1", f"{sid} lens", f"{f} mm outside {rid} lens_range_mm {lr}", f"{rid} lens_range_mm",
              origin="camera-placement", fix="choose a focal length inside the range (or change the requirement)")
    hc = axes.height(tuple(spec["position_m"]))
    if hr and not (hr[0] - 1e-6 <= hc <= hr[1] + 1e-6):
        R.add("F1", f"{sid} height", f"{g.fmt(hc)} m outside {rid} height_range_m {hr}", f"{rid} height_range_m",
              origin="camera-placement", fix="pedestal into the range")
    if req.get("eye_level") and spec.get("eye_level") and req["eye_level"]["of"] != spec["eye_level"]["of"]:
        R.add("F1", f"{sid} eye_level", f"spec sets eye level of {spec['eye_level']['of']}; requirement asks for "
              f"{req['eye_level']['of']}", f"{rid} eye_level", origin="camera-placement")
    when_t = {"start": [0.0], "end": [L], "key": [], "throughout": g.sample_times(0.0, L, max(a.step, 0.25))}
    for e in spec["framing"]:
        if e["moment"] == "key" and "at_s" in e:
            when_t["key"].append(float(e["at_s"]))
    cls_of = {"must": "F1", "should": "F4", "prefer": "F5"}
    for rc in req.get("required_content", []):
        subj, item = rc["subject"], f"{sid}/{rc['subject']}"
        times = []
        for wv in rc["when"]:
            times += when_t.get(wv, []) if isinstance(wv, str) else [float(wv)]
        if not times:
            R.unknown(item, f"times for {rc['when']}", f"{rid} required_content")
            continue
        for t in times:
            cam = make_cam(axes, camera_at(spec, t), w, h)
            P = scene.point_of(subj, t0b + t)
            if P is None:
                R.add(cls_of[rc["priority"]], item, f"required ({rc['priority']}) but absent/unknown at t={g.fmt(t, 1)} s",
                      f"{rid} required_content; CK-11.D2", origin="blocking")
                break
            occ = occluder(scene, cam.pos, P, t0b + t, subj) if subj in scene.chars else None
            if not cam.in_frame(P) or occ:
                R.add(cls_of[rc["priority"]], item, f"required {rc['part']} ({rc['priority']}) "
                      f"{'occluded by ' + occ if occ else 'outside frame'} at t={g.fmt(t, 1)} s",
                      f"{rid} required_content; CK-11.D2", origin="camera-placement",
                      fix="re-solve the camera against the requirement (camera.solve) within its stop condition")
                break
            if subj in scene.chars and rc.get("framing") not in (None, "any"):
                _, _, Z = cam.project(P)
                got = classify(h * Z / cam.f / scene.chars[subj].H, table)
                if got != rc["framing"]:
                    R.add(cls_of[rc["priority"]], item, f"requirement {rc['framing']}; set-up gives {got} at "
                          f"t={g.fmt(t, 1)} s", f"{rid} required_content; CK-12.D1", origin="camera-placement")
                    break
            st = scene.state(subj, t0b + t) if subj in scene.chars else None
            if st and rc.get("facing") not in (None, "any") and st.get("facing") is not None:
                fc, d = facing_class(axes, st["facing"], st["pos"], axes.ground(cam.pos))
                if fc != rc["facing"]:
                    R.add(cls_of[rc["priority"]], item, f"requirement facing {rc['facing']}; subject is {fc} "
                          f"({g.fmt(d, 0)} deg) at t={g.fmt(t, 1)} s", f"{rid} required_content (facing)",
                          origin="camera-placement", fix="move the camera around the subject")
                    break
    for m in req.get("must_be_absent", []):
        subj = m["subject"]
        for t in g.sample_times(0.0, L, a.step):
            cam = make_cam(axes, camera_at(spec, t), w, h)
            P = scene.point_of(subj, t0b + t)
            if P is not None and cam.in_frame(P) and (subj not in scene.chars or
                                                       occluder(scene, cam.pos, P, t0b + t, subj) is None):
                R.add(cls_of.get(m.get("priority", "must"), "F1"), f"{sid}/{subj}",
                      f"must be absent ({m['reason']}) but in frame at t={g.fmt(t, 1)} s", f"{rid} must_be_absent",
                      origin="camera-placement", fix="re-aim/re-place, or apply the requirement's stop condition")
                break
    sa = req.get("side_of_axis")
    if sa and sa["side"] != "either":
        A, B = (scene.point_of(x, t0b) for x in sa["axis"])
        if A is None or B is None:
            R.unknown(f"{sid} axis", f"positions of {sa['axis']}", "CK-17.D1")
        else:
            gA, gB, gC = axes.ground(A), axes.ground(B), axes.ground(tuple(spec["position_m"]))
            ab = axes.gvec((gB[0] - gA[0], gB[1] - gA[1]))
            ac = axes.gvec((gC[0] - gA[0], gC[1] - gA[1]))
            side = "right" if g.dot(axes.right_of(g.unit(ab)), ac) > 0 else "left"
            if side != sa["side"]:
                R.add("F1", f"{sid} axis", f"camera is {side} of {sa['axis'][0]}->{sa['axis'][1]}; requirement: "
                      f"{sa['side']}", "CK-17.D1 side of line", origin="camera-placement",
                      fix="move the camera to the required side or record a crossing technique (CK-17.D3)")


def check_gaze_and_separation(R, spec, scene, axes, sid, framed, w, h, t0b, L, moment_t, a):
    for cid in framed:
        worst = None
        for t in g.sample_times(0.0, L, a.step):
            st = scene.state(cid, t0b + t)
            if st is None:
                continue
            tgt = st.get("look_at_m") and tuple(st["look_at_m"]) or (st.get("look_at") and
                                                                   scene.point_of(st["look_at"], t0b + t))
            E = scene.point_of(cid, t0b + t)
            cam = make_cam(axes, camera_at(spec, t), w, h)
            if not tgt or E is None or not cam.in_frame(E):
                continue
            al = g.angle_between(g.sub(tgt, E), g.sub(cam.pos, E))
            if worst is None or al < worst[0]:
                worst = (al, t, st.get("look_at") or "point")
        if worst:
            R.note(f"{sid}/{cid}: min gaze-to-lens angle {g.fmt(worst[0], 1)} deg (target {worst[2]})")
            if worst[0] < a.gaze_lens_min_deg:
                R.add("F4", f"{sid}/{cid}", f"looks at {worst[2]} {g.fmt(worst[0], 1)} deg from the lens at "
                      f"t={g.fmt(worst[1], 1)} s", "CK-18.D2 gaze-to-lens (threshold project/provider-set; RM-C3)",
                      origin="camera-placement", fix="move the camera off the eyeline or move the target; "
                      "generators drift to lens gaze")
    req_sep = a.min_sep_frac
    for subj_a in framed:
        for subj_b in framed:
            if subj_a >= subj_b:
                continue
            ts = sorted({e["_t"] for e in moment_t.get(subj_a, []) + moment_t.get(subj_b, [])})
            for t in ts:
                cam = make_cam(axes, camera_at(spec, t), w, h)
                Pa, Pb = scene.point_of(subj_a, t0b + t), scene.point_of(subj_b, t0b + t)
                if Pa is None or Pb is None or not (cam.in_frame(Pa) and cam.in_frame(Pb)):
                    continue
                xa, _, Za = cam.project(Pa)
                xb, _, Zb = cam.project(Pb)
                sep = abs(xa - xb) / w
                near, far = sorted([Za, Zb])
                R.note(f"{sid} {subj_a}/{subj_b} t={g.fmt(t, 1)} s: separation {g.fmt(sep)} frame widths; "
                       f"F4 perspective ratio (equal-size heads) {g.fmt(far / near)}")
                if sep < req_sep:
                    R.add("F4", f"{sid} {subj_a}/{subj_b}", f"{g.fmt(sep)} frame widths apart at t={g.fmt(t, 1)} s",
                          "CK-09.D3 principal separation (threshold project-set; RM-B4)", origin="blocking",
                          fix="shift a mark or the camera laterally; check both still read")


# owner 2026-11-28: "the composition must not be symmetric; that comes from the angle of the camera: in a room or a
# corridor the camera stands off the middle and looks forward at a small angle to the walls"
SQUARE_ON_DEG, CENTRE_BAND, CENTRE_MIN_DEG = 5.0, 0.15, 12.0


def check_composition(R, spec, scene, axes, sid):
    rooms = (scene.b.get("environment") or {}).get("rooms") or []
    if not rooms:
        R.note(f"{sid} composition: no room outline in the blocking (environment.rooms); symmetry not checked")
        return
    # rooms are rectangles on the ground plane, in the blocking's ground coordinates (Axes.ground order); the look
    # direction is the yaw through the declared axes, so any up axis and yaw convention measures the same picture
    x, y = axes.ground(tuple(float(v) for v in spec["position_m"]))
    inside = [r for r in rooms if r["rect_m"][0] <= x <= r["rect_m"][2] and r["rect_m"][1] <= y <= r["rect_m"][3]]
    room = min(inside, key=lambda r: (r["rect_m"][2] - r["rect_m"][0]) * (r["rect_m"][3] - r["rect_m"][1]), default=None)
    yaw = float((spec.get("orientation_deg") or {}).get("yaw", 0.0))
    h = axes.heading(yaw)
    dx, dy = (h[i] for i in axes.ground_idx)
    a = math.degrees(math.atan2(dy, dx)) % 90.0
    wall = min(a, 90.0 - a)                       # 0 = square-on to the walls (parallel or perpendicular)
    off = None
    if room:
        x0, y0, x1, y1 = room["rect_m"]
        if x1 > x0 and y1 > y0:
            off = abs(y - (y0 + y1) / 2) / ((y1 - y0) / 2) if abs(dx) >= abs(dy) else abs(x - (x0 + x1) / 2) / ((x1 - x0) / 2)
    R.note(f"{sid} composition: {wall:.1f} deg to the walls" + (f", {off:.2f} of the half-width off the centre line of "
                                                                f"{room['id']}" if room else ", outside every room outline"))
    why = None
    if wall < SQUARE_ON_DEG:
        why = f"square-on to the walls ({wall:.1f} deg)"
    elif off is not None and off < CENTRE_BAND and wall < CENTRE_MIN_DEG:
        why = f"on the centre line of {room['id']} ({off:.2f}) looking nearly along it ({wall:.1f} deg)"
    if why and not (spec.get("composition") or {}).get("symmetric"):
        R.add("F1", f"{sid} composition", f"symmetric picture: {why}", "owner 2026-11-28 (asymmetric composition; CK-14)",
              origin="camera-placement", fix="turn the camera a few degrees off the walls and move it off the centre "
              "line, or record the decision in composition.symmetric")


def check_dof(R, spec, scene, axes, sid, t0b):
    fo = spec.get("focus")
    if not fo or not fo.get("sharp_subjects"):
        # owner 2026-11-28: a frame without a stated focus band leaves the generation spec and the prompt guessing
        # what is sharp; a close shot described with a sharp set behind it made the generator pull the camera back
        R.unknown(f"{sid} focus", "focus band (sharp_subjects, distance_m, f_number, coc_mm)",
                  "CK-14.D5 (F8): state what is sharp before any frame is generated")
        return
    need = [k for k in ("distance_m", "f_number", "coc_mm") if k not in fo]
    if need:
        R.unknown(f"{sid} focus", ", ".join(need), "CK-14.D5 (F8 needs f, N, D and a stated c)")
        return
    f, N, c, D = spec["focal_length_mm"] / 1000.0, fo["f_number"], fo["coc_mm"] / 1000.0, fo["distance_m"]
    Hh = f * f / (N * c) + f
    Dn = D * (Hh - f) / (Hh + D - 2 * f)
    Df = D * (Hh - f) / (Hh - D) if D < Hh else math.inf
    R.note(f"F8 hyperfocal {g.fmt(Hh)} m; focus {D} m: near {g.fmt(Dn)} m, far "
           f"{'inf' if Df == math.inf else g.fmt(Df)} m")
    bg = fo.get("background_m")         # the set behind the subject: what the prompt may describe sharply
    if isinstance(bg, (int, float)) and bg > f:
        blur = f * f * abs(bg - D) / (N * bg * (D - f)) / c
        look = "sharp" if blur <= 1 else "slight" if blur <= 3 else "soft"
        R.note(f"F8 background at {g.fmt(bg)} m: blur {blur:.1f}·c ({look}); describe it only as {look}")
        if look != "sharp" and fo.get("background_described_sharp"):
            R.add("F1", f"{sid} focus/background", f"background at {g.fmt(bg)} m is {look} at f/{N} but the shot "
                  "describes it sharp", "CK-14.D5 (F8)", origin="camera-placement",
                  fix="describe the subject and what they touch; the set behind is soft shapes")
    cam_pos = tuple(spec["position_m"])
    for s in fo["sharp_subjects"]:
        P = scene.point_of(s, t0b)
        if P is None:
            R.unknown(f"{sid} focus/{s}", "subject position", "CK-14.D5")
            continue
        d = g.norm(g.sub(P, cam_pos))
        if not (Dn - 1e-3 <= d <= Df + 1e-3):
            R.add("F1", f"{sid} focus/{s}", f"at {g.fmt(d)} m, outside DoF {g.fmt(Dn)}-"
                  f"{'inf' if Df == math.inf else g.fmt(Df)} m (f/{N}, c={fo['coc_mm']} mm)", "CK-14.D5 (F8)",
                  origin="camera-placement", fix="stop down, move focus, re-stage depth, or drop the 'both sharp' claim")


def check_movement(R, spec, scene, axes, sid, w, h, t0b, L, moment_t):
    mv = spec.get("movement") or {}
    typ = mv.get("type", "static")
    keys = sorted(mv.get("keyframes") or [], key=lambda k: k["t_s"])
    mot = mv.get("motivation") or (spec.get("motivation") or {}).get("movement")
    item = f"{sid} movement"
    if typ != "static" and not mot:
        R.add("F4", item, f"{typ} without a stated motivation", "CK-15.D1 move record", origin="camera-placement",
              fix="name the character, action or beat the move follows, or lock off")
    if typ == "static" and keys:
        moved = any(camera_at(spec, k["t_s"]) != camera_at(spec, 0.0) for k in keys)
        if moved:
            R.add("F1", item, "type static but keyframes change the camera", "CK-15.D1", origin="camera-placement")
    if not keys:
        return
    states = [(k["t_s"], camera_at(spec, k["t_s"])) for k in keys]
    trans = max(g.norm(g.sub(s["pos"], states[0][1]["pos"])) for _, s in states)
    zoom = max(abs(s["f"] - states[0][1]["f"]) for _, s in states)
    rot_types, trans_types = {"pan", "tilt", "pan_tilt", "roll"}, {"dolly", "track", "pedestal", "crane", "orbit"}
    if typ in rot_types and trans > 0.01:
        R.add("F1", item, f"labelled {typ} but the camera translates {g.fmt(trans)} m (parallax)", "CK-15.D2",
              origin="camera-placement", fix="relabel as a compound move or remove the translation")
    if typ in trans_types and trans <= 0.01:
        R.add("F1", item, f"labelled {typ} but no translation", "CK-15.D2", origin="camera-placement")
    if typ == "zoom" and (trans > 0.01 or zoom == 0):
        R.add("F1", item, "labelled zoom but focal length constant or camera translates", "CK-15.D2",
              origin="camera-placement")
    corr = mv.get("corrects", "")
    if corr:
        vertical = any(w_ in corr.lower() for w_ in ("vertical", "head", "top", "bottom", "headroom", "crop"))
        yaw_change = max(abs(s["o"]["yaw"] - states[0][1]["o"]["yaw"]) for _, s in states)
        pitch_change = max(abs(s["o"]["pitch"] - states[0][1]["o"]["pitch"]) for _, s in states)
        hchange = max(abs(axes.height(s["pos"]) - axes.height(states[0][1]["pos"])) for _, s in states)
        if vertical and yaw_change > 0.5 and pitch_change < 0.5 and hchange < 0.01:
            R.add("F1", item, f"corrective move for '{corr}' changes yaw {g.fmt(yaw_change, 1)} deg only",
                  "CK-15.D3; RQ-33 camera fix on the defect's axis", origin="camera-placement",
                  fix="a vertical defect needs tilt (pitch) or pedestal (height), not pan")
    lim = mv.get("limits") or {}
    for (ta, sa), (tb, sb) in zip(states, states[1:]):
        dt = tb - ta
        if dt <= 0:
            continue
        v = g.norm(g.sub(sb["pos"], sa["pos"])) / dt
        om = max(abs(sb["o"][k] - sa["o"][k]) for k in ("yaw", "pitch", "roll")) / dt
        if lim.get("max_speed_mps") and v > lim["max_speed_mps"] and not mv.get("non_physical"):
            R.add("F1", item, f"{g.fmt(v)} m/s between {ta}-{tb} s > rig limit {lim['max_speed_mps']}",
                  "CK-15.D2 physical plausibility", origin="camera-placement", fix="lengthen the move or change rig")
        if lim.get("max_angular_speed_dps") and om > lim["max_angular_speed_dps"] and not mv.get("non_physical"):
            R.add("F1", item, f"{g.fmt(om, 1)} deg/s between {ta}-{tb} s > limit {lim['max_angular_speed_dps']}",
                  "CK-15.D2 physical plausibility", origin="camera-placement", fix="slow the move")
    if typ == "dolly_zoom":
        subj = next((s for s in moment_t if s in scene.chars), None)
        ratios = []
        for t, s in states:
            P = scene.point_of(subj, t0b + t) if subj else None
            if P is not None:
                ratios.append(s["f"] / g.norm(g.sub(P, s["pos"])))
        if len(ratios) >= 2 and (max(ratios) - min(ratios)) / max(ratios) > 0.05:
            R.add("F1", item, f"f/D varies {g.fmt(min(ratios), 1)}-{g.fmt(max(ratios), 1)} mm/m: framing not held",
                  "ck-optics-perspective F7 (f2 = f1 D2/D1)", origin="camera-placement",
                  fix="set each key's focal length to f1 x D/D1")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
