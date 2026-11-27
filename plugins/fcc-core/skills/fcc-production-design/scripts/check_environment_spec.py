#!/usr/bin/env python3
"""Consistency checks for an environment_spec (fcc-production-design).

Usage: python3 check_environment_spec.py <spec.json|spec.yaml> [--min-views N] [--tol M]
Exit 0 = no blocking findings, 1 = blocking findings (F1), 2 = usage/parse error.
Read-only. Stdlib only; YAML input needs PyYAML if installed, otherwise pass JSON.

Checks (ids ES-NN; foundation check ids in brackets):
  ES-01 units and axes declared (metres, degrees, x/y/z, handedness, origin)          [fcc-capabilities spec contract]
  ES-02 space bounds valid (min < max, ceiling > 0, ceiling matches bounds height)
  ES-03 openings complete: doors need hinge, latch, opens_into, swing range; leaf = width; windows need sill/head;
        the opening lies on a wall of its space; hinge_side label agrees with the geometry
  ES-04 duplicated openings: same kind on the same wall line with overlapping extent; duplicate ids
  ES-05 furniture inside its space bounds and under the ceiling
  ES-06 furniture overlaps (rotated footprints with vertical overlap) not declared in allow_overlap_with
  ES-07 a door leaf sweeping its declared swing range hits fixed furniture
  ES-08 dimension sources and references: staging-relevant items without dimension_source or reference images;
        open assumptions listed (CK-08.D2, CK-40.D2)
  ES-09 approval integrity: approved without an owner record; realism approved while geometry is not; too few
        approval views (RQ-23)
  ES-10 material plausibility: non-metal base colour outside ~30-240 sRGB, roughness range inverted, no texture scale
  ES-11 practical lights inside their space

What a pass does NOT prove: that the dimensions are right for the period or the story (CK-40.J1, human), that the
rendered or generated environment matches this spec (scene.render_views / CK-08.M2 / CK-10.D1), that bodies fit
(blocking.validate, fcc-previs-spatial), or that the set looks real (realism is judged on renders). Rooms are
axis-aligned boxes; non-rectangular rooms must be split into boxes. Door sweep ignores bodies and items lower than
3 cm (rugs).
"""

from __future__ import annotations

import importlib
import json
import math
import sys
from pathlib import Path

Finding = tuple[str, str, str, str, str]  # class, item, evidence, rule, fix


def load(path: Path):
    text = path.read_text(encoding="utf-8")
    if path.suffix in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")
        except ImportError:
            raise SystemExit("ERROR: YAML input needs PyYAML; convert the spec to JSON or install pyyaml") from None
        return yaml.safe_load(text)
    return json.loads(text)


# ---------------------------------------------------------------- geometry helpers
def rect_corners(pos, size, yaw_deg):
    cx, cy = pos
    hw, hd = size[0] / 2.0, size[1] / 2.0
    a = math.radians(yaw_deg or 0.0)
    ca, sa = math.cos(a), math.sin(a)
    pts = []
    for dx, dy in ((-hw, -hd), (hw, -hd), (hw, hd), (-hw, hd)):
        pts.append((cx + dx * ca - dy * sa, cy + dx * sa + dy * ca))
    return pts


def _axes(corners):
    out = []
    for i in range(len(corners)):
        x1, y1 = corners[i]
        x2, y2 = corners[(i + 1) % len(corners)]
        ex, ey = x2 - x1, y2 - y1
        n = math.hypot(ex, ey) or 1.0
        out.append((-ey / n, ex / n))
    return out


def rects_overlap(c1, c2, eps=0.005):
    """Separating-axis test; touching within eps is not an overlap."""
    for ax in _axes(c1) + _axes(c2):
        p1 = [x * ax[0] + y * ax[1] for x, y in c1]
        p2 = [x * ax[0] + y * ax[1] for x, y in c2]
        if max(p1) <= min(p2) + eps or max(p2) <= min(p1) + eps:
            return False
    return True


def segment_hits_rect(p, q, pos, size, yaw_deg, eps=0.005):
    """Liang-Barsky clip of segment p->q against the rectangle in its local frame."""
    a = -math.radians(yaw_deg or 0.0)
    ca, sa = math.cos(a), math.sin(a)

    def local(pt):
        dx, dy = pt[0] - pos[0], pt[1] - pos[1]
        return dx * ca - dy * sa, dx * sa + dy * ca

    (x0, y0), (x1, y1) = local(p), local(q)
    hw, hd = size[0] / 2.0 - eps, size[1] / 2.0 - eps
    t0, t1 = 0.0, 1.0
    dx, dy = x1 - x0, y1 - y0
    for pv, qv in ((-dx, x0 + hw), (dx, hw - x0), (-dy, y0 + hd), (dy, hd - y0)):
        if pv == 0:
            if qv < 0:
                return False
            continue
        t = qv / pv
        if pv < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
        if t0 > t1:
            return False
    return True


