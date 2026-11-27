#!/usr/bin/env python3
"""blocking_check: physical feasibility of a blocking over time (mock of `blocking.validate`).

Usage:
  python3 blocking_check.py BLOCKING [--step S] [--door-step-deg D] [--touch-tol 0.03] [--max-speed 2.0]
Input: JSON, or YAML when PyYAML is installed (schema blocking). --step/--door-step-deg default to the blocking's
validation_depth, else 0.1 s and 2 deg.

2D/2.5D checks (CK-09.D2, RQ-04, RM-B1-B3, RM-D1): body discs vs each other and vs obstacle boxes (only boxes whose
height span meets the body); seated knees (disc ahead of the seat) vs tables with declared knee clearance; door leaves
as rotating segments, including the swept arc while a door moves; reach from the shoulder to every interaction
target (door handles follow the leaf); a seated pose needs a declared seat under the body; no travel while seated or
kneeling; travel speed vs a plausible limit; unknown body or pose data -> UNKNOWN, never PASS (RQ-02).

Exit: 0 = PASS (F4 notes may print), 1 = FAIL or UNKNOWN, 2 = usage error.

Limits (what a pass does not prove): bodies are vertical discs (arms, bags, a stooping torso and swinging legs are not
modelled), furniture is axis-aligned boxes, collisions are sampled, not continuous; reach ignores leaning, posture and
force (a door that is reachable may still be too heavy to move from that grip); soft or decorative geometry is only
what the snapshot declares. A pass here means the next validation depth (posed proxies, then meshes, then the
dressed set) is worth running; it is not approval of the staging (EXP: cylinder passes were later failed at mesh level).
"""

from __future__ import annotations

import argparse
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _fccgeom as g  # noqa: E402

KNEE_R = 0.08
NOT_PROVED = ("mesh-level collisions (bodies are discs, furniture boxes), arms, props in hand, leaning or stooping "
              "bodies, door force, comfort or naturalness of the movement, or that the staging serves the scene.")


class Episodes:
    """Merge consecutive sampled defects into one finding per (kind, a, b)."""

    def __init__(self):
        self.e: dict[tuple, list] = {}

    def hit(self, key, t, depth):
        cur = self.e.get(key)
        if cur is None:
            self.e[key] = [t, t, depth]
        else:
            cur[1] = t
            cur[2] = max(cur[2], depth)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("blocking")
    ap.add_argument("--step", type=float)
    ap.add_argument("--door-step-deg", type=float)
    ap.add_argument("--touch-tol", type=float, default=0.03, help="overlap counted as touch, not collision (m)")
    ap.add_argument("--max-speed", type=float, default=2.0, help="default travel-speed limit, m/s (project-set)")
    a = ap.parse_args(argv)
    try:
        raw = g.load(a.blocking)
        scene = g.Scene(raw)
    except (g.UsageError, KeyError, TypeError) as e:
        print(f"usage error: {e}", file=sys.stderr)
        return 2
    vd = raw.get("validation_depth") or {}
    step = a.step or vd.get("sample_step_s") or 0.1
    dstep = a.door_step_deg or vd.get("door_step_deg") or 2.0
    return run(scene, raw, step, dstep, a)


def run(scene: g.Scene, raw: dict, step: float, dstep: float, a) -> int:
    R = g.Report("blocking_check")
    bid = raw.get("id", "blocking")
    R.note(f"axes: {scene.axes.raw.get('description')}; sample step {step} s, door step {dstep} deg; "
           f"depth level {(raw.get('validation_depth') or {}).get('level', 'discs_and_doors')}")
    for cid, c in scene.chars.items():
        if c.radius is None:
            R.unknown(f"{bid}/{cid}", "body.shoulder_width_m/depth_m", "CK-09.D2 (bodies, not points)")
        if cid not in scene.tracks:
            R.note(f"{cid} has no track (not on stage in this segment)")
    check_keys(R, scene, bid, a)
    for did in scene.doors:
        if did not in scene.door_keys:
            R.unknown(f"{bid}/{did}", "door state over time (door_states)", "CK-09.D2; RQ-07 practical/door states")
    extra = [k["t_s"] for ks in scene.tracks.values() for k in ks] + \
            [k["t_s"] for ks in scene.door_keys.values() for k in ks] + [i["t_s"] for i in raw.get("interactions", [])]
    ts = g.sample_times(0.0, scene.duration, step, extra)
    ep = Episodes()
    prev = None
    for t in ts:
        states = {cid: scene.state(cid, t) for cid in scene.tracks}
        states = {k: v for k, v in states.items() if v is not None}
        bodies(scene, states, t, ep, a)
        doors(scene, states, t, prev, ep, dstep, a)
        prev = t
    for (kind, x, y), (tf, tl, depth) in sorted(ep.e.items(), key=lambda kv: kv[1][0]):
        when = f"t={g.fmt(tf, 1)}-{g.fmt(tl, 1)} s" if tl > tf else f"t={g.fmt(tf, 1)} s"
        if kind == "body":
            R.add("F1", f"{bid}/{x}+{y}", f"bodies overlap {g.fmt(depth)} m at {when}", "CK-09.D2 body vs body",
                  origin="blocking", fix=f"re-time or re-route one path by >= {g.fmt(depth + a.touch_tol)} m "
                                         "(directing intent first), then re-run")
        elif kind == "obstacle":
            R.add("F1", f"{bid}/{x}", f"body enters {y} by {g.fmt(depth)} m at {when}", "CK-09.D2 body vs set "
                  "(RM-B2)", origin="blocking", fix=f"move the mark/path >= {g.fmt(depth)} m clear of {y}, or ask "
                  "production design whether the object can move")
        elif kind == "knee":
            R.add("F1", f"{bid}/{x}", f"seated knees enter {y} by {g.fmt(depth)} m at {when}",
                  "CK-09.D2 seated clearance", origin="blocking",
                  fix=f"move the seat back {g.fmt(depth)} m or declare/verify knee clearance under {y}")
        elif kind == "door":
            R.add("F1", f"{bid}/{x}", f"inside the leaf of {y} (overlap {g.fmt(depth)} m) at {when}",
                  "CK-09.D2 door sweep (RM-B3)", origin="blocking",
                  fix=f"move the body out of {y}'s swing arc before it moves, or re-time the door")
    check_interactions(R, scene, raw, bid)
    return R.emit(NOT_PROVED)


