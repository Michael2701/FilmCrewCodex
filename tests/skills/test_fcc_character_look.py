"""Tests for src/skills/fcc-character-look/scripts/check_look_sheet.py (stdlib + pytest)."""

from __future__ import annotations

import copy
import importlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "src/skills/fcc-character-look/scripts/check_look_sheet.py"
TEMPLATE = ROOT / "src/skills/fcc-character-look/assets/templates/look_sheet.yaml"

_spec = importlib.util.spec_from_file_location("check_look_sheet", SCRIPT)
cls = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(cls)  # type: ignore[union-attr]

WP = {"id": "R-WP", "role": "whole-person", "path": "wp.png", "approved": True, "state": "base"}


def look(lid, day, scenes, costume, **kw):
    d = {"look_id": lid, "story_day": day, "scenes": scenes, "change_reason": "story", "continuity_from": None,
         "costume": costume, "hair": {"style": "short"}, "makeup": {"description": "none"},
         "invariants_present": ["INV-1"], "references": [copy.deepcopy(WP)], "approval": {"status": "draft"}}
    d.update(kw)
    return d


BASE = {
    "schema": "fcc.look_sheet@1", "character_id": "CH-JONAS", "version": 1, "identity_ref": "canon/jonas.md",
    "identity_invariants": [{"id": "INV-1", "description": "missing tip of right little finger"}],
    "scenes_required": ["SC-01", "SC-04", "SC-05", "SC-08"],
    "items": [{"id": "C-SHIRT", "kind": "costume", "description": "work shirt"},
              {"id": "C-COAT", "kind": "costume", "description": "oilskin coat"},
              {"id": "C-SUIT", "kind": "costume", "description": "Sunday suit"}],
    "looks": [
        look("LK-J-D1", 1, ["SC-01"], [{"item": "C-SHIRT", "state": "worn"}]),
        look("LK-J-D2A", 2, ["SC-04"], [{"item": "C-SHIRT", "state": "worn"}, {"item": "C-COAT", "state": "clean"}],
             events=[{"scene": "SC-04", "change": "tears sleeve on wire", "item": "C-SHIRT", "new_state": "torn"},
                     {"scene": "SC-04", "change": "takes off coat indoors", "item": "C-COAT", "new_state": "removed"}],
             injuries=[{"id": "INJ-1", "location": "left forearm", "stage": "fresh", "cause": "SC-04 wire"}]),
        look("LK-J-D2B", 2, ["SC-05"], [{"item": "C-SHIRT", "state": "torn"}], continuity_from="LK-J-D2A",
             injuries=[{"id": "INJ-1", "location": "left forearm", "stage": "fresh", "cause": "SC-04 wire"}]),
        look("LK-J-D3", 3, ["SC-08"], [{"item": "C-SUIT", "state": "clean"}],
             injuries=[{"id": "INJ-1", "location": "left forearm", "stage": "healing", "cause": "SC-04 wire"}]),
    ],
}
BASE["looks"][1]["references"].append({"id": "R-T", "role": "detail", "path": "t.png", "approved": True,
                                       "state": "torn sleeve"})
BASE["looks"][2]["references"][0]["state"] = "torn sleeve"


def rules(sheet):
    return [(c, r.split(" ")[0]) for c, _i, _e, r, _f in cls.check(sheet)]


def blocking(sheet):
    return [r for c, r in rules(sheet) if c in ("F1", "F2", "F3")]


def test_clean_sheet_passes():
    assert blocking(BASE) == [], cls.check(BASE)


def test_scene_uncovered_and_double():
    s = copy.deepcopy(BASE)
    s["scenes_required"].append("SC-09")
    assert "LS-01" in blocking(s)
    s = copy.deepcopy(BASE)
    s["looks"][3]["scenes"].append("SC-05")
    assert "LS-01" in blocking(s)


def test_injury_regression_and_reset():
    s = copy.deepcopy(BASE)
    s["looks"][2]["injuries"][0]["stage"] = "healing"
    s["looks"][3]["injuries"][0]["stage"] = "bruised"
    assert "LS-02" in blocking(s)
    s["looks"][3]["resets"] = [{"target": "INJ-1", "reason": "flashback scene"}]
    assert "LS-02" not in blocking(s)


def test_injury_vanishing_before_healed():
    s = copy.deepcopy(BASE)
    s["looks"][3]["injuries"] = []
    assert "LS-02" in blocking(s)
    s["looks"][2]["injuries"][0]["stage"] = "healed"
    assert "LS-02" not in blocking(s)


