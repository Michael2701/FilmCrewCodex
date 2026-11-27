"""Professional telemetry (ADR-0030): automatic events at the hook boundaries, portable JSONL, never decisive."""
from __future__ import annotations

import json

from conftest import VIDEO, decision


def events(proj) -> list[dict]:
    p = proj.root / ".fcc/telemetry/events.jsonl"
    return [json.loads(l) for l in p.read_text().splitlines()] if p.exists() else []


def test_skill_invocation_is_recorded_with_the_skill_version_hash(proj):
    man = json.loads((proj.root / ".fcc/runtime/skills_manifest.json").read_text())
    out = proj.hook("Skill", {"skill": "fcc-core:fcc-wf-previs", "args": "SC-12"}, extra={"tool_use_id": "tu-1"})
    assert decision(out) in ("none", "context")
    ev = [e for e in events(proj) if e["type"] == "skill.invoked"]
    assert len(ev) == 1
    e = ev[0]
    assert e["schema"] == "fcc.event@1" and e["skill"] == "fcc-wf-previs" and e["skill_plugin"] == "fcc-core"
    assert e["skill_sha256"] == man["skills"]["fcc-wf-previs"]["sha256"] and e["skill_kind"] == "workflow"
    assert e["library_sha256"] == man["library_sha256"] and e["fcc_version"] == man["fcc_version"]
    assert e["project_id"] == "testfilm" and e["tool_use_id"] == "tu-1" and e["invocation"] == "model"


def test_replayed_hook_call_keeps_the_same_event_id(proj):
    for _ in range(2):
        proj.hook("Skill", {"skill": "fcc-directing"}, extra={"tool_use_id": "tu-9"})
    ids = {e["event_id"] for e in events(proj) if e["type"] == "skill.invoked"}
    assert len(ids) == 1           # consumers collapse duplicates by event_id


def test_unknown_skill_is_marked_not_guessed(proj):
    proj.hook("Skill", {"skill": "some-other-plugin:helper"}, extra={"tool_use_id": "tu-2"})
    e = [e for e in events(proj) if e["type"] == "skill.invoked"][0]
    assert e["known_skill"] is False and "skill_sha256" not in e


def test_denied_paid_call_and_protection_denial_are_recorded(proj):
    out = proj.bash(VIDEO)
    assert decision(out) == "deny"
    proj.hook("Edit", {"file_path": str(proj.root / ".fcc/telemetry/events.jsonl"), "old_string": "a", "new_string": "b"})
    den = [e for e in events(proj) if e["type"] == "gate.denied"]
    assert den[0]["gate"] == "G-AUTH" and den[0]["unit"] == "SC-12/S03" and den[0]["tool"] == "Bash"
    assert den[1]["tool"] == "Edit" and den[1]["gate"] == "PROTECTED-PATH"   # the spool itself is a control path


def test_review_request_records_the_packet(proj):
    proj.hook("Agent", {"subagent_type": "general-purpose", "prompt": "Review packet: SC-12-plan-1"},
              extra={"tool_use_id": "tu-3"})
    e = [e for e in events(proj) if e["type"] == "agent.requested"][0]
    assert e["packet"] == "SC-12-plan-1" and e["subagent_type"] == "general-purpose"


def test_session_start_and_compaction_are_recorded(proj):
    proj.hook("", {}, event="session-start", extra={"hook_event_name": "SessionStart", "source": "compact"})
    e = [e for e in events(proj) if e["type"] == "session.started"][0]
    assert e["start_source"] == "compact"


def test_owner_prompt_is_counted_but_never_stored(proj):
    secret = "my passphrase is hunter2 and the plot twist is the butler"
    proj.hook("", {}, event="user-prompt", extra={"hook_event_name": "UserPromptSubmit", "prompt": secret})
    proj.hook("", {}, event="user-prompt", extra={"hook_event_name": "UserPromptSubmit",
                                                   "prompt": "/fcc-core:fcc-wf-produce-scene SC-12"})
    raw = (proj.root / ".fcc/telemetry/events.jsonl").read_text()
    assert "hunter2" not in raw and "butler" not in raw and "SC-12" not in raw
    p = [e for e in events(proj) if e["type"] == "prompt.submitted"]
    assert p[0]["chars"] == len(secret) and "command" not in p[0]
    assert p[1]["command"] == "fcc-core:fcc-wf-produce-scene" and p[1]["skill"] == "fcc-wf-produce-scene"
    assert p[1]["invocation"] == "explicit" and p[1]["skill_kind"] == "workflow"


def test_telemetry_failure_never_changes_the_decision_and_is_not_silent(proj):
    (proj.root / ".fcc/telemetry").mkdir(parents=True, exist_ok=True)
    (proj.root / ".fcc/telemetry/events.jsonl").mkdir()          # the spool cannot be written
    assert decision(proj.bash(VIDEO)) == "deny"                  # the gate decision is unchanged
    assert decision(proj.hook("Skill", {"skill": "fcc-directing"}, extra={"tool_use_id": "x"})) in ("none", "context")
    err = (proj.root / ".fcc/telemetry/emit_errors.log").read_text()
    assert "skill.invoked" in err and "gate.denied" in err


