"""ADR-0036: every session starts with the production's own map (owner 2026-11-28: "why search for everything every
time?")."""
from __future__ import annotations

import os
import time


def test_the_digest_says_when_there_is_no_map(proj):
    r = proj.fcc("state", "digest")
    assert r.returncode == 0 and "No project map (state/project_map.md)" in r.stdout


def test_the_digest_carries_the_map_and_its_age(proj):
    m = proj.root / "state/project_map.md"
    m.parent.mkdir(parents=True, exist_ok=True)
    m.write_text("# Map\nMira: voice voices/samples/kolya.wav (local TTS)\n")
    r = proj.fcc("state", "digest")
    assert "PROJECT MAP (state/project_map.md, generated 0.0 h ago" in r.stdout and "Mira: voice" in r.stdout
    old = time.time() - 30 * 3600
    os.utime(m, (old, old))
    assert "OLDER THAN A DAY" in proj.fcc("state", "digest").stdout


def test_the_session_start_hook_hands_the_map_over(proj):
    m = proj.root / "state/project_map.md"
    m.parent.mkdir(parents=True, exist_ok=True)
    m.write_text("# Map\nsegment 1: 3 of 4 frames approved\n")
    out = proj.hook("", {}, event="session-start")
    assert "3 of 4 frames approved" in str(out)
