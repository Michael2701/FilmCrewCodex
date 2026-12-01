"""Image and video inspection with Jev (feature `visual`): stills, labelled contact sheets of a clip, batched shot
questions, full-resolution re-verification of the frames a problem was found on, timestamped compact findings.

Adapted from jevreel (MIT, DeepAleph/jevreel @ 6c89b26): `fps=…:round=up` sampling so a tile's label matches its real
time, labelled tiles with a tile-id → seconds map in the state, a `choice` over tile ids (+ none) to locate, then a
`noul` on the full frame to confirm. Differences: ffmpeg alone builds the sheets (drawtext + tile; FCC's runtime is
stdlib-only), and sampling follows the clip's duration (cinematic shots are seconds long: ~4 frames per second, 6–24
frames) instead of a fixed 1 fps.

What this does NOT judge: motion, acting, timing, audio and lip sync — sampled stills cannot show them; those stay with
the existing specialised checks and the professional reviewer. Findings are evidence for Claude and the reviewer, not
an approval. Nothing new is generated.
"""

from __future__ import annotations

import json
import math
import re
import shutil
import subprocess
from pathlib import Path
from typing import Any

from .jev import Jev, box, choice, noul
from .util import sha256_file

MAX_SIDE, MIN_SIDE = 1568, 280        # the API's limits
# What is sent (owner 2026-12-01: Jev is a cheap classifier, not an artistic review; an image is billed again for
# every question): sheets and stills at 1024 px on the long side, enough for presence/count/setting questions; the
# full 1568 only when a detail finding (hands, text, costume, unwanted object) is re-checked on its frame.
# Project overrides: jev.visual_max_side, jev.visual_detail_side.
SEND_SIDE, DETAIL_SIDE = 1024, 1568
DETAIL_QUESTIONS = ("defects", "costume", "bad", "ref")
VERIFY_AT = 0.5
QUESTIONS_PER_IMAGE_REQUEST = 6
CROSS_FRAME = ("count", "continuity")     # judged across frames: one full frame cannot confirm or refute them
FOUND, ABSENT = 0.7, 0.35


def _ff() -> tuple[str, str]:
    ff, fp = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if not ff or not fp:
        raise RuntimeError("ffmpeg/ffprobe not found")
    return ff, fp


def probe(path: Path) -> dict[str, float]:
    _, fp = _ff()
    out = subprocess.run([fp, "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height:format=duration", "-of", "json", str(path)],
                         capture_output=True, text=True, timeout=60, check=True).stdout
    d = json.loads(out)
    s = (d.get("streams") or [{}])[0]
    return {"width": float(s.get("width") or 0), "height": float(s.get("height") or 0),
            "duration": float((d.get("format") or {}).get("duration") or 0)}


def sample_count(duration: float) -> int:
    """~4 frames per second for short shots, 6 minimum, 24 maximum per sheet (long material: 48, two sheets)."""
    if duration <= 0:
        return 1
    return int(min(48 if duration > 15 else 24, max(6, math.ceil(duration * 4))))


def layout(n: int, aspect: float, side: int = SEND_SIDE) -> tuple[int, int, int, int]:
    """(cols, rows, tile_w, tile_h) maximising tile area with the sheet inside side x side."""
    best = (1, n, 0, 0)
    for cols in range(1, n + 1):
        rows = math.ceil(n / cols)
        tw = side // cols
        th = int(tw / aspect)
        if th * rows > side:
            th = side // rows
            tw = int(th * aspect)
        tw, th = tw - tw % 2, th - th % 2
        if tw * th > best[2] * best[3]:
            best = (cols, rows, tw, th)
    return best


