"""The shipped example project file must load with the runtime's own loader, so it cannot drift."""
from __future__ import annotations

import json
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "runtime"))

from fcclib import project  # noqa: E402

TPL = REPO / "runtime/templates"


def test_example_project_loads_with_the_runtime_loader(tmp_path):
    (tmp_path / ".fcc").mkdir()
    shutil.copy(TPL / "bindings.examples/example-project.json", tmp_path / project.PROJECT_FILE)
    shutil.copy(TPL / "bindings.json", tmp_path / project.BINDINGS_FILE)
    p = project.load(tmp_path)
    assert p is not None
    assert json.loads((tmp_path / project.PROJECT_FILE).read_text())["schema"] == "fcc.project@1"