def check_keys(R, scene, bid, a):
    for cid, keys in scene.tracks.items():
        c = scene.chars[cid]
        vmax = c.d.get("max_speed_mps", a.max_speed)
        for k in keys:
            item = f"{bid}/{cid} t={g.fmt(k['t_s'], 1)}s"
            if k["pose"] == "seated":
                seat = scene.obstacles.get(k.get("seat")) if k.get("seat") else None
                if seat is None or "seat_height_m" not in seat:
                    R.add("F1", item, f"seated without a declared seat ({k.get('seat') or 'none'})",
                          "CK-09.D2 seated pose needs a seat", origin="blocking",
                          fix="name the seat object (with seat_height_m) or change the pose")
                else:
                    p = scene.key_pos(k)
                    lo, hi = scene.axes.ground(tuple(seat["bounds_min"])), scene.axes.ground(tuple(seat["bounds_max"]))
                    if g.rect_penetration(p, 0.0, lo, hi) < -0.10:
                        R.add("F1", item, f"seated but {g.fmt(-g.rect_penetration(p, 0.0, lo, hi))} m from seat "
                              f"{seat['id']}", "CK-09.D2 seated contact", origin="blocking",
                              fix=f"put the mark on {seat['id']}'s seat footprint")
            if c.eye_height(k["pose"], scene.seat_height(k.get("seat"))) is None:
                R.unknown(item, f"canon eye height for pose {k['pose']}", "CK-13.D1 pose heights (RM-H2)")
        for k0, k1 in zip(keys, keys[1:]):
            d = math.dist(scene.key_pos(k0), scene.key_pos(k1))
            dt = k1["t_s"] - k0["t_s"]
            item = f"{bid}/{cid} t={g.fmt(k0['t_s'], 1)}-{g.fmt(k1['t_s'], 1)}s"
            if d > 0.05 and k0["pose"] in ("seated", "kneeling", "lying") and k1["pose"] == k0["pose"]:
                R.add("F1", item, f"travels {g.fmt(d)} m while {k0['pose']}", "CK-09.D2 physical plausibility",
                      origin="blocking", fix="add a stand-up key before the move")
            if dt <= 0:
                if d > 0.05:
                    R.add("F1", item, f"teleports {g.fmt(d)} m in zero time", "CK-09.D2", origin="blocking")
                continue
            v = d / dt
            if v > vmax:
                R.add("F4", item, f"{g.fmt(v)} m/s over {g.fmt(d)} m (limit {vmax}, project-set)",
                      "CK-09.D2 timing plausibility; CK-31 natural behaviour", origin="blocking",
                      fix="lengthen the move or state that the character runs")


def bodies(scene, states, t, ep, a):
    ax = scene.axes
    ids = sorted(states)
    for i, ca in enumerate(ids):
        A, sa = scene.chars[ca], states[ca]
        if A.radius is None:
            continue
        for cb in ids[i + 1:]:
            B, sb = scene.chars[cb], states[cb]
            if B.radius is None:
                continue
            depth = A.radius + B.radius - math.dist(sa["pos"], sb["pos"])
            if depth > a.touch_tol:
                ep.hit(("body", ca, cb), t, depth)
        top = A.head_top(sa["pose"], scene.seat_height(sa["seat"])) or A.H
        knee = None
        if sa["pose"] == "seated" and sa.get("facing") is not None:
            gd = ax.ground_dir(sa["facing"])
            knee = (sa["pos"][0] + gd[0] * A.knee_fwd, sa["pos"][1] + gd[1] * A.knee_fwd)
        for oid, o in scene.obstacles.items():
            if o.get("solid", True) is False or oid in sa["ignore"]:
                continue
            lo3, hi3 = tuple(o["bounds_min"]), tuple(o["bounds_max"])
            zlo, zhi = ax.height(lo3), ax.height(hi3)
            if zlo >= top or zhi <= 0.02:
                continue
            lo, hi = ax.ground(lo3), ax.ground(hi3)
            lo, hi = (min(lo[0], hi[0]), min(lo[1], hi[1])), (max(lo[0], hi[0]), max(lo[1], hi[1]))
            depth = g.rect_penetration(sa["pos"], A.radius, lo, hi)
            if depth > a.touch_tol:
                ep.hit(("obstacle", ca, oid), t, depth)
            if knee is not None and zlo < 0.65:
                kd = g.rect_penetration(knee, KNEE_R, lo, hi) - o.get("knee_clearance_m", 0.0)
                if kd > a.touch_tol:
                    ep.hit(("knee", ca, oid), t, kd)
        if knee is not None:
            for cb in ids:
                if cb == ca or scene.chars[cb].radius is None:
                    continue
                kd = KNEE_R + scene.chars[cb].radius - math.dist(knee, states[cb]["pos"])
                if kd > a.touch_tol:
                    ep.hit(("body", ca + "(knees)", cb), t, kd)


