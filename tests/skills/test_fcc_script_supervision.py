"""Tests for src/skills/fcc-script-supervision/scripts/check_ledger.py (stdlib + pytest, no network)."""

from __future__ import annotations

import copy
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "src/skills/fcc-script-supervision/scripts/check_ledger.py"
CLEAN = ROOT / "evals/fixtures/fcc-script-supervision/ledger_clean.json"
PLANTED = ROOT / "evals/fixtures/fcc-script-supervision/ledger_planted.json"
TEMPLATE = ROOT / "src/skills/fcc-script-supervision/assets/templates/continuity_ledger.yaml"
SCHEMA = ROOT / "runtime/schemas/continuity_ledger.schema.json"

spec = importlib.util.spec_from_file_location("check_ledger", SCRIPT)
cl = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(cl)


def clean() -> dict:
    return json.loads(CLEAN.read_text(encoding="utf-8"))


def findings(led: dict) -> list[str]:
    rep, _ = cl.check(led)
    return [s for _, s in rep.lines]


def has(lines: list[str], cls: str, check_id: str, item: str = "") -> bool:
    return any(s.startswith(cls + " |") and check_id in s and item in s for s in lines)


def run(path: Path, *extra: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, "-I", str(SCRIPT), str(path), *extra], capture_output=True, text=True)


def test_clean_fixture_passes():
    assert findings(clean()) == []
    p = run(CLEAN, "--lined")
    assert p.returncode == 0, p.stdout
    assert "VERDICT: PASS" in p.stdout and "does not prove" in p.stdout
    assert "LINED" in p.stdout


def test_clean_fixture_matches_template_and_schema():
    sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as fschema  # noqa: PLC0415

    sch = json.loads(SCHEMA.read_text(encoding="utf-8"))
    assert fschema.validate(clean(), sch) == []
    try:
        import yaml  # noqa: PLC0415
    except ImportError:
        return
    assert json.loads(json.dumps(yaml.safe_load(TEMPLATE.read_text(encoding="utf-8")))) == clean()


def test_planted_fixture_finds_all_six_defects():
    p = run(PLANTED)
    assert p.returncode == 1
    out = p.stdout
    assert has(out.splitlines(), "F1", "SS-D3", "S02 CH-B")          # vanishing person
    assert has(out.splitlines(), "F1", "SS-D1", "PR-cup.location")   # teleport across the cut
    assert has(out.splitlines(), "F1", "SS-D2", "PX-lamp.state")     # unexplained change
    assert has(out.splitlines(), "F1", "SS-D5", "L02")               # line not covered
    assert has(out.splitlines(), "F1", "SS-D6", "S01 eyeline CH-B")  # screen-relative target
    assert has(out.splitlines(), "F1", "SS-D4", "PR-book.hand")      # hand missing
    assert "VERDICT: FAIL" in out


def test_seen_but_not_present():
    led = clean()
    led["shots"][1]["visibility"]["seen"].append("CH-C")  # CH-C is present (back room) -> fine
    assert findings(led) == []
    led["shots"][0]["state_in"]["people"][2]["present"] = False
    led["shots"][0]["state_out"]["people"][2]["present"] = False
    led["shots"][0]["visibility"]["seen"].append("CH-C")
    out = findings(led)
    assert has(out, "F1", "SS-D3", "S01 CH-C")


def test_heard_only_must_be_present():
    led = clean()
    for st in ("state_in", "state_out"):
        led["shots"][1][st] = copy.deepcopy(led["shots"][1][st])
        led["shots"][1][st]["people"][2]["present"] = False
    out = findings(led)
    assert has(out, "F1", "SS-D3", "S02 CH-C")


def test_missing_camera_field_is_unknown_not_pass():
    led = clean()
    del led["shots"][1]["visibility"]["in_camera_field"]
    rep, _ = cl.check(led)
    assert rep.unknown() == 1 and rep.blocking() == 0


def test_change_cause_must_be_script_or_decision():
    led = clean()
    led["shots"][0]["changes"][0]["cause"] = "because it looks better"
    assert has(findings(led), "F1", "SS-D2", "CH-B.present")
    led["departures"] = [{"id": "DEP-1", "what": "entrance earlier", "decision": "D-9"}]
    led["shots"][0]["changes"][0]["cause"] = "D-9"
    assert not has(findings(led), "F1", "SS-D2", "CH-B.present")


