"""Schema test for the fcc-dialogue-voice dialogue line template (stdlib + pytest; no network)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
TEMPLATE = ROOT / "src/skills/fcc-dialogue-voice/assets/templates/dialogue-line.yaml"
SCHEMA = ROOT / "runtime/schemas/dialogue_line.schema.json"


def test_dialogue_line_template_valid_and_schema_strict():
    yaml = pytest.importorskip("yaml")
    sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as fschema  # type: ignore

    sch = json.loads(SCHEMA.read_text(encoding="utf-8"))
    line = yaml.safe_load(TEMPLATE.read_text(encoding="utf-8"))
    assert fschema.validate(line, sch) == []
    for key in ("text_locked", "voice_identity", "status"):
        broken = dict(line)
        del broken[key]
        assert fschema.validate(broken, sch), key
    broken = dict(line, take=dict(line["take"], text_match="close enough"))
    assert fschema.validate(broken, sch)


def test_cli_validate_accepts_template():
    pytest.importorskip("yaml")
    r = subprocess.run([sys.executable, "-I", str(ROOT / "runtime/fcc.py"), "validate", "dialogue_line", str(TEMPLATE)],
                       capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