def contact_sheet(video: Path, out: Path, n: int | None = None, side: int = SEND_SIDE) -> dict[str, Any]:
    """One labelled sheet (T01…) of n frames sampled evenly; returns {path, tiles: {T01: seconds}, fps}."""
    ff, _ = _ff()
    info = probe(video)
    n = n or sample_count(info["duration"])
    fps = n / info["duration"] if info["duration"] > 0 else 1
    aspect = (info["width"] / info["height"]) if info["height"] and info["width"] else 16 / 9
    cols, rows, tw, th = layout(n, aspect, side)
    font = max(12, th // 9)
    vf = (f"fps={fps:.6f}:round=up,scale={tw}:{th},"
          f"drawtext=text='T%{{eif\\:n+1\\:d\\:2}}':x=4:y=4:fontsize={font}:fontcolor=white:box=1:boxcolor=black@0.8,"
          f"tile={cols}x{rows},pad='max(iw,{MIN_SIDE})':'max(ih,{MIN_SIDE})'")
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([ff, "-hide_banner", "-loglevel", "error", "-nostdin", "-y", "-i", str(video), "-vf", vf,
                    "-frames:v", "1", str(out)], check=True, capture_output=True, timeout=300)
    tiles = {f"T{k + 1:02d}": round(k / fps, 3) for k in range(n) if k / fps <= info["duration"]}
    return {"path": out, "tiles": tiles, "fps": round(fps, 4), "duration": info["duration"]}


def still(src: Path, out: Path, t: float | None = None, side: int = SEND_SIDE) -> Path:
    """A frame (video at t seconds, or a still image) scaled to fit `side` and padded to MIN_SIDE, as PNG."""
    side = max(MIN_SIDE, min(int(side), MAX_SIDE))
    ff, _ = _ff()
    out.parent.mkdir(parents=True, exist_ok=True)
    vf = (f"scale='min({side},iw)':'min({side},ih)':force_original_aspect_ratio=decrease,"
          f"pad='max(iw,{MIN_SIDE})':'max(ih,{MIN_SIDE})'")
    cmd = [ff, "-hide_banner", "-loglevel", "error", "-nostdin", "-y"]
    if t is not None:
        cmd += ["-ss", f"{t:.3f}"]
    subprocess.run(cmd + ["-i", str(src), "-frames:v", "1", "-vf", vf, str(out)], check=True, capture_output=True,
                   timeout=120)
    return out


# --------------------------------------------------------------------------- faces

FACE_HEIGHT = 512                 # each face crop in a pair; the pair stays inside the API limits
FACE_MARGIN = 0.35                # context around the detected face box, per side, as a fraction of its size
FACE_MIN_CONF = 0.5


def _dims(img: Path) -> tuple[int, int]:
    info = probe(img)
    return int(info["width"]), int(info["height"])


def find_face(jev: Jev, img: Path, who: str, data_class: str) -> dict[str, float] | None:
    """Normalised box of `who`'s face in img (a project file), or None when Jev finds none or is unsure."""
    a = jev.ask("visual", {"img": "a film frame or a reference image"},
                {"face": box(f"Find the face of {who} in `img` (the head from hairline to chin).")},
                data_class=data_class, images={"img": img}).answers["face"]
    b, conf = a.get("box"), a.get("confidence")
    if not b or (conf is not None and conf < FACE_MIN_CONF):
        return None
    return b


def crop_face(img: Path, b: dict[str, float], out: Path) -> Path:
    """The face with FACE_MARGIN of context, cut from img at its own resolution, scaled to FACE_HEIGHT."""
    ff, _ = _ff()
    W, H = _dims(img)
    l, r, t, btm = b["left"] * W, b["right"] * W, b["top"] * H, b["bottom"] * H
    mw, mh = (r - l) * FACE_MARGIN, (btm - t) * FACE_MARGIN
    x0, y0 = max(0, int(l - mw)), max(0, int(t - mh))
    x1, y1 = min(W, int(r + mw)), min(H, int(btm + mh))
    w, h = max(2, x1 - x0), max(2, y1 - y0)
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([ff, "-hide_banner", "-loglevel", "error", "-nostdin", "-y", "-i", str(img), "-vf",
                    f"crop={w}:{h}:{x0}:{y0},scale=-2:{FACE_HEIGHT}:flags=lanczos", str(out)],
                   check=True, capture_output=True, timeout=60)
    return out


def face_pair(shot_face: Path, ref_face: Path, out: Path, label: str) -> Path:
    """Shot face (left) and reference face (right) side by side, labelled, inside the API size limits."""
    ff, _ = _ff()
    font = 22
    lab = re.sub(r"[^A-Za-z0-9 .,:_-]", "", label)[:40]
    dt = "drawtext=text='{t}':x=6:y=6:fontsize=%d:fontcolor=white:box=1:boxcolor=black@0.8" % font
    fc = (f"[0]scale=-2:{FACE_HEIGHT},{dt.format(t='SHOT ' + lab)}[a];"
          f"[1]scale=-2:{FACE_HEIGHT},{dt.format(t='REFERENCE')}[b];"
          f"[a][b]hstack=inputs=2,scale='min({MAX_SIDE},iw)':-2,pad='max(iw,{MIN_SIDE})':'max(ih,{MIN_SIDE})'")
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([ff, "-hide_banner", "-loglevel", "error", "-nostdin", "-y", "-i", str(shot_face), "-i",
                    str(ref_face), "-filter_complex", fc, str(out)], check=True, capture_output=True, timeout=60)
    return out


def identity(jev: Jev, media: Path, t: float | None, name: str, reference: Path, work: Path, *,
             data_class: str = "production_images", detail: int = DETAIL_SIDE) -> dict[str, Any]:
    """Face of `name` at t (or in the still) against its reference: crops, a labelled pair, and Jev's opinion.
    The pair is also what a Claude reviewer should look at (add it to the review packet)."""
    tag = re.sub(r"[^A-Za-z0-9]", "", name)[:20] or "person"
    frame = still(media, work / f"face_src_{tag}_{t if t is not None else 'still'}.png", t, side=detail)
    ref = still(reference, work / f"face_ref_{tag}.png", side=detail)
    out: dict[str, Any] = {"name": name, "t": t, "frame": str(frame)}
    fb, rb = find_face(jev, frame, name, data_class), find_face(jev, ref, name, data_class)
    if fb is None or rb is None:
        out.update(status="uncertain", note=f"face not found in the {'shot' if fb is None else 'reference'}")
        return out
    sf = crop_face(frame, fb, work / "faces" / f"{tag}_{t}_shot.png")
    rf = crop_face(ref, rb, work / "faces" / f"{tag}_ref.png")
    pair = face_pair(sf, rf, work / "faces" / f"{tag}_{t}_pair.png", f"{name} {t:.2f}s" if t is not None else name)
    a = jev.ask("visual", {"pair": f"left: {name}'s face cropped from the shot; right: {name}'s approved reference"},
                {"different": noul("Are the two faces in `pair` different people?",
                                   true="a different identity: face shape, features, proportions or age differ",
                                   false="the same person, allowing for angle, light, expression and grain")},
                data_class=data_class, images={"pair": pair}).answers["different"]
    p = float(a["noul"])
    out.update(pair=str(pair), shot_face=str(sf), reference_face=str(rf), probability_different=round(p, 3),
               status="problem" if p >= FOUND else "ok" if p <= ABSENT else "uncertain")
    return out


# --------------------------------------------------------------------------- filmmaking templates

def shot_questions(spec: dict[str, Any], image_key: str, ref_keys: dict[str, str] | None = None
                   ) -> dict[str, tuple[dict[str, Any], str]]:
    """{question id: (question, kind)}; kind 'problem' (true = something is wrong) or 'presence' (true = shown)."""
    q: dict[str, tuple[dict[str, Any], str]] = {}
    where = f"`{image_key}`"
    if "expected_count" in spec:
        n = int(spec["expected_count"])
        q["count"] = (noul(f"Does {where} show a number of people different from {n} in any frame?",
                           true=f"some frame shows more or fewer than {n} people",
                           false=f"every frame shows exactly {n} people"), "problem")
    for i, ch in enumerate(spec.get("characters") or []):
        q[f"char{i}"] = (noul(f"Is {ch.get('name', 'the character')} ({ch.get('look', '')}) visible in {where}?"),
                         "presence")
        if ch.get("look"):
            q[f"costume{i}"] = (noul(f"Does {ch.get('name', 'the character')} in {where} differ from this look: "
                                     f"{ch['look']}?", true="hair, costume or build differs",
                                     false="matches the described look"), "problem")
    for i, o in enumerate(spec.get("required_objects") or []):
        q[f"obj{i}"] = (noul(f"Is this object visible in {where}: {o}?"), "presence")
    for i, o in enumerate(spec.get("forbidden_objects") or []):
        q[f"bad{i}"] = (noul(f"Does {where} show this unwanted object: {o}?"), "problem")
    if spec.get("environment"):
        q["env"] = (noul(f"Does the setting in {where} contradict this environment: {spec['environment']}?",
                         true="a different place, layout or period", false="consistent"), "problem")
    for i, c in enumerate(spec.get("composition") or []):
        q[f"comp{i}"] = (noul(f"Does {where} fail this composition requirement: {c}?"), "problem")
    for i, r in enumerate(spec.get("requirements") or []):
        q[f"req{i}"] = (noul(f"Does {where} visibly violate this shot requirement: {r}?"), "problem")
    q["continuity"] = (noul(f"Does {where} show a visible continuity problem between frames (a prop, costume or "
                            "position that changes for no reason)?"), "problem")
    q["defects"] = (noul(f"Does {where} show obvious visual defects (malformed hands or faces, garbled text, "
                         "melting objects, broken geometry)?"), "problem")
    return q


def inspect(jev: Jev, root: Path, media: Path, spec: dict[str, Any], *, references: dict[str, Path] | None = None,
            data_class: str = "production_images", verify: bool = True) -> dict[str, Any]:
    """Inspect a clip (contact sheet + full-frame verification) or a still. Returns compact findings."""
    media = media.resolve()
    for src in [media, *(references or {}).values()]:
        if jev.project.rel(src) is None:
            raise ValueError(f"{src} is outside the project; only project media may be inspected")
    work = root / ".fcc/jev/visual" / sha256_file(media)[:16]
    is_video = media.suffix.lower() in (".mp4", ".mov", ".mkv", ".webm", ".avi", ".m4v")
    jcfg = (getattr(jev.project, "data", {}) or {}).get("jev") or {}
    side = max(MIN_SIDE, min(int(jcfg.get("visual_max_side", SEND_SIDE)), MAX_SIDE))
    detail = max(side, min(int(jcfg.get("visual_detail_side", DETAIL_SIDE)), MAX_SIDE))
    refs: dict[str, Path] = {}      # references are compared as face crops (identity()), not sent with the sheet
    if is_video:
        sheet = contact_sheet(media, work / f"sheet_{side}.png", side=side)
        key, img, tiles = "sheet", sheet["path"], sheet["tiles"]
        state: dict[str, Any] = {"sheet": "contact sheet of the clip; each tile is labelled T01, T02 … in its top-left "
                                          "corner; tiles map to seconds in `tiles`", "tiles": tiles}
    else:
        key, img, tiles = "image", still(media, work / f"image_{side}.png", side=side), {}
        state = {"image": "the still under inspection"}
    qs = shot_questions(spec, key)
    questions = {k: v[0] for k, v in qs.items()}
    chars = [c for c in spec.get("characters") or [] if c.get("name") in (references or {})]
    if tiles:
        for i, ch in enumerate(chars):
            questions[f"face{i}__where"] = choice(f"Which tile of `sheet` shows {ch['name']}'s face most clearly and "
                                                  "most frontally?", {**{t: f"{s:.2f} s" for t, s in tiles.items()},
                                                                       "none": "the face is not visible"})
    if tiles:
        opts = {t: f"{s:.2f} s" for t, s in tiles.items()}
        for k, (_, kind) in qs.items():
            if kind == "problem":
                questions[f"{k}__where"] = choice(f"Which tile of `sheet` shows the problem asked in `{k}` most "
                                                  "clearly?", {**opts, "none": "no tile shows it"})
    # Jev evaluates each question against the whole state (image included) and the request has a 64k-token context:
    # an image-bearing request carries at most QUESTIONS_PER_IMAGE_REQUEST questions (a question and its locating
    # `__where` stay together).
    groups: list[dict[str, Any]] = [{}]
    for k in [*qs, *[f"face{i}__where" for i in range(len(chars)) if f"face{i}__where" in questions]]:
        pair = {k: questions[k], **({f"{k}__where": questions[f"{k}__where"]} if f"{k}__where" in questions else {})}
        if len(groups[-1]) + len(pair) > QUESTIONS_PER_IMAGE_REQUEST:
            groups.append({})
        groups[-1].update(pair)
    ans: dict[str, Any] = {}
    for g in groups:
        ans.update(jev.ask("visual", state, g, data_class=data_class, images={key: img, **refs}).answers)
    findings: list[dict[str, Any]] = []
    for k, (q, kind) in qs.items():
        p = float(ans[k]["noul"])
        where = ans.get(f"{k}__where", {}).get("choice") if tiles else None
        t = tiles.get(where) if where and where != "none" else None
        f = {"id": k, "kind": kind, "question": q["instructions"], "probability": round(p, 3), "tile": where,
             "t": t}
        if kind == "problem" and p >= VERIFY_AT and verify and is_video and k not in CROSS_FRAME:
            if t is None:
                f["note"] = "not verified at full resolution (no tile located)"
            else:
                try:
                    fs = detail if k.rstrip("0123456789") in DETAIL_QUESTIONS else side
                    frame = still(media, work / f"t{t:.2f}_{fs}.png", t, side=fs)
                    vq = {"v": noul(str(q["instructions"]).replace(f"`{key}`", "`frame`"))}
                    v = float(jev.ask("visual", {"frame": f"full-resolution frame at {t:.2f} s",
                                                 **{r: state[r] for r in refs}},
                                      vq, data_class=data_class, images={"frame": frame, **refs}).answers["v"]["noul"])
                    f["verified_probability"] = round(v, 3)
                    p = v
                except Exception as e:  # noqa: BLE001 - keep the sheet finding, say verification failed
                    f["note"] = f"verification failed: {type(e).__name__}: {e}"[:200]
        f["status"] = ("problem" if kind == "problem" and p >= FOUND else
                       "ok" if kind == "problem" and p <= ABSENT else
                       "present" if kind == "presence" and p >= FOUND else
                       "absent" if kind == "presence" and p <= ABSENT else "uncertain")
        findings.append(f)
    faces = []
    for i, ch in enumerate(chars):
        try:
            if tiles:
                pick = ans.get(f"face{i}__where", {}).get("choice")
                if not pick or pick == "none":
                    faces.append({"name": ch["name"], "status": "uncertain", "note": "face not visible on the sheet"})
                    continue
                t = tiles[pick]
            else:
                t = None
            faces.append(identity(jev, media, t, ch["name"], (references or {})[ch["name"]].resolve(), work,
                                  data_class=data_class, detail=detail))
        except Exception as e:  # noqa: BLE001 - keep the other findings
            faces.append({"name": ch["name"], "status": "uncertain", "note": f"{type(e).__name__}: {e}"[:200]})
    for f in faces:
        findings.append({"id": f"identity_{f['name']}", "kind": "problem", "question": "face vs approved reference",
                         "probability": f.get("probability_different"), "t": f.get("t"), "status": f["status"],
                         "pair": f.get("pair"), **({"note": f["note"]} if f.get("note") else {})})
    flagged = [f for f in findings if f["status"] in ("problem", "absent", "uncertain")]
    res = {"media": str(media), "sheet": str(img) if is_video else None, "frames_sampled": len(tiles) or 1,
           "findings": flagged, "checked": len(findings),
           "not_judged": "motion, acting, timing, audio and lip sync (stills cannot show them)"}
    (work / "findings.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    res["path"] = (work / "findings.json").relative_to(root).as_posix()
    return res