def test_declared_change_not_reflected():
    led = clean()
    led["shots"][1]["changes"] = [{"entity": "PX-lamp", "field": "state", "from": "on", "to": "off", "cause": "A1",
                                   "required_action": "switch off"}]
    assert has(findings(led), "F1", "SS-D2", "PX-lamp.state")


def test_one_hand_one_item_and_absent_holder():
    led = clean()
    st = copy.deepcopy(led["shots"][2]["state_out"])
    st["items"][1].update({"holder": "CH-B", "hand": "left", "location": None})  # cup in left hand, book in both
    led["shots"][2]["state_out"] = st
    led["exit_state"] = st
    led["shots"][2]["changes"].append({"entity": "PR-cup", "field": "holder", "from": None, "to": "CH-B",
                                       "cause": "A2", "required_action": "x"})
    out = findings(led)
    assert has(out, "F1", "SS-D4", "CH-B.left hand")
    st["items"][1]["holder"] = "CH-Z"
    assert has(findings(led), "F1", "SS-D4", "PR-cup.holder")


def test_eyeline_to_absent_person_and_lens():
    led = clean()
    led["shots"][1]["eyelines"].append({"who": "CH-B", "target": "lens"})
    assert has(findings(led), "F1", "SS-D6", "S02 eyeline CH-B")
    led = clean()
    led["shots"][0]["eyelines"].append({"who": "CH-A", "target": "CH-B"})
    led["shots"][0]["state_in"]["people"][1]["present"] = False  # fine: present in state_out
    assert not any("SS-D6" in s for s in findings(led))


def test_direction_reversal_and_departure():
    led = clean()
    led["shots"][1]["movement"] = [{"who": "CH-B", "direction": "R>L"}]
    assert has(findings(led), "F4", "SS-D7", "S02 CH-B direction")
    led["shots"][1]["movement"][0]["departure"] = "DEP-2"
    assert not any("SS-D7" in s for s in findings(led))


def test_neutral_shot_resets_direction():
    led = clean()
    led["shots"][1]["movement"] = [{"who": "CH-B", "direction": "toward"}]
    led["shots"][2]["movement"] = [{"who": "CH-B", "direction": "R>L"}]
    assert not any("SS-D7" in s for s in findings(led))


def test_exit_entry_same_side():
    led = clean()
    led["shots"][0]["movement"] = [{"who": "CH-B", "direction": "L>R", "exit": "R"}]
    led["shots"][1]["movement"] = [{"who": "CH-B", "direction": "L>R", "entry": "R"}]
    assert has(findings(led), "F4", "SS-D7", "S02 CH-B entry")


def test_speaker_never_on_screen_and_off_screen_line():
    led = clean()
    led["shots"][0]["visibility"]["seen"] = ["CH-A"]
    led["shots"][0]["visibility"]["partial"] = []
    led["shots"][0]["visibility"]["in_camera_field"] = ["CH-A"]
    out = findings(led)
    assert has(out, "F4", "SS-D5", "L01")
    assert not any("L03" in s for s in out)  # O.S. line heard only: no finding


def test_time_of_day_change():
    led = clean()
    led["shots"][2]["state_out"] = copy.deepcopy(led["shots"][2]["state_out"])
    led["shots"][2]["state_out"]["time_of_day"] = "night"
    led["exit_state"] = led["shots"][2]["state_out"]
    assert has(findings(led), "F1", "SS-D8", "S03 state_out.time_of_day")


def test_exit_state_handoff():
    led = clean()
    led["exit_state"] = copy.deepcopy(led["exit_state"])
    led["exit_state"]["people"][1]["mark"] = "M9"
    assert has(findings(led), "F1", "SS-D1", "exit_state CH-B.mark")


def test_recurring_prop_without_reference():
    led = clean()
    led["items"][1]["reference"] = None
    assert has(findings(led), "F4", "SS-D9", "PR-cup")


def test_structure_units_and_frame():
    led = clean()
    led["units"] = {"length": "feet", "angle": "degrees", "time": "seconds"}
    led["frame_of_reference"] = ""
    out = findings(led)
    assert has(out, "F1", "SS-D0", "units") and has(out, "F1", "SS-D0", "frame_of_reference")


def test_usage_errors(tmp_path):
    assert subprocess.run([sys.executable, "-I", str(SCRIPT)], capture_output=True).returncode == 2
    bad = tmp_path / "x.json"
    bad.write_text('{"schema": "other"}', encoding="utf-8")
    assert run(bad).returncode == 2
    bad.write_text("{not json", encoding="utf-8")
    assert run(bad).returncode == 2
