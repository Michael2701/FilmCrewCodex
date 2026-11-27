"""Tests for src/skills/fcc-screenwriting/scripts (scan_screenplay.py, check_revision_proposal.py). stdlib + pytest."""

from __future__ import annotations

import copy
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/skills/fcc-screenwriting"
sys.path.insert(0, str(SKILL / "scripts"))

import check_revision_proposal as crp  # noqa: E402
import scan_screenplay as scan  # noqa: E402

CT04 = ROOT / "evals/fixtures/courtroom-1957/screenplay/CT-04.md"
SC12 = ROOT / "evals/fixtures/dialogue-scene/screenplay/SC-12.md"


def rule_ids(findings):
    return [f[3].split()[0] for f in findings]


# ---------- scan_screenplay ----------

def test_courtroom_fixture_flags_camera_extension_and_first_time():
    f = scan.scan(CT04.read_text(encoding="utf-8"))
    r = rule_ids(f)
    assert "SW-P1" in r and "SW-A1" in r
    assert any("for the first time" in x[2] for x in f)
    assert "SW-C1" not in r  # all speakers introduced in the action


def test_clean_standard_layout_passes():
    text = """INT. STATION PLATFORM - DAY

TOMAS waits by the bench. His brother ELIAS steps off the train with one bag.

ELIAS
You got thin.

TOMAS
You got a bag.

Elias sets the bag down between them.
"""
    assert scan.scan(text) == []


def test_flags_each_heuristic():
    text = """INT. OFFICE - NIGHT

MAEVE sits at the ledger. She realises he lied. She is sad. We see her from behind, frame left.

MAEVE
(turns to the window)
I'm so frustrated with you.

CAPTAIN
Steady as she goes.
"""
    r = rule_ids(scan.scan(text))
    for rid in ("SW-A1", "SW-A2", "SW-A3", "SW-P1", "SW-D1", "SW-C1"):
        assert rid in r, rid


def test_offscreen_speaker_not_presence_flag_and_long_paragraph():
    text = "EXT. FIELD - DAY\n\n" + " ".join(["The wheat bends."] * 25) + "\n\nVOICE (V.O.): Come home.\n"
    r = rule_ids(scan.scan(text))
    assert "SW-L1" in r and "SW-C1" not in r


def test_dialogue_before_heading_and_cli_exit_codes(tmp_path):
    f = scan.scan("ANNA: Hello.\n")
    assert "SW-F1" in rule_ids(f)
    p = tmp_path / "ok.txt"
    p.write_text("INT. ROOM - DAY\n\nANNA sits.\n\nANNA: Hello.\n", encoding="utf-8")
    run = subprocess.run([sys.executable, "-I", str(SKILL / "scripts/scan_screenplay.py"), str(p)],
                         capture_output=True, text=True)
    assert run.returncode == 0 and "does not prove" in run.stdout
    run = subprocess.run([sys.executable, "-I", str(SKILL / "scripts/scan_screenplay.py"), str(CT04)],
                         capture_output=True, text=True)
    assert run.returncode == 1
    run = subprocess.run([sys.executable, "-I", str(SKILL / "scripts/scan_screenplay.py")], capture_output=True,
                         text=True)
    assert run.returncode == 2


# ---------- check_revision_proposal ----------

ITEM = {"id": "R1", "scene": "CT-04", "page": None, "original": "HALLORAN (O.S. for the jury shot): Order.",
        "proposed": "HALLORAN (O.S.): Order.", "type": "format",
        "reason": {"ref": "production", "text": "camera note in an extension"}, "meaning_change": "none",
        "story_impact": None, "voice_risk": "low",
        "impact": {"departments": ["directing"], "units": ["CT-04"], "invalidates": []},
        "reserved": True, "status": "draft-for-owner"}
DOC = {"kind": "revision_proposal", "screenplay": {"id": "CT-04", "status": "locked", "sha256": None,
                                                   "writer_of_record": "J. Doe"},
       "decision_owner": "owner", "items": [ITEM]}


