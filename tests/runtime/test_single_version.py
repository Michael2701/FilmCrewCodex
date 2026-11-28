"""The version lives in one place: the repository's VERSION file (owner 2026-11-28: "versiya dolzna bit v odnom
meste"). Everything else reads it or is generated from it by build/build.py."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERSION = (ROOT / "VERSION").read_text().strip()


def test_the_runtime_reads_the_version_file():
    sys.path.insert(0, str(ROOT / "runtime"))
    import fcclib
    assert fcclib.__version__ == VERSION
    plugin_rt = ROOT / "plugins/fcc-core/runtime"
    code = f"import sys; sys.path.insert(0, {str(plugin_rt)!r}); import fcclib; print(fcclib.__version__)"
    out = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, check=True).stdout.strip()
    assert out == VERSION and (plugin_rt / "VERSION").read_text().strip() == VERSION


def test_generated_files_carry_the_same_version():
    assert json.loads((ROOT / "plugins/fcc-core/.claude-plugin/plugin.json").read_text())["version"] == VERSION
    mp = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
    assert {p["version"] for p in mp["plugins"]} == {VERSION}


def test_no_hand_written_version_in_the_sources():
    """No source file outside VERSION states the version as a literal (generated files are checked above; the
    changelog and history documents name versions on purpose)."""
    pat = re.compile(r"""(__version__\s*=\s*["']\d|"version"\s*:\s*"\d+\.\d+\.\d+")""")
    hits = []
    for base in ("runtime", "build", "src"):
        for f in (ROOT / base).rglob("*"):
            if f.suffix in (".py", ".json") and f.is_file() and "__pycache__" not in f.parts \
                    and f.name != "skills_manifest.json":
                if pat.search(f.read_text(encoding="utf-8", errors="ignore")):
                    hits.append(str(f.relative_to(ROOT)))
    assert hits == [], hits