def centroid(space):
    lo, hi = space["bounds_min"], space["bounds_max"]
    return ((lo[0] + hi[0]) / 2.0, (lo[1] + hi[1]) / 2.0)


def wall_of(space, pt, tol):
    """Return the wall (axis, value) of an axis-aligned space that pt lies on, or None."""
    lo, hi = space["bounds_min"], space["bounds_max"]
    x, y = pt
    inside_x = lo[0] - tol <= x <= hi[0] + tol
    inside_y = lo[1] - tol <= y <= hi[1] + tol
    for axis, val in (("y", lo[1]), ("y", hi[1])):
        if abs(y - val) <= tol and inside_x:
            return axis, val
    for axis, val in (("x", lo[0]), ("x", hi[0])):
        if abs(x - val) <= tol and inside_y:
            return axis, val
    return None


# ---------------------------------------------------------------- checks
def check(spec: dict, min_views: int = 4, tol: float = 0.15) -> list[Finding]:
    f: list[Finding] = []
    add = lambda c, item, ev, rule, fix: f.append((c, item, ev, rule, fix))  # noqa: E731

    units = spec.get("units") or {}
    if units.get("length") != "m" or units.get("angle") != "deg":
        add("F1", "units", f"units={units!r}", "ES-01 units must be m/deg", "declare units: {length: m, angle: deg}")
    axes = spec.get("axes") or {}
    missing_ax = [k for k in ("x", "y", "z", "handedness", "origin") if not axes.get(k)]
    if missing_ax:
        add("F1", "axes", f"missing {missing_ax}", "ES-01 axis convention is a field (RM-PR2)",
            "declare x/y/z directions, handedness and origin")
    handed = axes.get("handedness", "right")

    spaces = {s.get("id"): s for s in spec.get("spaces") or []}
    for sid, s in spaces.items():
        lo, hi = s.get("bounds_min") or [0, 0, 0], s.get("bounds_max") or [0, 0, 0]
        if any(lo[i] >= hi[i] for i in range(3)):
            add("F1", f"space {sid}", f"bounds_min {lo} / bounds_max {hi}", "ES-02 min < max on every axis",
                "fix the bounds")
        ch = s.get("ceiling_height_m")
        if ch is not None and abs((hi[2] - lo[2]) - ch) > 0.02:
            add("F1", f"space {sid}", f"ceiling_height_m {ch} vs bounds height {hi[2] - lo[2]:.2f}",
                "ES-02 one value per fact", "make bounds and ceiling agree")

    # ---- openings
    ids_seen: dict[str, int] = {}
    for coll in ("openings", "furniture", "materials", "practical_lights", "reference_images"):
        for it in spec.get(coll) or []:
            ids_seen[it.get("id")] = ids_seen.get(it.get("id"), 0) + 1
    for k, n in ids_seen.items():
        if n > 1:
            add("F1", f"id {k}", f"used {n} times", "ES-04 ids are unique", "rename or merge the duplicate")

    lines = []  # (kind, axis, value, lo, hi, id)
    for o in spec.get("openings") or []:
        oid, kind = o.get("id"), o.get("kind")
        sp = [s for s in o.get("spaces") or [] if s != "exterior"]
        for s in sp:
            if s not in spaces:
                add("F1", f"opening {oid}", f"space '{s}' not defined", "ES-03 opening connects defined spaces",
                    "add the space or fix the id")
        sp = [s for s in sp if s in spaces]
        if kind == "door":
            need = [k for k in ("hinge_point", "latch_point", "opens_into", "swing_range_deg", "height_m")
                    if o.get(k) is None]
            if need:
                add("F1", f"opening {oid}", f"missing {need}", "ES-03 a door is hinge, closed leaf, side and swing",
                    "add hinge_point, latch_point, opens_into, swing_range_deg, height_m")
                continue
            h, l = o["hinge_point"], o["latch_point"]
            leaf = math.dist(h, l)
            if abs(leaf - o["width_m"]) > 0.02:
                add("F1", f"opening {oid}", f"hinge-latch {leaf:.2f} m vs width_m {o['width_m']}",
                    "ES-03 leaf width = opening width", "move the latch point or correct width_m")
            if o["opens_into"] not in (o.get("spaces") or []):
                add("F1", f"opening {oid}", f"opens_into '{o['opens_into']}' not in spaces {o.get('spaces')}",
                    "ES-03 swing side must be one of the connected spaces", "set opens_into to a connected space")
            r = o["swing_range_deg"]
            if r[0] > r[1]:
                add("F1", f"opening {oid}", f"swing_range_deg {r}", "ES-03 range is closed..open", "order the range")
            mid = ((h[0] + l[0]) / 2.0, (h[1] + l[1]) / 2.0)
            hs = o.get("hinge_side")
            if hs and hs.get("viewed_from") in spaces:
                side = hinge_side_from_geometry(h, l, centroid(spaces[hs["viewed_from"]]), handed)
                if side and side != hs.get("side"):
                    add("F1", f"opening {oid}",
                        f"label hinge {hs.get('side')} from {hs['viewed_from']}; geometry gives {side}",
                        "ES-03 hinge label agrees with coordinates (RM-PR2)",
                        "trust coordinates; fix the label or the hinge point")
            pts = [h, l]
            ext = (min(h[0], l[0]), max(h[0], l[0])) if abs(h[1] - l[1]) < tol else (min(h[1], l[1]), max(h[1], l[1]))
        else:
            c = o.get("center")
            if c is None:
                add("F1", f"opening {oid}", "no center", "ES-03 opening position is a field", "add center [x, y]")
                continue
            if kind == "window" and (o.get("sill_height_m") is None or o.get("head_height_m") is None):
                add("F1", f"opening {oid}", "sill/head height missing", "ES-03 windows carry elevations (RM-PD5)",
                    "add sill_height_m and head_height_m")
            mid, pts = tuple(c), [tuple(c)]
            ext = None
        if not o.get("view_through") and len(o.get("spaces") or []) > 0:
            add("F4", f"opening {oid}", "no view_through", "ES-03 views through openings are designed (OS-18)",
                "state what a camera sees through it")
        if sp:
            w = wall_of(spaces[sp[0]], mid, tol)
            if w is None:
                add("F1", f"opening {oid}", f"centre {tuple(round(v, 2) for v in mid)} not on a wall of {sp[0]}",
                    "ES-03 openings sit in walls", "move the opening onto the wall line")
            else:
                axis, val = w
                if ext is None:
                    half = o["width_m"] / 2.0
                    m = mid[0] if axis == "y" else mid[1]
                    ext = (m - half, m + half)
                lines.append((kind, sp[0], axis, round(val, 2), ext[0], ext[1], oid))
    for i in range(len(lines)):
        for j in range(i + 1, len(lines)):
            a, b = lines[i], lines[j]
            if a[:4] == b[:4] and min(a[5], b[5]) - max(a[4], b[4]) > 0.05:
                add("F1", f"openings {a[6]}/{b[6]}", f"two {a[0]}s overlap on wall {a[2]}={a[3]} of {a[1]}",
                    "ES-04 duplicated opening (EXP-01-01)", "keep one entry; check canon for the true count")

    # ---- furniture
    furn = spec.get("furniture") or []
    rects = {}
    for it in furn:
        iid, s = it.get("id"), spaces.get(it.get("space"))
        if s is None:
            add("F1", f"furniture {iid}", f"space '{it.get('space')}' not defined", "ES-05", "fix the space id")
            continue
        corners = rect_corners(it["position"], it["footprint_m"], it.get("yaw_deg", 0))
        rects[iid] = corners
        lo, hi = s["bounds_min"], s["bounds_max"]
        out = [c for c in corners if not (lo[0] - 0.005 <= c[0] <= hi[0] + 0.005 and lo[1] - 0.005 <= c[1] <= hi[1] + 0.005)]
        if out:
            add("F1", f"furniture {iid}", f"footprint corner {tuple(round(v, 2) for v in out[0])} outside {it['space']}",
                "ES-05 objects inside room bounds", "move or resize the item")
        top = it.get("elevation_m", 0) + it["height_m"]
        if top > s.get("ceiling_height_m", hi[2] - lo[2]) + 0.005:
            add("F1", f"furniture {iid}", f"top {top:.2f} m above ceiling", "ES-05", "fix height or elevation")
        for surf in it.get("surfaces") or []:
            if surf["height_m"] > top + 0.005:
                add("F1", f"furniture {iid}", f"surface {surf['name']} {surf['height_m']} m above item top {top:.2f}",
                    "ES-05 one value per fact", "correct the surface height")
    for i in range(len(furn)):
        for j in range(i + 1, len(furn)):
            a, b = furn[i], furn[j]
            if a.get("id") not in rects or b.get("id") not in rects:
                continue
            if b["id"] in (a.get("allow_overlap_with") or []) or a["id"] in (b.get("allow_overlap_with") or []):
                continue
            za = (a.get("elevation_m", 0), a.get("elevation_m", 0) + a["height_m"])
            zb = (b.get("elevation_m", 0), b.get("elevation_m", 0) + b["height_m"])
            if min(za[1], zb[1]) - max(za[0], zb[0]) <= 0.005:
                continue
            if rects_overlap(rects[a["id"]], rects[b["id"]]):
                add("F1", f"furniture {a['id']}/{b['id']}", "footprints and heights overlap",
                    "ES-06 no interpenetration (RM-PD2)", "move one item, or declare allow_overlap_with if intended")

    # ---- door sweep
    for o in spec.get("openings") or []:
        if o.get("kind") != "door" or any(o.get(k) is None for k in ("hinge_point", "latch_point", "opens_into",
                                                                      "swing_range_deg")):
            continue
        tgt = spaces.get(o["opens_into"])
        if tgt is None:
            continue
        h, l = o["hinge_point"], o["latch_point"]
        sign = swing_sign(h, l, centroid(tgt))
        lo_a, hi_a = o["swing_range_deg"]
        head = o.get("height_m", 2.0)
        hits = set()
        a = max(lo_a, 1.0)
        while a <= hi_a + 1e-9:
            p = rotate(h, l, sign * a)
            for it in furn:
                if it.get("id") in hits or it.get("height_m", 0) < 0.03 or it.get("elevation_m", 0) >= head:
                    continue
                if segment_hits_rect(h, p, it["position"], it["footprint_m"], it.get("yaw_deg", 0)):
                    hits.add(it["id"])
                    add("F1", f"opening {o['id']}", f"leaf at {a:.0f} deg hits {it['id']}",
                        "ES-07 door sweep clear within swing_range_deg", "reduce the range, rehang, or move the item")
            a += 5.0

    # ---- sources and references
    for it in furn:
        if not it.get("blocking_relevant", True):
            continue
        ds = it.get("dimension_source")
        if not ds:
            add("F1", f"furniture {it.get('id')}", "no dimension_source", "ES-08 sizes are sourced (CK-40.D2, RM-PD1)",
                "cite a measured/period/catalogue source or list an assumption")
        elif ds.get("kind") == "assumption" and not ds.get("confirmed"):
            add("F4", f"furniture {it.get('id')}", f"assumption {ds.get('ref')} unconfirmed",
                "ES-08 assumptions listed for confirmation (CK-08.D2)", "confirm with the named owner")
        if not it.get("reference_ids"):
            add("F4", f"furniture {it.get('id')}", "no reference image", "ES-08 photo reference per object",
                "add a geometry or material reference")
    ref_ids = {r.get("id") for r in spec.get("reference_images") or []}
    for coll in ("furniture", "materials"):
        for it in spec.get(coll) or []:
            for r in it.get("reference_ids") or []:
                if r not in ref_ids:
                    add("F1", f"{coll} {it.get('id')}", f"reference '{r}' not in reference_images", "ES-08",
                        "add the reference entry or fix the id")
    for a in spec.get("assumptions") or []:
        if a.get("status") == "open":
            add("F4", f"assumption {a.get('id')}", f"{a.get('field')} = {a.get('value')}", "ES-08 open assumption",
                f"confirm with {a.get('confirm_with', 'owner')}")

    # ---- approvals
    ap = spec.get("approvals") or {}
    for aspect in ("geometry", "realism"):
        st = (ap.get(aspect) or {}).get("status")
        if st == "approved" and not (ap.get(aspect) or {}).get("record"):
            add("F1", f"approvals.{aspect}", "approved without record", "ES-09 approval needs an owner record (RQ-21)",
                "cite the signed approval or revert to reviewed")
    g = (ap.get("geometry") or {}).get("status")
    r = (ap.get("realism") or {}).get("status")
    if r in ("reviewed", "approved") and g not in ("reviewed", "approved"):
        add("F4", "approvals", f"realism {r} while geometry {g}", "ES-09 geometry and realism are separate verdicts",
            "review geometry first; a convincing render proves nothing about layout")
    views = ap.get("views") or []
    if (g in ("in-review", "reviewed", "approved") or r in ("in-review", "reviewed", "approved")) and len(views) < min_views:
        add("F4", "approvals.views", f"{len(views)} view(s) < {min_views}", "ES-09 cross-angle approval (RQ-23)",
            "render every planned camera site, the reverses and the through-opening views")

    # ---- materials
    for m in spec.get("materials") or []:
        bc = m.get("base_color_srgb")
        if bc and not m.get("metallic") and (min(bc) < 30 or max(bc) > 240):
            add("F4", f"material {m.get('id')}", f"base_color_srgb {bc}",
                "ES-10 non-metal albedo ~30-240 sRGB (S-P3-PD-01, heuristic)", "check against a measured reference")
        rr = m.get("roughness_range") or [0, 1]
        if rr[0] > rr[1]:
            add("F1", f"material {m.get('id')}", f"roughness_range {rr}", "ES-10", "order the range")
        if not m.get("texture_scale_m"):
            add("F4", f"material {m.get('id')}", "no texture_scale_m", "ES-10 texture scale in metres",
                "state the physical size of one repeat")

    # ---- practicals
    for p in spec.get("practical_lights") or []:
        s = spaces.get(p.get("space"))
        if s is None:
            add("F1", f"practical {p.get('id')}", f"space '{p.get('space')}' not defined", "ES-11", "fix the space id")
            continue
        lo, hi = s["bounds_min"], s["bounds_max"]
        if not all(lo[i] - tol <= p["position"][i] <= hi[i] + tol for i in range(3)):
            add("F1", f"practical {p.get('id')}", f"position {p['position']} outside {p['space']}", "ES-11",
                "move the light or fix its space")
    return f


