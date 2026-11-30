"""E36 token economy: the main session never reads a full-size image, the project map arrives as a summary with a
pointer, an allowed gate call adds one short line. Own data only."""
from __future__ import annotations

import json
import struct
import zlib

from conftest import decision

from fcclib import economy


def png(path, w, h):
    raw = b"".join(b"\x00" + b"\x00" * (w * 3) for _ in range(h))

    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)

    path.write_bytes(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
                     + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))
    return path


def jpeg(path, w, h):
    sof = b"\xff\xc0" + struct.pack(">HBHHB", 11, 8, h, w, 1) + b"\x01\x11\x00"
    path.write_bytes(b"\xff\xd8" + b"\xff\xe0" + struct.pack(">H", 4) + b"\x00\x00" + sof + b"\xff\xd9")
    return path


def test_image_size_reads_png_and_jpeg_headers(tmp_path):
    assert economy.image_size(png(tmp_path / "a.png", 40, 30)) == (40, 30)
    assert economy.image_size(jpeg(tmp_path / "a.jpg", 2048, 1152)) == (2048, 1152)
    (tmp_path / "x.png").write_bytes(b"nope")
    assert economy.image_size(tmp_path / "x.png") is None


def test_main_session_full_size_image_read_is_denied(proj):
    big = png(proj.root / "big.png", 1600, 900)
    out = proj.hook("Read", {"file_path": str(big)})
    assert decision(out) == "deny"
    reason = out["hookSpecificOutput"]["permissionDecisionReason"]
    assert "main session does not read full-size images" in reason and "1600x900" in reason


def test_small_images_and_non_images_pass(proj):
    assert decision(proj.hook("Read", {"file_path": str(png(proj.root / "small.png", 800, 450))})) == "none"
    (proj.root / "notes.md").write_text("x" * 5000)
    assert decision(proj.hook("Read", {"file_path": str(proj.root / "notes.md")})) == "none"


def test_a_subagent_may_read_a_full_size_image(proj):
    big = png(proj.root / "big.png", 1600, 900)
    # the hook input of a subagent carries agent_id (and agent_type); the main thread has neither
    assert decision(proj.hook("Read", {"file_path": str(big)}, extra={"agent_id": "a1"})) == "none"
    assert decision(proj.hook("Read", {"file_path": str(big)}, agent_type="general-purpose",
                              extra={"agent_id": "a1"})) == "none"


def test_the_rule_can_be_switched_off_in_project_settings(proj):
    pj = proj.root / ".fcc/project.json"
    d = json.loads(pj.read_text())
    d["token_economy"] = {"main_image_read": "allow"}
    pj.write_text(json.dumps(d))
    big = png(proj.root / "big.png", 1600, 900)
    assert decision(proj.hook("Read", {"file_path": str(big)})) == "none"


def test_project_map_is_a_summary_with_a_pointer(proj):
    m = proj.root / "state/project_map.md"
    m.parent.mkdir(parents=True, exist_ok=True)
    m.write_text("# Map\n" + "".join(f"line {i}: " + "x" * 30 + "\n" for i in range(300)))
    out = proj.fcc("state", "digest").stdout
    assert "map summary:" in out and "line 299" not in out and len(out) < 6000
    pj = proj.root / ".fcc/project.json"
    d = json.loads(pj.read_text())
    d["token_economy"] = {"map_summary_chars": 0}
    pj.write_text(json.dumps(d))
    assert "line 299" in proj.fcc("state", "digest").stdout


def test_one_line_trims_and_flattens():
    s = economy.one_line("a\n b   c " * 100, 50)
    assert "\n" not in s and len(s) <= 50 and s.endswith("…")
    assert economy.one_line("short") == "short"
