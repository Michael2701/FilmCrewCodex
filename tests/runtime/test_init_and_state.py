"""Installation safety and context recovery (brief §18 'Context recovery', §24 'does not overwrite')."""

from __future__ import annotations

import json

from conftest import REPO, decision
from fcclib import init as fcc_init


def test_init_preserves_unrelated_content(proj):
    cm = (proj.root / "CLAUDE.md").read_text()
    assert "House rule: keep takes under 8 s." in cm and "FILMCREWCODEX:BEGIN" in cm
    s = json.loads((proj.root / ".claude/settings.json").read_text())
    assert s["model"] == "opus"
    assert "Bash(ls:*)" in s["permissions"]["allow"] and "Read(./secrets/**)" in s["permissions"]["deny"]
    assert any("echo logged" in h["command"] for e in s["hooks"]["PostToolUse"] for h in e["hooks"])
    assert list((proj.root / ".fcc/backup").glob("settings.json.*"))


def test_init_is_idempotent(proj):
    before = (proj.root / ".claude/settings.json").read_text()
    fcc_init.init(proj.root, "testfilm", anchor_policy="user", anchor=proj.anchor)
    after = json.loads((proj.root / ".claude/settings.json").read_text())
    assert after == json.loads(before)
    assert (proj.root / "CLAUDE.md").read_text().count("FILMCREWCODEX:BEGIN") == 1


def test_init_keeps_existing_project_files(proj):
    b = (proj.root / ".fcc/bindings.json").read_text()
    fcc_init.init(proj.root, "testfilm", anchor_policy="user", anchor=proj.anchor)
    assert (proj.root / ".fcc/bindings.json").read_text() == b


def test_uninstall_restores_unrelated_config(proj):
    fcc_init.uninstall(proj.root)
    cm = (proj.root / "CLAUDE.md").read_text()
    assert "FILMCREWCODEX" not in cm and "House rule" in cm
    s = json.loads((proj.root / ".claude/settings.json").read_text())
    assert ".fcc/runtime" not in json.dumps(s) and s["model"] == "opus"
    assert s["permissions"]["deny"] == ["Read(./secrets/**)"]
    assert (proj.root / "state/production.yaml").exists()


STATE = """schema: fcc.state@1
project_id: testfilm
assignment: {id: A-001, delegation: DLG-1, goal: SC-12 to accepted cut}
phase: generation
units:
  SC-12/S01: {status: accepted, attempts: 1}
  SC-12/S02: {status: needs-correction, attempts: 1}
  SC-12/S03: {status: locked, attempts: 0}
open_corrections:
  - {id: C-S02-1, unit: SC-12/S02, defect: "F1 gaze lands camera-left of target", origin: performance,
     artifact: prep/SC-12/performance.yaml, correction: "name gaze target as the kettle", status: open, tried: []}
open_questions:
  - {id: Q-1, question: "Seated or standing eye height for the mother in S05?", needs: owner}
next: ["apply C-S02-1 and revalidate S02", "generate S03"]
"""


def test_session_start_digest_recovers_state_after_restart_resume_compact(proj):
    proj.delegation()
    (proj.root / "state/production.yaml").write_text(STATE)
    for source in ("startup", "resume", "compact", "clear"):
        out = proj.hook("SessionStart", {}, event="session-start", extra={"source": source})
        ctx = out["hookSpecificOutput"]["additionalContext"]
        assert "C-S02-1" in ctx and "origin=performance" in ctx
        assert "Delegation DLG-1" in ctx and "0/100" in ctx
        assert "Q-1" in ctx and "generate S03" in ctx
        assert "accepted 1" in ctx
        assert len(ctx) <= 2100


def test_digest_reports_spend_so_resume_does_not_repeat_paid_work(proj):
    from conftest import VIDEO
    proj.delegation()
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    proj.bash(VIDEO)
    ctx = proj.hook("SessionStart", {}, event="session-start")["hookSpecificOutput"]["additionalContext"]
    assert "35/100" in ctx


def test_state_validator_flags_repeated_correction(proj):
    bad = STATE.replace("tried: []", "tried: [{change: lens 50mm}, {change: lens 50mm}]")
    (proj.root / "state/production.yaml").write_text(bad)
    r = proj.fcc("state", "validate")
    assert r.returncode == 1 and "tried twice" in r.stdout