def hinge_side_from_geometry(h, l, viewer_c, handed):
    mx, my = (h[0] + l[0]) / 2.0, (h[1] + l[1]) / 2.0
    ex, ey = l[0] - h[0], l[1] - h[1]
    nx, ny = -ey, ex
    if nx * (viewer_c[0] - mx) + ny * (viewer_c[1] - my) < 0:
        nx, ny = -nx, -ny
    if abs(nx * (viewer_c[0] - mx) + ny * (viewer_c[1] - my)) < 1e-9:
        return None
    fx, fy = -nx, -ny  # viewer faces the door
    rx, ry = (fy, -fx) if handed == "right" else (-fy, fx)
    hv = (h[0] - mx) * rx + (h[1] - my) * ry
    return "right" if hv > 0 else "left"


def rotate(h, l, deg):
    a = math.radians(deg)
    dx, dy = l[0] - h[0], l[1] - h[1]
    return (h[0] + dx * math.cos(a) - dy * math.sin(a), h[1] + dx * math.sin(a) + dy * math.cos(a))


def swing_sign(h, l, target_c):
    p = rotate(h, l, 10.0)
    mx, my = (h[0] + l[0]) / 2.0, (h[1] + l[1]) / 2.0
    ex, ey = l[0] - h[0], l[1] - h[1]
    nx, ny = -ey, ex
    side_t = nx * (target_c[0] - mx) + ny * (target_c[1] - my)
    side_p = nx * (p[0] - h[0]) + ny * (p[1] - h[1])
    return 1.0 if side_t * side_p > 0 else -1.0