def run_check(doc, text=None, sha=None):
    return crp.check(doc, text if text is not None else CT04.read_text(encoding="utf-8"), sha)


def test_valid_proposal_passes():
    assert run_check(copy.deepcopy(DOC)) == []


def test_paraphrased_original_and_self_acceptance_blocking():
    d = copy.deepcopy(DOC)
    d["items"][0]["original"] = "HALLORAN says order"
    d["items"][0]["status"] = "accepted"
    r = rule_ids(f for f in run_check(d) if f[0] <= 3)
    assert "RP-03" in r and "RP-06" in r


def test_dialogue_change_never_meaning_neutral_and_needs_story_impact():
    d = copy.deepcopy(DOC)
    d["items"][0].update({"type": "dialogue", "original": "ODELL: I saw him.", "proposed": "ODELL: It was him."})
    r = rule_ids(f for f in run_check(d) if f[0] <= 3)
    assert "RP-04" in r
    d["items"][0]["meaning_change"] = "possible"
    r = rule_ids(f for f in run_check(d) if f[0] <= 3)
    assert "RP-04" in r  # story_impact still missing
    d["items"][0]["story_impact"] = "certainty shifts from sight to identification"
    assert [f for f in run_check(d) if f[0] <= 3] == []


def test_flag_without_text_needs_question_and_locked_needs_reserved():
    d = copy.deepcopy(DOC)
    d["items"][0].update({"type": "unfilmable-flag", "original": "ODELL looks at TOMAS for the first time.",
                          "proposed": None, "reserved": False})
    f = run_check(d)
    assert "RP-10" in rule_ids(x for x in f if x[0] <= 3)
    assert "RP-07" in rule_ids(f)
    d["items"][0]["type"] = "format"
    assert "RP-07" in rule_ids(x for x in run_check(d) if x[0] <= 3)


def test_machine_author_and_hash_mismatch():
    d = copy.deepcopy(DOC)
    d["screenplay"]["writer_of_record"] = "fcc-screenwriting"
    d["screenplay"]["sha256"] = "0" * 64
    real = hashlib.sha256(CT04.read_bytes()).hexdigest()
    r = rule_ids(x for x in run_check(d, sha=real) if x[0] <= 3)
    assert "RP-01" in r and "RP-09" in r
    d["screenplay"]["writer_of_record"] = "J. Doe"
    d["screenplay"]["sha256"] = real
    assert [x for x in run_check(d, sha=real) if x[0] <= 3] == []


def test_without_locked_text_verbatim_is_unknown_not_pass():
    f = crp.check(copy.deepcopy(DOC), None, None)
    assert any("UNKNOWN" in x[3] for x in f)


def test_cli_template_and_json(tmp_path):
    tpl = SKILL / "assets/templates/revision-proposal.yaml"
    run = subprocess.run([sys.executable, "-I", str(SKILL / "scripts/check_revision_proposal.py"), str(tpl),
                          "--locked", str(CT04)], capture_output=True, text=True)
    if "needs PyYAML" not in run.stderr:
        assert run.returncode == 0, run.stdout + run.stderr
    d = copy.deepcopy(DOC)
    d["items"][0]["original"] = "ANNA sits at the table with her blue mug."
    j = tmp_path / "p.json"
    j.write_text(json.dumps(d), encoding="utf-8")
    run = subprocess.run([sys.executable, "-I", str(SKILL / "scripts/check_revision_proposal.py"), str(j),
                          "--locked", str(SC12)], capture_output=True, text=True)
    assert run.returncode == 0, run.stdout  # the original exists in SC-12
    run = subprocess.run([sys.executable, "-I", str(SKILL / "scripts/check_revision_proposal.py"), str(j),
                          "--locked", str(CT04)], capture_output=True, text=True)
    assert run.returncode == 1 and "RP-03" in run.stdout
