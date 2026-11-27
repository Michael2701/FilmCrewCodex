"""Shared geometry for the fcc-previs-spatial validators (stdlib only, read-only on inputs).

Implements the axis convention of the camera_spec / blocking schemas, the rectilinear camera model of
ck-optics-perspective (F1, F2, F6), simplified character bodies (vertical discs with pose heights from the
blocking's canon numbers), door leaves as rotating segments, and the fcc-findings line format.

What a pass built on this module does not prove: anything about real meshes (bodies are discs, furniture is
axis-aligned boxes), lens distortion, focus breathing, the look of the frame, or performance. It is arithmetic
on the declared data; if the data is wrong, the pass is wrong.
"""

from __future__ import annotations

import importlib
import importlib.util
import json
import math
from pathlib import Path
from typing import Any

Vec = tuple[float, float, float]
AXIS_VEC: dict[str, Vec] = {"+X": (1, 0, 0), "-X": (-1, 0, 0), "+Y": (0, 1, 0), "-Y": (0, -1, 0),
                            "+Z": (0, 0, 1), "-Z": (0, 0, -1)}
STANDING_POSES = {"standing", "walking"}


class UsageError(Exception):
    """Input cannot be interpreted (exit 2)."""


# ---------------------------------------------------------------- vectors
def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def mul(a, s):
    return tuple(x * s for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def norm(a):
    return math.sqrt(dot(a, a))


def unit(a):
    n = norm(a)
    return mul(a, 1.0 / n) if n else a


def angle_between(a, b) -> float:
    na, nb = norm(a), norm(b)
    if not na or not nb:
        return 0.0
    c = max(-1.0, min(1.0, dot(a, b) / (na * nb)))
    return math.degrees(math.acos(c))


def lerp(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def lerp_angle(a: float, b: float, u: float) -> float:
    d = (b - a + 180.0) % 360.0 - 180.0
    return a + d * u


# ---------------------------------------------------------------- loading
def load(path: str) -> Any:
    p = Path(path)
    if not p.is_file():
        raise UsageError(f"file not found: {path}")
    text = p.read_text(encoding="utf-8")
    if p.suffix.lower() in (".yaml", ".yml"):
        if importlib.util.find_spec("yaml") is None:
            raise UsageError("YAML input needs PyYAML; pass the same structure as JSON instead")
        return importlib.import_module("yaml").safe_load(text)
    try:
        return json.loads(text)
    except json.JSONDecodeError as e:
        raise UsageError(f"{path}: invalid JSON ({e})") from e


# ---------------------------------------------------------------- axes
class Axes:
    """World convention: up axis, handedness, yaw zero axis and positive direction (schema $defs/axes)."""

    KEYS = ("up", "handedness", "yaw_zero_axis", "yaw_positive_toward", "roll_positive")

    def __init__(self, d: dict):
        if not isinstance(d, dict):
            raise UsageError("axes block missing")
        missing = [k for k in self.KEYS if k not in d]
        if missing:
            raise UsageError(f"axes block lacks {missing}: an unstated convention cannot be computed")
        if d["up"] not in ("+Z", "+Y"):
            raise UsageError("axes.up must be +Z or +Y")
        self.raw = d
        self.up: Vec = AXIS_VEC[d["up"]]
        self.up_idx = 2 if d["up"] == "+Z" else 1
        self.ground_idx = [i for i in range(3) if i != self.up_idx]
        self.hand = 1.0 if d["handedness"] == "right" else -1.0
        self.a = AXIS_VEC[d["yaw_zero_axis"]]
        self.b = AXIS_VEC[d["yaw_positive_toward"]]
        if dot(self.a, self.up) or dot(self.b, self.up) or dot(self.a, self.b):
            raise UsageError("yaw axes must be two different ground-plane axes, not up/down or opposite")
        self.roll_sign = 1.0 if d["roll_positive"] == "clockwise_from_behind" else -1.0
        self.floor = float(d.get("floor_height_m", 0.0))

    def same_as(self, other: "Axes") -> bool:
        keys = self.KEYS + ("floor_height_m",)
        return all(self.raw.get(k, 0 if k == "floor_height_m" else None) ==
                   other.raw.get(k, 0 if k == "floor_height_m" else None) for k in keys)

    def heading(self, deg: float) -> Vec:
        r = math.radians(deg)
        return add(mul(self.a, math.cos(r)), mul(self.b, math.sin(r)))

    def yaw_of(self, v: Vec) -> float:
        return math.degrees(math.atan2(dot(v, self.b), dot(v, self.a)))

    def right_of(self, heading: Vec) -> Vec:
        return mul(cross(heading, self.up), self.hand)

    def world(self, g: list | tuple, height: float) -> Vec:
        p = [0.0, 0.0, 0.0]
        p[self.ground_idx[0]] = float(g[0])
        p[self.ground_idx[1]] = float(g[1])
        p[self.up_idx] = self.floor + float(height)
        return tuple(p)

    def gvec(self, dg) -> Vec:
        """World direction vector (no up component) from a ground-plane delta [g1, g2]."""
        v = [0.0, 0.0, 0.0]
        v[self.ground_idx[0]] = float(dg[0])
        v[self.ground_idx[1]] = float(dg[1])
        return tuple(v)

    def ground(self, p: Vec) -> tuple[float, float]:
        return (p[self.ground_idx[0]], p[self.ground_idx[1]])

    def height(self, p: Vec) -> float:
        return p[self.up_idx] - self.floor

    def ground_dir(self, deg: float) -> tuple[float, float]:
        return self.ground(self.heading(deg))

    def pan_right_sign(self, yaw: float) -> float:
        """+1 if increasing yaw turns the camera to its right, else -1."""
        return 1.0 if dot(self.heading(yaw + 90.0), self.right_of(self.heading(yaw))) > 0 else -1.0


# ---------------------------------------------------------------- camera
class Camera:
    def __init__(self, axes: Axes, pos: Vec, yaw: float, pitch: float, roll: float, f_mm: float,
                 w_mm: float, h_mm: float):
        self.axes, self.pos, self.f, self.w, self.h = axes, pos, f_mm, w_mm, h_mm
        self.yaw, self.pitch, self.roll = yaw, pitch, roll
        fh = axes.heading(yaw)
        p = math.radians(pitch)
        fwd = add(mul(fh, math.cos(p)), mul(axes.up, math.sin(p)))
        upc = sub(mul(axes.up, math.cos(p)), mul(fh, math.sin(p)))
        right = axes.right_of(fh)
        r = math.radians(roll) * axes.roll_sign
        self.fwd = fwd
        self.up = add(mul(upc, math.cos(r)), mul(right, math.sin(r)))
        self.right = sub(mul(right, math.cos(r)), mul(upc, math.sin(r)))

    def cam_coords(self, P: Vec) -> Vec:
        d = sub(P, self.pos)
        return (dot(d, self.right), dot(d, self.up), dot(d, self.fwd))

    def project(self, P: Vec):
        """F6: returns (x_mm, y_mm, Z_m); x right, y up on the image plane. None for x,y if behind."""
        X, Y, Z = self.cam_coords(P)
        if Z <= 1e-6:
            return None, None, Z
        return self.f * X / Z, self.f * Y / Z, Z

    def in_frame(self, P: Vec, margin: float = 0.0) -> bool:
        x, y, Z = self.project(P)
        return x is not None and abs(x) <= self.w / 2 * (1 - margin) and abs(y) <= self.h / 2 * (1 - margin)


def active_dims(spec: dict) -> tuple[float, float, str]:
    """Active image width/height on the sensor (mm) from sensor size, fit and picture aspect (F1)."""
    s = spec.get("sensor") or {}
    res = spec.get("resolution") or {}
    if "fit" not in s:
        raise KeyError("sensor.fit")
    for k in ("width_mm", "height_mm"):
        if k not in s:
            raise KeyError(f"sensor.{k}")
    if "width_px" not in res or "height_px" not in res:
        raise KeyError("resolution")
    aspect = res["width_px"] / res["height_px"]
    w = s["width_mm"] * s.get("squeeze", 1.0)
    if s["fit"] == "horizontal":
        return w, w / aspect, "horizontal"
    h = s["height_mm"]
    return h * aspect, h, "vertical"


def fov_deg(dim_mm: float, f_mm: float) -> float:
    return math.degrees(2 * math.atan(dim_mm / (2 * f_mm)))


# ---------------------------------------------------------------- 2D helpers
def dist_point_segment(p, a, b) -> float:
    ab = (b[0] - a[0], b[1] - a[1])
    ap = (p[0] - a[0], p[1] - a[1])
    L2 = ab[0] ** 2 + ab[1] ** 2
    u = 0.0 if L2 == 0 else max(0.0, min(1.0, (ap[0] * ab[0] + ap[1] * ab[1]) / L2))
    q = (a[0] + ab[0] * u, a[1] + ab[1] * u)
    return math.hypot(p[0] - q[0], p[1] - q[1])


def rect_penetration(p, r: float, lo, hi) -> float:
    """How deep a disc (centre p, radius r) reaches into the rectangle [lo, hi]; <= 0 means clear."""
    inside = lo[0] <= p[0] <= hi[0] and lo[1] <= p[1] <= hi[1]
    if inside:
        return r + min(p[0] - lo[0], hi[0] - p[0], p[1] - lo[1], hi[1] - p[1])
    dx = max(lo[0] - p[0], 0.0, p[0] - hi[0])
    dy = max(lo[1] - p[1], 0.0, p[1] - hi[1])
    return r - math.hypot(dx, dy)


def segment_hits_box(a: Vec, b: Vec, lo: Vec, hi: Vec) -> float | None:
    """Slab test: fraction u in (0, 1) where segment a->b first enters the box, or None."""
    t0, t1 = 0.0, 1.0
    for i in range(3):
        d = b[i] - a[i]
        if abs(d) < 1e-12:
            if a[i] < lo[i] or a[i] > hi[i]:
                return None
            continue
        u1, u2 = (lo[i] - a[i]) / d, (hi[i] - a[i]) / d
        if u1 > u2:
            u1, u2 = u2, u1
        t0, t1 = max(t0, u1), min(t1, u2)
        if t0 > t1:
            return None
    return t0 if t0 > 1e-6 else None


# ---------------------------------------------------------------- scene / blocking model
class Character:
    def __init__(self, d: dict):
        self.d = d
        self.id = d["id"]
        self.H = float(d["height_m"])
        self.eye = d.get("eye_height_m") or {}
        self.seated_eye = d.get("seated_eye_above_seat_m")
        self.head_above_eye = d.get("head_top_above_eye_m")
        self.shoulder = d.get("shoulder_height_m") or {}
        self.seated_shoulder = d.get("seated_shoulder_above_seat_m")
        self.reach = d.get("arm_reach_m")
        body = d.get("body") or {}
        self.shoulder_w = body.get("shoulder_width_m")
        self.depth = body.get("depth_m")
        self.knee_fwd = body.get("seated_knee_forward_m", 0.30 * self.H)  # [PK] buttock-knee ~0.35 H
        self.source = d.get("source", "unknown")

    @property
    def radius(self):
        if self.shoulder_w is None or self.depth is None:
            return None
        return max(self.shoulder_w, self.depth) / 2.0

    def eye_height(self, pose: str, seat_h: float | None):
        if pose in STANDING_POSES:
            return self.eye.get("standing")
        if pose == "seated":
            return None if seat_h is None or self.seated_eye is None else seat_h + self.seated_eye
        return self.eye.get(pose)

    def head_top(self, pose: str, seat_h: float | None):
        e = self.eye_height(pose, seat_h)
        return None if e is None or self.head_above_eye is None else e + self.head_above_eye

    def shoulder_height(self, pose: str, seat_h: float | None):
        if pose in STANDING_POSES:
            return self.shoulder.get("standing")
        if pose == "seated":
            return None if seat_h is None or self.seated_shoulder is None else seat_h + self.seated_shoulder
        return self.shoulder.get(pose)


class Scene:
    """Blocking + environment snapshot, evaluated at any time t (blocking seconds)."""

    def __init__(self, b: dict):
        if not isinstance(b, dict) or b.get("schema") != "fcc.blocking@1":
            raise UsageError("blocking: schema must be fcc.blocking@1")
        self.b = b
        self.axes = Axes(b.get("axes"))
        self.duration = float(b.get("duration_s", 0.0))
        self.chars = {c["id"]: Character(c) for c in b.get("characters", [])}
        env = b.get("environment") or {}
        self.obstacles = {o["id"]: o for o in env.get("obstacles", [])}
        self.doors = {d["id"]: d for d in env.get("doors", [])}
        self.marks = {m["id"]: m["position_m"] for m in b.get("marks", []) or []}
        self.tracks: dict[str, list] = {}
        for tr in b.get("tracks", []):
            if tr["character"] not in self.chars:
                raise UsageError(f"track for unknown character {tr['character']!r}")
            keys = sorted(tr["keys"], key=lambda k: k["t_s"])
            for k in keys:
                if "position_m" not in k and k.get("mark") not in self.marks:
                    raise UsageError(f"{tr['character']} key t={k['t_s']}: needs position_m or a known mark")
            self.tracks[tr["character"]] = keys
        self.door_keys = {ds["door"]: sorted(ds["keys"], key=lambda k: k["t_s"]) for ds in b.get("door_states", [])}
        for did in self.door_keys:
            if did not in self.doors:
                raise UsageError(f"door_states for unknown door {did!r}")

    def key_pos(self, k: dict):
        return tuple(k["position_m"]) if "position_m" in k else tuple(self.marks[k["mark"]])

    def seat_height(self, seat_id):
        o = self.obstacles.get(seat_id) if seat_id else None
        return None if o is None else o.get("seat_height_m")

    def state(self, cid: str, t: float):
        keys = self.tracks.get(cid)
        if not keys or t < keys[0]["t_s"] - 1e-9:
            return None
        last = keys[-1]
        if t >= last["t_s"]:
            if last.get("exits") and t > last["t_s"] + 1e-9:
                return None
            return self._from_key(last, ignore={last.get("seat")} if last.get("pose") == "seated" else set())
        for k0, k1 in zip(keys, keys[1:]):
            if k0["t_s"] <= t < k1["t_s"]:
                span = k1["t_s"] - k0["t_s"]
                u = 0.0 if span <= 0 else (t - k0["t_s"]) / span
                pos = lerp(self.key_pos(k0), self.key_pos(k1), u)
                ignore = set()
                if k1.get("pose") == "seated" and k1.get("seat"):
                    ignore.add(k1["seat"])
                if k0.get("pose") == "seated" and k0.get("seat"):
                    ignore.add(k0["seat"])
                facing = None
                if "facing_deg" in k0 and "facing_deg" in k1:
                    facing = lerp_angle(k0["facing_deg"], k1["facing_deg"], u)
                elif "facing_deg" in k0:
                    facing = k0["facing_deg"]
                st = self._from_key(k0, ignore)
                st.update(pos=pos, facing=facing, moving=self.key_pos(k0) != self.key_pos(k1),
                          next_pose=k1.get("pose"))
                return st
        return None

    def _from_key(self, k: dict, ignore: set):
        return {"pos": self.key_pos(k), "pose": k["pose"], "seat": k.get("seat"), "facing": k.get("facing_deg"),
                "look_at": k.get("look_at"), "look_at_m": k.get("look_at_m"), "ignore": {i for i in ignore if i},
                "moving": False, "next_pose": None}

    def door_angle(self, did: str, t: float):
        keys = self.door_keys.get(did)
        if not keys:
            return None
        if t <= keys[0]["t_s"]:
            return float(keys[0]["open_deg"])
        for k0, k1 in zip(keys, keys[1:]):
            if k0["t_s"] <= t <= k1["t_s"]:
                span = k1["t_s"] - k0["t_s"]
                u = 0.0 if span <= 0 else (t - k0["t_s"]) / span
                return k0["open_deg"] + (k1["open_deg"] - k0["open_deg"]) * u
        return float(keys[-1]["open_deg"])

    def door_leaf(self, did: str, open_deg: float):
        d = self.doors[did]
        h = tuple(d["hinge_point"])
        l = tuple(d["latch_point"])
        width = math.hypot(l[0] - h[0], l[1] - h[1])
        h3 = self.axes.world(h, 0.0)
        l3 = self.axes.world(l, 0.0)
        closed = self.axes.yaw_of(sub(l3, h3))
        sign = 1.0 if d["swing_sign"] == "positive" else -1.0
        heading = closed + sign * open_deg
        g = self.axes.ground_dir(heading)
        return h, (h[0] + g[0] * width, h[1] + g[1] * width), width, heading

    def point_of(self, target: str, t: float, part: str = "eye"):
        """World point for a gaze/target id: character eye, obstacle top centre, or mark at 1.0 m."""
        if target in self.chars:
            st = self.state(target, t)
            if st is None:
                return None
            c = self.chars[target]
            sh = self.seat_height(st["seat"])
            h = c.eye_height(st["pose"], sh) if part == "eye" else c.head_top(st["pose"], sh)
            return None if h is None else self.axes.world(st["pos"], h)
        if target in self.obstacles:
            o = self.obstacles[target]
            c = lerp(tuple(o["bounds_min"]), tuple(o["bounds_max"]), 0.5)
            return c
        if target in self.marks:
            return self.axes.world(self.marks[target], 1.0)
        return None


def sample_times(t0: float, t1: float, step: float, extra=()) -> list[float]:
    ts = set()
    n = max(1, int(math.ceil((t1 - t0) / step - 1e-9)))
    for i in range(n + 1):
        ts.add(round(min(t1, t0 + i * step), 6))
    for e in extra:
        if t0 - 1e-9 <= e <= t1 + 1e-9:
            ts.add(round(e, 6))
    return sorted(ts)


# ---------------------------------------------------------------- findings
class Report:
    """Collects fcc-findings lines; verdict PASS / FAIL / UNKNOWN (fcc-findings)."""

    def __init__(self, tool: str):
        self.tool = tool
        self.lines: list[tuple[str, str]] = []
        self.info: list[str] = []
        self._seen: set = set()

    def add(self, cls: str, item: str, evidence: str, rule: str, origin: str | None = None, fix: str | None = None):
        key = (cls, item, rule, evidence)
        if key in self._seen:
            return
        self._seen.add(key)
        line = f"{cls} | {item} | {evidence} | {rule}"
        if origin:
            line += f" | origin={origin}"
        if fix:
            line += f" | fix={fix}"
        self.lines.append((cls, line))

    def unknown(self, item: str, missing: str, rule: str):
        self.add("UNKNOWN", item, f"missing {missing}", rule)

    def note(self, text: str):
        self.info.append(text)

    @property
    def verdict(self) -> str:
        classes = {c for c, _ in self.lines}
        if classes & {"F1", "F2", "F3"}:
            return "FAIL"
        if "UNKNOWN" in classes:
            return "UNKNOWN"
        return "PASS"

    def emit(self, not_proved: str) -> int:
        for i in self.info:
            print(f"INFO  {i}")
        order = {"F1": 0, "F2": 1, "F3": 2, "UNKNOWN": 3, "F4": 4, "F5": 5}
        for _, line in sorted(self.lines, key=lambda x: order.get(x[0], 9)):
            print(line)
        print(f"VERDICT: {self.verdict}")
        print(f"A pass does not prove: {not_proved}")
        return 0 if self.verdict == "PASS" else 1


def fmt(v: float, nd: int = 2) -> str:
    return f"{v:.{nd}f}"
