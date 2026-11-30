"""Token economy of long production sessions (E36; owner 2026-11-29: "stolko tokenov nelza tratit v pustuyu").

Cost of a session ≈ model calls × context re-read per call. Two things inflate the context without adding decisions:
full-size images read by the main session (kept in the context for the rest of the run) and long hook/gate text on
every call. This module holds the generic, deterministic parts:

* `main_image_read_denial` - a PreToolUse rule: the MAIN session never reads a full-size image. Only subagents look at
  images (they carry `agent_id` in the hook input: Claude Code's hook schema says it is present only inside a subagent
  and absent for the main thread, "use this field, not agent_type"); a main-session Read of an image whose long side
  exceeds `image_max_side` is denied with the way out (downscale first, or delegate the look to a subagent).
* `one_line` - gate notes that allow an operation are one short line.

Project settings (`.fcc/project.json`, all optional):
  "token_economy": {"main_image_read": "deny"|"allow" (default deny), "image_max_side": 1280,
                    "image_max_bytes": 400000 (used when the size cannot be read from the header),
                    "map_summary_chars": 1500 (0 = the whole project map in the SessionStart digest),
                    "downscale_hint": "text naming the project's downscale command"}
"""

from __future__ import annotations

import struct
from pathlib import Path
from typing import Any

IMAGE_SUFFIXES = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".bmp", ".tif", ".tiff"}
DEFAULTS = {"main_image_read": "deny", "image_max_side": 1280, "image_max_bytes": 400_000, "map_summary_chars": 1500,
            "downscale_hint": "downscale it first (the project's image helper, e.g. to a long side of 1024 px) or "
                              "have a subagent look at it and report text"}


def settings(project: Any) -> dict[str, Any]:
    cfg = (getattr(project, "data", {}) or {}).get("token_economy") or {}
    return {**DEFAULTS, **(cfg if isinstance(cfg, dict) else {})}


def image_size(path: Path) -> tuple[int, int] | None:
    """(width, height) from the file header of a PNG, JPEG, GIF or WebP; None when it cannot be read (stdlib only)."""
    try:
        with open(path, "rb") as f:
            head = f.read(32)
            if head[:8] == b"\x89PNG\r\n\x1a\n":
                return struct.unpack(">II", head[16:24])
            if head[:6] in (b"GIF87a", b"GIF89a"):
                return struct.unpack("<HH", head[6:10])
            if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
                if head[12:16] == b"VP8X":
                    return (int.from_bytes(head[24:27], "little") + 1, int.from_bytes(head[27:30], "little") + 1)
                if head[12:16] == b"VP8 ":
                    return (struct.unpack("<H", head[26:28])[0] & 0x3FFF, struct.unpack("<H", head[28:30])[0] & 0x3FFF)
                if head[12:16] == b"VP8L":
                    b = int.from_bytes(head[21:25], "little")
                    return ((b & 0x3FFF) + 1, ((b >> 14) & 0x3FFF) + 1)
                return None
            if head[:2] == b"\xff\xd8":
                f.seek(2)
                while True:
                    marker = f.read(2)
                    if len(marker) < 2 or marker[0] != 0xFF:
                        return None
                    if marker[1] in (0xD8, 0x01) or 0xD0 <= marker[1] <= 0xD7:
                        continue
                    ln = f.read(2)
                    if len(ln) < 2:
                        return None
                    n = struct.unpack(">H", ln)[0]
                    if marker[1] in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                        data = f.read(5)
                        h, w = struct.unpack(">HH", data[1:5])
                        return w, h
                    f.seek(n - 2, 1)
    except (OSError, struct.error):
        return None
    return None


def main_image_read_denial(project: Any, tool: str, tin: dict[str, Any], payload: dict[str, Any], cwd: Path) -> str | None:
    """Reason to deny a Read of a full-size image by the main session, else None. Subagents (payload `agent_id`) are
    never affected."""
    if tool != "Read" or payload.get("agent_id") or not isinstance(tin, dict):
        return None
    cfg = settings(project)
    if cfg["main_image_read"] != "deny":
        return None
    fp = str(tin.get("file_path") or "")
    p = Path(fp)
    if p.suffix.lower() not in IMAGE_SUFFIXES:
        return None
    if not p.is_absolute():
        p = cwd / p
    try:
        nbytes = p.stat().st_size
    except OSError:
        return None
    size = image_size(p)
    if size is not None:
        if max(size) <= int(cfg["image_max_side"]):
            return None
        what = f"{size[0]}x{size[1]} px"
    else:
        if nbytes <= int(cfg["image_max_bytes"]):
            return None
        what = f"{nbytes // 1000} kB"
    return (f"FilmCrewCodex token economy: the main session does not read full-size images ({p.name}, {what}); the "
            f"picture stays in the context for the rest of the run. {cfg['downscale_hint']}. "
            f"(A downscaled copy of at most {cfg['image_max_side']} px on the long side is allowed.)")


def one_line(text: str, limit: int = 220) -> str:
    """The text on one line of at most `limit` characters."""
    s = " ".join(str(text).split())
    return s if len(s) <= limit else s[:limit - 1].rstrip() + "…"
