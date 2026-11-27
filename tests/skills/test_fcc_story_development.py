"""Tests for src/skills/fcc-story-development/scripts/check_notes.py (stdlib + pytest, no network)."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/skills/fcc-story-development"
SCRIPT = SKILL / "scripts/check_notes.py"
sys.path.insert(0, str(SKILL / "scripts"))

import check_notes  # noqa: E402

BASE = {
    "kind": "consolidated_notes",
    "draft": {"id": "EP02", "version": "draft 3", "status": "draft"},
    "sources_received": [
        {"id": "S1", "who": "owner", "role": "owner", "date": "2026-11-20", "ref": "notes/owner.md"},
        {"id": "S2", "who": "director", "role": "director", "date": "2026-11-20", "ref": "notes/director.md"},
        {"id": "SD", "who": "fcc-story-development", "role": "script-editor", "date": "2026-11-25", "ref": "self"},
    ],
    "notes": [
        {"id": "N1", "priority": 1, "class": "F4", "target": "SC-08", "sources": ["S2", "SD"],
         "diagnosis": "the neighbour refuses help exactly as in SC-05, so the audience learns nothing new",
         "rule": "CK-04.D2", "prescription": {"kind": "suggestion", "options": ["merge", "writer's choice"]},
         "reserved": False, "route": "writer-note"},
    ],
    "conflicts": [
        {"id": "Q1", "target": "ending", "positions": [{"source": "S1", "position": "her face"},
                                                        {"source": "S2", "position": "empty kitchen"}],
         "decision_owner": "owner", "question": "Which image closes the episode?"},
    ],
    "declined": [{"note": "open the episode on the funeral", "source": "S1", "declined_by": "owner",
                  "date": "2026-11-10", "reason": "keeps the reveal"}],
}


def rules(findings):
    return [f[3].split()[0] for f in findings]


def blocking(findings):
    return [f for f in findings if f[0] <= 3]


def test_clean_set_passes():
    assert check_notes.check(copy.deepcopy(BASE)) == []


def test_missing_status_is_blocking():
    d = copy.deepcopy(BASE)
    d["draft"].pop("status")
    f = check_notes.check(d)
    assert "NC-01" in rules(blocking(f))


def test_locked_draft_writer_note_routed_to_change_request():
    d = copy.deepcopy(BASE)
    d["draft"]["status"] = "locked"
    f = check_notes.check(d)
    assert any(x[3].startswith("NC-05") for x in blocking(f))
    d["notes"][0]["route"] = "change-request"
    f = check_notes.check(d)
    assert any("reserved" in x[1] for x in blocking(f))
    d["notes"][0]["reserved"] = True
    assert blocking(check_notes.check(d)) == []


def test_human_source_without_ref_is_invented_opinion():
    d = copy.deepcopy(BASE)
    d["sources_received"][1].pop("ref")
    assert "NC-12" in rules(blocking(check_notes.check(d)))


def test_unknown_source_and_required_fix_on_craft_note():
    d = copy.deepcopy(BASE)
    d["notes"][0]["sources"] = ["S9"]
    d["notes"][0]["prescription"] = {"kind": "required-fix"}
    r = rules(blocking(check_notes.check(d)))
    assert "NC-11" in r and "NC-04" in r


def test_consolidator_resolving_human_conflict_is_blocking():
    d = copy.deepcopy(BASE)
    d["conflicts"][0]["resolution"] = "end on her face"
    assert "NC-07" in rules(blocking(check_notes.check(d)))
    d["conflicts"][0]["positions"] = d["conflicts"][0]["positions"][:1]
    f = blocking(check_notes.check(d))
    assert any(x[1] == "Q1.positions" for x in f)


def test_duplicates_generic_and_declined_are_advisory():
    d = copy.deepcopy(BASE)
    d["notes"].append({"id": "N2", "priority": 2, "class": "F4", "target": "SC-08", "sources": ["S1"],
                       "diagnosis": "doesn't work", "rule": "CK-04.D2", "prescription": {"kind": "none"},
                       "reserved": False, "route": "writer-note"})
    d["notes"].append({"id": "N3", "priority": 3, "class": "F5", "target": "opening", "sources": ["S2"],
                       "diagnosis": "open the episode on the funeral", "prescription": {"kind": "none"},
                       "reserved": False, "route": "writer-note"})
    f = check_notes.check(d)
    r = rules(f)
    assert {"NC-06", "NC-08", "NC-09"} <= set(r)
    assert blocking(f) == []


def test_blocking_class_without_rule_is_demoted_advice():
    d = copy.deepcopy(BASE)
    d["notes"][0]["class"] = "F2"
    d["notes"][0].pop("rule")
    f = check_notes.check(d)
    assert "NC-03" in rules(f) and blocking(f) == []


DELTA = {
    "kind": "bible_delta",
    "deltas": [{"id": "BD-03", "type": "contradiction", "fact": "when she learns he is alive",
                "bible_entry": "B-41", "bible_text": "She learns her brother is alive at the end of EP02 (SC-31).",
                "proposed_text": None,
                "evidence": [{"source": "EP03 locked", "scene": "SC-07", "quote": "You're telling me he's alive?"}],
                "resolution_route": "owner-question", "status": "proposed"}],
}
BIBLE = {"entries": [{"id": "B-41", "text": "She learns her brother is alive at the end of EP02 (SC-31)."},
                     {"id": "B-50", "text": "Brother: port clerk until his disappearance."}]}


def test_delta_clean_with_bible():
    assert check_notes.check(copy.deepcopy(DELTA), check_notes.bible_map(BIBLE)) == []


def test_delta_approved_stale_and_unrouted():
    d = copy.deepcopy(DELTA)
    d["deltas"][0]["status"] = "applied"
    d["deltas"][0]["bible_text"] = "She learns it in EP01."
    d["deltas"][0]["resolution_route"] = None
    r = rules(blocking(check_notes.check(d, check_notes.bible_map(BIBLE))))
    assert {"BD-01", "BD-04", "BD-05"} <= set(r)


def test_delta_new_duplicate_and_missing_evidence():
    d = {"kind": "bible_delta", "deltas": [{"id": "BD-01", "type": "new", "fact": "brother job",
                                            "proposed_text": "Brother: port clerk until his disappearance.",
                                            "evidence": [], "status": "proposed"}]}
    f = check_notes.check(d, check_notes.bible_map(BIBLE))
    assert "BD-02" in rules(blocking(f)) and "BD-06" in rules(f)


def test_cli_templates_pass_and_usage_error(tmp_path):
    for t in ("consolidated-notes.yaml", "bible-delta.yaml"):
        p = subprocess.run([sys.executable, "-I", str(SCRIPT), str(SKILL / "assets/templates" / t)],
                           capture_output=True, text=True)
        if "needs PyYAML" in p.stderr:
            return
        assert p.returncode == 0, p.stdout + p.stderr
        assert "does not prove" in p.stdout
    bad = tmp_path / "x.json"
    bad.write_text(json.dumps({"kind": "other"}), encoding="utf-8")
    p = subprocess.run([sys.executable, "-I", str(SCRIPT), str(bad)], capture_output=True, text=True)
    assert p.returncode == 2
    j = tmp_path / "n.json"
    d = copy.deepcopy(BASE)
    d["draft"]["status"] = "locked"
    j.write_text(json.dumps(d), encoding="utf-8")
    p = subprocess.run([sys.executable, "-I", str(SCRIPT), str(j)], capture_output=True, text=True)
    assert p.returncode == 1 and "NC-05" in p.stdout