def test_installed_manifest_declares_every_workflow_requirement(proj):
    man = json.loads((proj.root / ".fcc/runtime/skills_manifest.json").read_text())
    wfs = {k: v for k, v in man["skills"].items() if v["kind"] == "workflow" and k != "fcc-init"}
    assert len(wfs) == 12 and all(v["requires_mode"] in ("all", "per-stage") for v in wfs.values())
    assert all(r in man["skills"] for v in wfs.values() for r in v["requires"])
    settings = json.loads((proj.root / ".claude/settings.json").read_text())
    assert "UserPromptSubmit" in settings["hooks"]
    assert "Edit(/.fcc/telemetry/**)" in settings["permissions"]["deny"]


def test_every_emitted_event_matches_the_published_schema(proj):
    from fcclib import schema
    s = json.loads((proj.root / ".fcc/runtime/schemas/fcc-event.schema.json").read_text())
    proj.hook("", {}, event="session-start", extra={"hook_event_name": "SessionStart", "source": "resume"})
    proj.hook("", {}, event="user-prompt", extra={"hook_event_name": "UserPromptSubmit", "prompt": "/fcc-wf-review x"})
    proj.hook("Skill", {"skill": "fcc-core:fcc-directing", "args": "x" * 500}, extra={"tool_use_id": "a1"})
    proj.hook("Agent", {"subagent_type": "fcc-core:fcc-reviewer", "prompt": "Review packet: P-1"}, extra={"tool_use_id": "a2"})
    proj.bash(VIDEO)
    proj.hook("", {}, event="subagent-stop", extra={"hook_event_name": "SubagentStop", "agent_type": "general-purpose",
                                                    "agent_id": "ag1", "last_assistant_message": "PACKET: P-1\nVERDICT: PASS"})
    evs = events(proj)
    assert {e["type"] for e in evs} == {"session.started", "prompt.submitted", "skill.invoked", "agent.requested",
                                        "gate.denied", "agent.stopped"}
    for e in evs:
        assert schema.validate(e, s) == [], (e["type"], schema.validate(e, s))
    assert [e for e in evs if e["type"] == "skill.invoked"][0]["args_chars"] == 500


def test_injected_turns_are_not_counted_as_the_owner(proj):
    """A finished background task is delivered as a prompt (UserPromptSubmit fires): origin system, no command."""
    proj.hook("", {}, event="user-prompt", extra={"hook_event_name": "UserPromptSubmit",
                                                   "prompt": "<task-notification>\n<task-id>b1</task-id>..."})
    proj.hook("", {}, event="user-prompt", extra={"hook_event_name": "UserPromptSubmit", "prompt": "da prodolzay"})
    p = [e for e in events(proj) if e["type"] == "prompt.submitted"]
    assert [e["origin"] for e in p] == ["system", "owner"] and "command" not in p[0]


def _raw_hook(proj, payload_text: str, event: str = "pretooluse"):
    import os, subprocess
    settings = json.loads((proj.root / ".claude/settings.json").read_text())
    ev = {"pretooluse": "PreToolUse", "user-prompt": "UserPromptSubmit", "session-start": "SessionStart",
          "subagent-stop": "SubagentStop"}[event]
    h = settings["hooks"][ev][0]["hooks"][0]
    args = [a.replace("${CLAUDE_PROJECT_DIR}", str(proj.root)) for a in h["args"]]
    env = {"PATH": os.environ["PATH"], "HOME": os.environ.get("HOME", ""), "CLAUDE_PROJECT_DIR": str(proj.root)}
    return subprocess.run([h["command"], *args], input=payload_text, capture_output=True, text=True, cwd=proj.root,
                          env=env, timeout=20)


def test_corrupt_manifest_or_non_object_input_never_fails_the_hook(proj):
    (proj.root / ".fcc/runtime/skills_manifest.json").chmod(0o644)
    (proj.root / ".fcc/runtime/skills_manifest.json").write_text("[1, 2]")
    r = _raw_hook(proj, json.dumps({"session_id": "t", "cwd": str(proj.root), "hook_event_name": "PreToolUse",
                                    "tool_name": "Skill", "tool_input": {"skill": "fcc-directing"}, "tool_use_id": "x"}))
    assert r.returncode == 0, r.stderr
    r = _raw_hook(proj, "[1]")                                   # valid JSON, not an object: the gate denies, exit 0
    assert r.returncode == 0 and json.loads(r.stdout)["hookSpecificOutput"]["permissionDecision"] == "deny"
    for ev in ("user-prompt", "session-start", "subagent-stop"):
        assert _raw_hook(proj, "[1]", ev).returncode == 0


def test_a_lock_held_on_the_spool_cannot_stall_the_hook(proj):
    import fcntl, time
    sp = proj.root / ".fcc/telemetry/events.jsonl"
    sp.parent.mkdir(parents=True, exist_ok=True)
    sp.touch()
    with open(sp, "a") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)                         # e.g. `flock events.jsonl sleep 600 &`
        t0 = time.monotonic()
        assert decision(proj.bash(VIDEO)) == "deny"
        proj.hook("Skill", {"skill": "fcc-directing"}, extra={"tool_use_id": "lk"})
        assert time.monotonic() - t0 < 10
    assert {e["type"] for e in events(proj)} >= {"gate.denied", "skill.invoked"}


def test_skill_arguments_are_not_stored(proj):
    proj.hook("Skill", {"skill": "fcc-directing", "args": "the owner said: secret plot point"}, extra={"tool_use_id": "q"})
    raw = (proj.root / ".fcc/telemetry/events.jsonl").read_text()
    assert "secret plot" not in raw and '"args_chars": 33' in raw