def test_continuous_look_must_start_from_previous_end():
    s = copy.deepcopy(BASE)
    s["looks"][2]["costume"][0]["state"] = "worn"  # torn at end of D2A
    assert "LS-03" in blocking(s)


def test_removed_item_needs_event():
    s = copy.deepcopy(BASE)
    s["looks"][1]["events"] = s["looks"][1]["events"][:1]  # coat no longer removed by an event
    assert "LS-03" in blocking(s)


def test_permanent_damage_persists_across_days():
    s = copy.deepcopy(BASE)
    s["looks"][3]["costume"].append({"item": "C-SHIRT", "state": "clean"})
    assert "LS-03" in blocking(s)
    s["looks"][3]["resets"] = [{"target": "C-SHIRT", "reason": "mended on day 3 morning"}]
    assert "LS-03" not in blocking(s)


def test_invariant_missing_is_f2_and_departure_clears():
    s = copy.deepcopy(BASE)
    s["looks"][0]["invariants_present"] = []
    assert ("F2", "LS-05") in rules(s)
    s["looks"][0]["departures"] = [{"invariant": "INV-1", "decision_ref": "D-044"}]
    assert ("F2", "LS-05") not in rules(s)


def test_whole_person_reference_required_beyond_draft():
    s = copy.deepcopy(BASE)
    s["looks"][0]["references"] = []
    assert ("F4", "LS-04") in rules(s) and "LS-04" not in blocking(s)
    s["looks"][0]["approval"] = {"status": "in-review"}
    assert "LS-04" in blocking(s)


def test_unapproved_reference_in_reviewed_look():
    s = copy.deepcopy(BASE)
    s["looks"][0]["approval"] = {"status": "reviewed"}
    s["looks"][0]["references"][0]["approved"] = False
    assert "LS-04" in blocking(s)


def test_state_variant_reference_advisory():
    s = copy.deepcopy(BASE)
    s["looks"][1]["conditions"] = [{"kind": "wet", "where": "all", "level": "heavy", "cause": "SC-04 rain"}]
    assert ("F4", "LS-04") in rules(s)


def test_unknown_item_and_duplicate_inventory():
    s = copy.deepcopy(BASE)
    s["looks"][0]["costume"].append({"item": "C-HAT", "state": "worn"})
    assert "LS-06" in blocking(s)
    s = copy.deepcopy(BASE)
    s["items"].append({"id": "C-SHIRT", "kind": "costume", "description": "other shirt"})
    assert "LS-06" in blocking(s)


def test_approved_without_record():
    s = copy.deepcopy(BASE)
    s["looks"][0]["approval"] = {"status": "approved", "record": None}
    assert "LS-07" in blocking(s)


def test_period_uncertain_is_advisory():
    s = copy.deepcopy(BASE)
    s["items"][0]["period_check"] = "uncertain"
    assert ("F4", "LS-08") in rules(s) and blocking(s) == []


def test_cli_exit_codes(tmp_path):
    good = tmp_path / "g.json"
    good.write_text(json.dumps(BASE))
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(good)], capture_output=True, text=True)
    assert r.returncode == 0 and "PASS" in r.stdout and "does not prove" in r.stdout
    bad = copy.deepcopy(BASE)
    bad["looks"][0]["invariants_present"] = []
    badf = tmp_path / "b.json"
    badf.write_text(json.dumps(bad))
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(badf)], capture_output=True, text=True)
    assert r.returncode == 1 and r.stdout.startswith("F2 | CH-JONAS/LK-J-D1/INV-1 |")
    assert subprocess.run([sys.executable, "-I", str(SCRIPT)], capture_output=True).returncode == 2


@pytest.mark.skipif(importlib.util.find_spec("yaml") is None, reason="PyYAML not installed")
def test_template_passes_checker_and_schema():
    yaml = importlib.import_module("yaml")
    sheet = yaml.safe_load(TEMPLATE.read_text(encoding="utf-8"))
    assert cls.check(sheet) == []
    sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as fs  # type: ignore

    sch = json.loads((ROOT / "runtime/schemas/look_sheet.schema.json").read_text(encoding="utf-8"))
    assert fs.validate(sheet, sch) == []
    assert fs.validate(BASE, sch) == []
    bad = copy.deepcopy(sheet)
    bad["looks"][0]["approval"] = {"status": "approved", "record": None}
    assert fs.validate(bad, sch)