def test_digest_is_factual_and_mentions_authority(proj):
    ctx = proj.hook("SessionStart", {}, event="session-start")["hookSpecificOutput"]["additionalContext"]
    assert "Authoritative production state" in ctx and "No valid delegation" in ctx


def test_init_from_project_copy_does_not_brick(proj):
    import subprocess, sys
    r = subprocess.run([sys.executable, "-I", str(proj.root / ".fcc/runtime/fcc.py"), "init", str(proj.root),
                        "--project-id", "testfilm", "--anchor-policy", "user", "--anchor", str(proj.anchor)],
                       capture_output=True, text=True, cwd=proj.root)
    assert r.returncode == 0, r.stderr
    assert (proj.root / ".fcc/runtime/fcc.py").exists()
    from conftest import decision
    assert decision(proj.bash("ls")) == "none"
    r = subprocess.run([sys.executable, "-I", str(proj.root / ".fcc/runtime/fcc.py"), "init", str(proj.root), "--uninstall"],
                       capture_output=True, text=True, cwd=proj.root)
    assert r.returncode == 0, r.stderr


def test_uninstall_keeps_user_rule_equal_to_fcc_rule(tmp_path):
    root = tmp_path / "p"
    (root / ".claude").mkdir(parents=True)
    (root / ".claude/settings.json").write_text(json.dumps({"permissions": {"deny": ["Edit(/reviews/**)", "Bash(rm:*)"]}}))
    fcc_init.init(root, "p", anchor_policy="user", anchor=tmp_path / "a")
    fcc_init.uninstall(root)
    s = json.loads((root / ".claude/settings.json").read_text())
    assert set(s["permissions"]["deny"]) == {"Edit(/reviews/**)", "Bash(rm:*)"}


def test_init_refuses_broken_markers_and_invalid_settings_without_changes(tmp_path):
    import pytest
    root = tmp_path / "p"
    (root / ".claude").mkdir(parents=True)
    (root / "CLAUDE.md").write_text("x\n<!-- FILMCREWCODEX:END -->\n<!-- FILMCREWCODEX:BEGIN -->\n")
    with pytest.raises(ValueError):
        fcc_init.init(root, "p", anchor_policy="user", anchor=tmp_path / "a")
    assert not (root / ".fcc").exists()
    (root / "CLAUDE.md").write_text("ok\n")
    (root / ".claude/settings.json").write_text("{bad")
    with pytest.raises(ValueError):
        fcc_init.init(root, "p", anchor_policy="user", anchor=tmp_path / "a")
    assert (root / "CLAUDE.md").read_text() == "ok\n" and not (root / ".fcc").exists()


def test_per_scope_state_files_are_digested_per_segment(proj):
    """R-1: one state file per segment (roles.state with `*`), each summarized under its scope."""
    import json as _j
    pj = proj.root / ".fcc/project.json"
    d = _j.loads(pj.read_text())
    d["roles"]["state"] = "segments/*/state/production.yaml"
    pj.write_text(_j.dumps(d))
    for seg, status in (("ep01_part01", "accepted"), ("ep01_part02", "planned")):
        f = proj.root / "segments" / seg / "state/production.yaml"
        f.parent.mkdir(parents=True)
        f.write_text(f"schema: fcc.state@1\nproject_id: testfilm\nphase: previs\nunits:\n  {seg}/001: "
                     f"{{status: {status}, attempts: 0}}\nnext: [continue {seg}]\n")
    out = proj.fcc("state", "digest").stdout
    assert "[ep01_part01] Units: accepted 1." in out and "[ep01_part02] Units: planned 1." in out
    assert proj.fcc("state", "validate").returncode == 0


# --- Directing role (owner 2026-11-25): production questions are decided, not escalated ------------------------------

def _state_with(proj, questions: str = "[]", decisions: str = "[]") -> None:
    (proj.root / "state/production.yaml").write_text(
        "schema: fcc.state@1\nproject_id: testfilm\nphase: previs\nunits: {}\n"
        f"open_questions: {questions}\ndecisions_applied: {decisions}\n")


def _set_director(proj, role: str | None) -> None:
    pj = proj.root / ".fcc/project.json"
    d = json.loads(pj.read_text())
    if role is None:
        d.pop("authority", None)
    else:
        d["authority"] = {"director": role}
    pj.write_text(json.dumps(d))