def doors(scene, states, t, prev, ep, dstep, a):
    for did in scene.doors:
        ang = scene.door_angle(did, t)
        if ang is None:
            continue
        angles = [ang]
        if prev is not None:
            a0 = scene.door_angle(did, prev)
            if abs(ang - a0) > 1e-6:
                n = max(1, int(math.ceil(abs(ang - a0) / dstep)))
                angles = [a0 + (ang - a0) * i / n for i in range(n + 1)]
        for cid, st in states.items():
            c = scene.chars[cid]
            if c.radius is None:
                continue
            worst = 0.0
            for an in angles:
                h, tip, _, _ = scene.door_leaf(did, an)
                worst = max(worst, c.radius - g.dist_point_segment(st["pos"], h, tip))
            if worst > a.touch_tol:
                ep.hit(("door", cid, did), t, worst)


def check_interactions(R, scene, raw, bid):
    ax = scene.axes
    for it in raw.get("interactions", []):
        cid, t = it["character"], float(it["t_s"])
        item = f"{bid}/{it['id']} ({cid} t={g.fmt(t, 1)}s)"
        if cid not in scene.chars:
            R.add("F1", item, f"unknown character {cid}", "blocking contract")
            continue
        c, st = scene.chars[cid], scene.state(cid, t)
        if st is None:
            R.add("F1", item, f"{cid} not on stage at t={g.fmt(t, 1)} s", "CK-09.D2", origin="blocking")
            continue
        target = tuple(it["target_m"]) if it.get("target_m") else None
        if it["kind"] in ("open_door", "close_door"):
            did = it.get("door")
            if did not in scene.doors:
                R.add("F1", item, f"unknown door {did}", "blocking contract")
                continue
            d = scene.doors[did]
            ang = scene.door_angle(did, t)
            if ang is None:
                R.unknown(item, f"state of {did} at t", "CK-09.D2 door operation")
                continue
            h, tip, width, _ = scene.door_leaf(did, ang)
            u = d.get("handle_from_hinge_m", 0.9 * width) / width
            gh = (h[0] + (tip[0] - h[0]) * u, h[1] + (tip[1] - h[1]) * u)
            if "handle_height_m" not in d:
                R.unknown(item, f"{did}.handle_height_m", "CK-09.D2 reach")
                continue
            target = ax.world(gh, d["handle_height_m"])
        if target is None:
            if it["kind"] not in ("release",):
                R.unknown(item, "target_m (where the hand must be)", "CK-09.D2 reach; RM-O1 hand contact")
            continue
        sh = c.shoulder_height(st["pose"], scene.seat_height(st["seat"]))
        if sh is None or c.reach is None:
            R.unknown(item, f"{cid} shoulder height ({st['pose']}) and arm_reach_m", "CK-09.D2 reach")
            continue
        base = st["pos"]
        offset_note = "shoulder centre (+ half shoulder width allowance)"
        allowance = (c.shoulder_w or 0.0) / 2
        if st.get("facing") is not None and it.get("hand") in ("left", "right") and c.shoulder_w:
            right = ax.ground(ax.right_of(ax.heading(st["facing"])))
            s = 0.8 * c.shoulder_w / 2 * (1 if it["hand"] == "right" else -1)
            base = (base[0] + right[0] * s, base[1] + right[1] * s)
            allowance, offset_note = 0.0, f"{it['hand']} shoulder"
        S = ax.world(base, sh)
        dist = g.norm(g.sub(target, S))
        R.note(f"{item}: {it['kind']} reach {g.fmt(dist)} m from {offset_note}; arm reach {c.reach} m")
        if dist > c.reach + allowance + 0.02:
            short = dist - c.reach - allowance
            R.add("F1", item, f"target {g.fmt(dist)} m from the {offset_note}; reach {c.reach} m (short by "
                  f"{g.fmt(short)} m)", "CK-09.D2 reach (RM-B3, RM-O1)", origin="blocking",
                  fix=f"move the mark >= {g.fmt(short)} m toward the target, move the object (production design), "
                      "or change the pose/action")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