def main(argv: list[str]) -> int:
    if "-h" in argv or "--help" in argv:
        print(__doc__)
        return 0
    min_views, tol, args = 4, 0.15, []
    it = iter(argv)
    try:
        for a in it:
            if a == "--min-views":
                min_views = int(next(it))
            elif a == "--tol":
                tol = float(next(it))
            else:
                args.append(a)
    except (StopIteration, ValueError):
        print("ERROR: --min-views N and --tol M need numeric values")
        return 2
    if len(args) != 1:
        print("usage: check_environment_spec.py <spec.json|yaml> [--min-views N] [--tol M]   (--help for checks)")
        return 2
    path = Path(args[0])
    try:
        spec = load(path)
    except (OSError, ValueError) as e:
        print(f"ERROR: cannot read {path}: {e}")
        return 2
    if not isinstance(spec, dict) or spec.get("schema") != "fcc.environment_spec@1":
        print("ERROR: not an fcc.environment_spec@1 document")
        return 2
    findings = check(spec, min_views=min_views, tol=tol)
    sid = spec.get("set_id", "?")
    for c, item, ev, rule, fix in findings:
        origin = "" if rule.startswith(("ES-09", "ES-10")) else " | origin=environment-geometry"
        print(f"{c} | {sid}/{item} | {ev} | {rule}{origin} | fix={fix}")
    blocking = [x for x in findings if x[0] in ("F1", "F2", "F3")]
    print(f"check_environment_spec: {len(blocking)} blocking, {len(findings) - len(blocking)} advisory -> "
          f"{'FAIL' if blocking else 'PASS'}")
    print("A pass does not prove period accuracy, render/spec agreement, body clearance or realism (see --help).")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