def test_question_to_director_is_a_state_problem_when_filmcrewcodex_directs(proj):
    """The reference production's Q1–Q5 failure: camera/framing questions sent to a 'director' the agent itself is."""
    _set_director(proj, "filmcrewcodex")
    _state_with(proj, "[{id: Q5, to: director, unit: SC-12/S03, question: 'crop the head or the bag?'}]")
    r = proj.fcc("state", "validate")
    assert r.returncode == 1 and "directing role is FilmCrewCodex" in r.stdout and "reserved_basis" in r.stdout
    ctx = proj.fcc("state", "digest").stdout
    assert "Directing role: FilmCrewCodex" in ctx and "NO RESERVED BASIS" in ctx


def test_default_director_is_filmcrewcodex(proj):
    _set_director(proj, None)
    _state_with(proj, "[{id: Q1, to: director, question: 'start frame at entry?'}]")
    assert proj.fcc("state", "validate").returncode == 1


def test_reserved_question_to_owner_is_valid(proj):
    _state_with(proj, "[{id: Q9, to: owner, reserved_basis: dialogue, question: 'the line in 006.4 contradicts 003'}]")
    assert proj.fcc("state", "validate").returncode == 0


def test_question_without_reserved_basis_is_flagged(proj):
    _state_with(proj, "[{id: Q3, to: owner, question: 'where should the switch go?'}]")
    r = proj.fcc("state", "validate")
    assert r.returncode == 1 and "only reserved decisions are escalated" in r.stdout


def test_closed_questions_are_history_not_problems(proj):
    _state_with(proj, "[{id: Q2, to: director, status: resolved, question: x}]")
    assert proj.fcc("state", "validate").returncode == 0


def test_external_director_project_may_ask_its_director(proj):
    _set_director(proj, "external")
    _state_with(proj, "[{id: Q4, to: director, question: '180 line between 006.3 and 006.4'}]")
    assert proj.fcc("state", "validate").returncode == 0


def test_superseding_decision_needs_alternatives_evidence_rationale(proj):
    _state_with(proj, decisions="[{id: D1, decision: 'camera 006.2 moved', supersedes: 'director 2026-11-25 C-D'}]")
    r = proj.fcc("state", "validate")
    assert r.returncode == 1 and "alternatives, evidence, rationale" in r.stdout
    _state_with(proj, decisions="[{id: D1, decision: 'camera 006.2 moved', supersedes: 'C-D', alternatives: [A, B],"
                                " evidence: renders/x.png, why: 'bag reads, entry readable'}]")
    assert proj.fcc("state", "validate").returncode == 0


def test_claude_block_states_the_directing_role():
    text = fcc_init.claude_block("x")
    assert "you are the director" in text and "Professional uncertainty is not a reason to ask" in text
    assert "major direction" not in text


def test_doctor_flags_legacy_executor_role_in_project_instructions(proj):
    from fcclib import readiness
    from fcclib.project import load
    _set_director(proj, "filmcrewcodex")
    cm = proj.root / "CLAUDE.md"
    cm.write_text("Claude Code is the technical executor; it never changes directing.\n" + cm.read_text())
    row = readiness.directing_role_check(load(proj.root))
    assert not row["ok"] and row["severity"] == "recommendation" and "technical executor" in row["detail"]
    cm.write_text(cm.read_text().replace("Claude Code is the technical executor; it never changes directing.\n", ""))
    assert readiness.directing_role_check(load(proj.root))["ok"]


def test_claude_block_names_the_projects_state_role(tmp_path):
    """ADR-0039 (C12): the managed block prints `roles.state`, not a fixed path; a per-scope pattern gets no root stub."""
    assert "`state/production.yaml`" in fcc_init.claude_block("x")
    pj = tmp_path / "project.json"
    data = json.loads((REPO / "runtime/templates/project.json").read_text())
    data["roles"]["state"] = "segments/*/state/production.yaml"
    pj.write_text(json.dumps(data))
    root = tmp_path / "film"
    root.mkdir()
    fcc_init.init(root, "film", anchor_policy="user", anchor=tmp_path / "none", project_json=pj)
    text = (root / "CLAUDE.md").read_text()
    assert "Authoritative production state is `segments/*/state/production.yaml`" in text
    assert "`state/production.yaml` —" not in text
    assert not (root / "state/production.yaml").exists() and (root / "state/locks").is_dir()
