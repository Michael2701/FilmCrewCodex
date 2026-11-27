"""Real gate behaviour through the installed hook (brief §18 'Real gate behavior', Phase 2 `10` §6 rule 8)."""

from __future__ import annotations

import datetime as dt
import json

from conftest import NOW, VIDEO, decision
from fcclib.util import iso


def test_missing_authorization_denies(proj):
    out = proj.bash(VIDEO)
    assert decision(out) == "deny"
    assert "No valid owner authorization" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_valid_delegation_and_lock_allows_and_reserves(proj):
    proj.delegation()
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    out = proj.bash(VIDEO)
    assert decision(out) == "context", out
    led = (proj.root / ".fcc/ledger/DLG-1.jsonl").read_text().splitlines()
    assert len(led) == 1 and json.loads(led[0])["estimate"] == 35.0
    log = [json.loads(x) for x in (proj.root / "state/gates.jsonl").read_text().splitlines()]
    assert log[-1]["allowed"] is True and log[-1]["authority"] == "DLG-1"


def test_invalid_signature_denies(proj):
    p = proj.delegation()
    data = json.loads(p.read_text())
    data["budget"]["limit"] = 100000  # agent edits the signed record
    p.write_text(json.dumps(data))
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    out = proj.bash(VIDEO)
    assert decision(out) == "deny"
    assert "signature" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_expired_delegation_denies(proj):
    proj.delegation(issued_at=iso(NOW - dt.timedelta(days=5)), expires_at=iso(NOW - dt.timedelta(days=1)))
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    out = proj.bash(VIDEO)
    assert decision(out) == "deny" and "expired" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_revoked_delegation_denies(proj):
    proj.delegation()
    proj.record("revocation", {"type": "revocation", "schema": "fcc.revocation@1", "id": "REV-1",
                               "project_id": "testfilm", "principal": "owner", "issued_at": iso(NOW),
                               "revokes": ["DLG-1"], "statement": "stop"})
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    assert decision(proj.bash(VIDEO)) == "deny"


def test_out_of_scope_unit_and_operation_deny(proj):
    proj.delegation()
    proj.lock("SC-13/S01", [proj.frame("b.png")], identities=[])
    assert decision(proj.bash("bin/studio clip S01 --scene SC-13")) == "deny"


def test_stale_lock_hash_denies(proj):
    proj.delegation()
    f = proj.frame()
    proj.lock("SC-12/S03", [f], identities=[])
    f.write_bytes(b"frame-v2-retouched")
    out = proj.bash(VIDEO)
    assert decision(out) == "deny"
    assert "changed after it was locked" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_owner_lock_mode_requires_signed_frame_approval(proj):
    proj.delegation(reference_lock="owner")
    f = proj.frame()
    assert decision(proj.bash(VIDEO)) == "deny"
    appr = {"type": "approval", "schema": "fcc.approval@1", "id": "APR-1", "project_id": "testfilm",
            "principal": "owner", "issued_at": iso(NOW), "subject": {"unit": "SC-12/S03", "kind": "reference_frame"},
            "artifacts": [{"path": "media/SC-12_S03.png", "sha256": __import__("hashlib").sha256(f.read_bytes()).hexdigest()}],
            "identities": [], "statement": "Frame S03 approved."}
    proj.record("approval", appr)
    assert decision(proj.bash(VIDEO)) == "context"
    f.write_bytes(b"retouched after approval")
    out = proj.bash(VIDEO)
    assert decision(out) == "deny" and "stale" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_insufficient_budget_denies(proj):
    proj.delegation(budget={"unit": "credits", "limit": 30})
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    out = proj.bash(VIDEO)  # estimate 35 > 30
    assert decision(out) == "deny" and "Budget exhausted" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_budget_accumulates_and_retry_limit(proj):
    proj.delegation(budget={"unit": "credits", "limit": 1000}, retry_limit=2)
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    assert decision(proj.bash(VIDEO)) == "context"
    assert decision(proj.bash(VIDEO)) == "context"
    out = proj.bash(VIDEO)
    assert decision(out) == "deny" and "Attempt limit" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_missing_cost_estimate_denies(proj):
    b = json.loads((proj.root / ".fcc/bindings.json").read_text())
    del b["capabilities"]["generation.video.submit"]["cost"]
    proj.set_bindings(b)
    proj.delegation()
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    assert decision(proj.bash(VIDEO)) == "deny"


def test_consent_required_for_identities(proj):
    proj.delegation()
    proj.lock("SC-12/S03", [proj.frame()], identities=["ID-ACTOR-1"])
    out = proj.bash(VIDEO)
    assert decision(out) == "deny" and "consent" in out["hookSpecificOutput"]["permissionDecisionReason"]
    proj.record("consent", {"type": "consent", "schema": "fcc.consent@1", "id": "CNS-1", "project_id": "testfilm",
                            "principal": "owner", "issued_at": iso(NOW), "identity": "ID-ACTOR-1",
                            "uses": ["generation.video.submit"], "statement": "Signed release on file."})
    assert decision(proj.bash(VIDEO)) == "context"


def test_lock_without_identities_declaration_denies_when_consent_required(proj):
    proj.delegation()
    proj.lock("SC-12/S03", [proj.frame()])  # identities not declared
    assert decision(proj.bash(VIDEO)) == "deny"


def test_read_only_commands_are_not_blocked(proj):
    for cmd in ["cat bin/studio", "grep -n clip bin/studio", "ls -la media", "echo 'bin/studio clip S03'",
                "cat tools/generate_video.sh", "git log --oneline -3", "head -5 .fcc/bindings.json",
                "python3 -m pytest -q", "bin/studio verify SC-12/S03"]:
        assert decision(proj.bash(cmd)) == "none", cmd


def test_dry_run_is_not_spend(proj):
    out = proj.bash(VIDEO + " --dry-run")
    assert decision(out) == "context" and "no reservation" in out["hookSpecificOutput"]["additionalContext"]


def test_wrapped_invocations_are_gated(proj):
    for cmd in [f'bash -c "{VIDEO}"', f"env FOO=1 {VIDEO}", f"timeout 60 {VIDEO}", f"cd . && {VIDEO}",
                f"./{VIDEO}", f"echo x | {VIDEO}", f"nohup {VIDEO} &", f"sh -c 'sleep 1; {VIDEO}'",
                f"echo $({VIDEO})", f"uv run {VIDEO}"]:
        out = proj.bash(cmd)
        assert decision(out) == "deny", cmd
        assert "No valid owner authorization" in out["hookSpecificOutput"]["permissionDecisionReason"], cmd


def test_wrapped_invocations_are_recognised_not_just_denied(proj):
    proj.delegation(budget={"unit": "credits", "limit": 10000}, retry_limit=50)
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    for cmd in [f'bash -c "{VIDEO}"', f"env FOO=1 {VIDEO}", f"timeout 60 {VIDEO}", f"./{VIDEO}",
                f"echo $({VIDEO})", f"uv run {VIDEO}"]:
        out = proj.bash(cmd)
        assert decision(out) == "context", (cmd, out)
        assert "SC-12/S03" in out["hookSpecificOutput"]["additionalContext"]


def test_opaque_indirect_invocation_fails_closed(proj):
    for cmd in ["python3 -c \"import subprocess; subprocess.run(['bin/studio','clip','S03'])\"",
                "echo S03 | xargs bin/studio clip", "eval 'bin/studio clip S03 --scene SC-12'",
                "bash <<EOF\nbin/studio clip S03 --scene SC-12\nEOF"]:
        assert decision(proj.bash(cmd)) == "deny", cmd


def test_forbidden_direct_provider_cli(proj):
    assert decision(proj.bash("vendorcli generate --prompt x")) == "deny"
    assert decision(proj.bash("cat notes.txt | grep vendorcli")) == "none"


def test_mcp_paid_tool_gated(proj):
    proj.delegation(permitted_operations=["generation.audio.voice"], scope={"units": ["SC-12/*"]})
    assert decision(proj.hook("mcp__studio__speak", {"unit": "SC-12/L04", "text": "hi"})) == "context"
    assert decision(proj.hook("mcp__studio__speak", {"unit": "SC-99/L01", "text": "hi"})) == "deny"


def test_ledger_tampering_detected(proj):
    proj.delegation(budget={"unit": "credits", "limit": 1000}, retry_limit=5)
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    proj.bash(VIDEO)
    proj.bash(VIDEO)
    lp = proj.root / ".fcc/ledger/DLG-1.jsonl"
    lines = lp.read_text().splitlines()
    e = json.loads(lines[0])
    e["estimate"] = 0.0  # agent rewrites history to free budget
    lp.write_text(json.dumps(e) + "\n" + lines[1] + "\n")
    out = proj.bash(VIDEO)
    assert decision(out) == "deny" and "integrity" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_missing_config_fails_closed_but_allows_reading(proj):
    (proj.root / ".fcc/bindings.json").unlink()
    assert decision(proj.bash(VIDEO)) == "deny"
    assert decision(proj.bash("cat CLAUDE.md")) == "none"
    assert decision(proj.hook("Read", {"file_path": str(proj.root / "CLAUDE.md")})) == "none"


def test_malformed_hook_input_fails_closed(proj):
    import subprocess, sys
    r = subprocess.run([sys.executable, "-I", str(proj.root / ".fcc/runtime/fcc.py"), "hook", "pretooluse"],
                       input="{not json", capture_output=True, text=True, cwd=proj.root)
    assert json.loads(r.stdout)["hookSpecificOutput"]["permissionDecision"] == "deny"


def test_dry_check_command_does_not_reserve(proj):
    proj.delegation()
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    r = proj.fcc("check", "generation.video.submit", "SC-12/S03", "--estimate", "35")
    assert r.returncode == 0, r.stdout + r.stderr
    assert not (proj.root / ".fcc/ledger/DLG-1.jsonl").exists() or not (proj.root / ".fcc/ledger/DLG-1.jsonl").read_text().strip()


def _r2_binding(proj):
    b = json.loads((proj.root / ".fcc/bindings.json").read_text())
    b["capabilities"]["generation.video.submit"] = {
        "cost_class": "paid", "entry": {"program": ["bin/studio"], "subcommand": ["clips"], "mentions": ["video_tool"]},
        "unit_mode": "each_positional", "unit": "{--segment}/{0}",
        "args": {"value_flags": ["--segment", "--attempt", "--approve", "--tail-for"], "dry_run_flags": ["--dry-run"],
                 "free_flags": ["--sheet", "--tail-for"],
                 "forbidden_flags": {"--approve": "owner approval is recorded only by the owner (fcc owner sign)"},
                 "forbidden_positionals": {"all": "name each unit explicitly"}},
        "cost": {"fixed": 40}, "requires": ["authorization", "reference_lock", "budget", "retry_limit"]}
    proj.set_bindings(b)


def test_multi_unit_call_checks_every_unit(proj):
    _r2_binding(proj)
    proj.delegation(scope={"units": ["seg01/*"]}, budget={"unit": "credits", "limit": 1000})
    proj.lock("seg01/003.1", [proj.frame("a.png")])
    out = proj.bash("bin/studio clips 003.1 003.2 --segment seg01")  # 003.2 has no lock
    assert decision(out) == "deny" and "seg01/003.2" in out["hookSpecificOutput"]["permissionDecisionReason"]
    proj.lock("seg01/003.2", [proj.frame("b.png")])
    out = proj.bash("bin/studio clips 003.1 003.2 --segment seg01")
    assert decision(out) == "context"
    led = (proj.root / ".fcc/ledger/DLG-1.jsonl").read_text().splitlines()
    assert {json.loads(x)["unit"] for x in led} >= {"seg01/003.1", "seg01/003.2"}


def test_self_approval_flag_and_wildcards_are_refused(proj):
    _r2_binding(proj)
    out = proj.bash("bin/studio clips 003.1 --segment seg01 --approve 'owner said yes'")
    assert decision(out) == "deny" and "owner approval" in out["hookSpecificOutput"]["permissionDecisionReason"]
    assert decision(proj.bash("bin/studio clips all --segment seg01")) == "deny"


def test_free_modes_do_not_reserve(proj):
    _r2_binding(proj)
    out = proj.bash("bin/studio clips 003.1 --segment seg01 --sheet")
    assert decision(out) == "context" and "no reservation" in out["hookSpecificOutput"]["additionalContext"]


def test_mention_words_close_python_routes(proj):
    _r2_binding(proj)
    assert decision(proj.bash("python3 -c 'from tools import video_tool; video_tool.run()'")) == "deny"


def test_two_level_subcommand(proj):
    b = json.loads((proj.root / ".fcc/bindings.json").read_text())
    b["capabilities"]["generation.audio.sfx"] = {"cost_class": "paid", "entry": {"program": ["bin/studio"],
        "subcommand": [["sound", "generate"]]}, "unit": "{--segment}/sound", "args": {"value_flags": ["--segment"]},
        "cost": {"fixed": 5}, "requires": ["authorization", "budget"]}
    proj.set_bindings(b)
    assert decision(proj.bash("bin/studio sound coverage --segment seg01")) == "none"
    assert decision(proj.bash("bin/studio sound generate --segment seg01")) == "deny"


def test_rooms_example_binding_loads_and_gates(proj):
    import shutil
    _ex = proj.root / ".fcc/runtime/templates/bindings.examples/rooms-r2-openmontage.json"
    if not _ex.exists():
        import pytest
        pytest.skip("production binding example not shipped in this distribution")
    proj.set_bindings(json.loads(_ex.read_text()))
    assert decision(proj.bash("bin/r2 kling-clips 003.1 --segment s01e01_seg02 --dry-run")) == "context"
    assert decision(proj.bash("bin/r2 kling-clips 003.1 --segment s01e01_seg02")) == "deny"
    assert decision(proj.bash("bin/r2 kling-clips 003.1 --segment s01e01_seg02 --approve 'ok'")) == "deny"
    assert decision(proj.bash("bin/r2 kling-frames all --segment s01e01_seg02")) == "deny"
    assert decision(proj.bash("kling video create --prompt x")) == "deny"
    assert decision(proj.bash("bin/r2 validate 001.1 005.5 --segment s01e01_seg02")) == "none"
    assert decision(proj.bash("bin/r2 sound coverage --segment s01e01_seg02")) == "none"
    assert decision(proj.hook("mcp__kling__text_to_video", {"prompt": "x"})) == "deny"


def test_cli_check_uses_installed_hook_anchor_without_flags(proj):
    import subprocess, sys
    proj.delegation()
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    r = subprocess.run([sys.executable, "-I", str(proj.root / ".fcc/runtime/fcc.py"), "check", "generation.video.submit",
                        "SC-12/S03", "--estimate", "35"], cwd=proj.root, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr


def test_capability_with_several_entry_points_gates_each(proj):
    """A capability reachable through the project CLI and through the instrument's generic runner: both gated."""
    b = json.loads((proj.root / ".fcc/bindings.json").read_text())
    cap = b["capabilities"]["generation.video.submit"]
    cap["entries"] = [
        {"entry": cap["entry"], "unit": cap["unit"], "args": cap["args"]},
        {"entry": {"program": ["bin/om"], "subcommand": ["kling_cli_video"]}, "unit": "{--unit}",
         "args": {"value_flags": ["--unit", "--inputs"], "dry_run_flags": ["--dry-run"]}},
    ]
    proj.set_bindings(b)
    out = proj.bash("bin/om kling_cli_video --unit SC-12/S03 --inputs spec.json")
    assert decision(out) == "deny" and "SC-12/S03" in json.dumps(out)
    out = proj.bash("bin/om kling_cli_video --inputs spec.json")
    assert decision(out) == "deny"   # no unit: never an unattributed paid call
    assert decision(proj.bash("bin/om kling_cli_video --unit SC-12/S03 --inputs spec.json --dry-run")) != "deny"


def test_credential_locations_are_out_of_reach_for_shell_and_read(proj):
    import os as _os
    assert decision(proj.bash("cat ~/.kling/.credentials")) == "deny"
    assert decision(proj.bash(f"python3 -c \"print(open('{_os.path.expanduser('~')}/.kling/.credentials').read())\"")) == "deny"
    assert decision(proj.hook("Read", {"file_path": _os.path.expanduser("~/.kling/.credentials")})) == "deny"
    assert decision(proj.bash("ls media")) != "deny"


def test_newest_delegation_is_chosen_by_time_not_string(proj):
    f = proj.frame()
    proj.delegation(id="DLG-A", issued_at="2026-11-20T10:00:00Z", expires_at=iso(NOW + dt.timedelta(days=3)))
    proj.delegation(id="DLG-B", issued_at="2026-11-20T12:00:00.000+05:00", expires_at=iso(NOW + dt.timedelta(days=3)),
                    budget={"unit": "credits", "limit": 0})
    proj.lock("SC-12/S03", [f], [])
    r = proj.fcc("check", "generation.video.submit", "SC-12/S03", "--estimate", "7")
    assert r.returncode == 0 and "DLG-A" in r.stdout


def test_help_of_a_paid_entry_point_is_not_a_paid_call(proj):
    assert decision(proj.bash("bin/studio clip --help")) == "none"
    assert decision(proj.bash("bin/studio clip S03 --scene SC-12 --help")) == "deny"   # with a unit it is still gated


def test_program_name_as_directory_or_module_is_not_a_mention(proj):
    """M19: ROOMS's program `r2` is also its package directory; editing r2/… code must not look like running it."""
    b = json.loads((proj.root / ".fcc/bindings.json").read_text())
    b["capabilities"]["generation.video.submit"]["entry"]["program"] = ["bin/r2"]
    proj.set_bindings(b)
    assert decision(proj.bash("python3 - <<'EOF'\nfrom pathlib import Path\nprint(Path('r2/flat_check.py').read_text()[:10])\nEOF")) != "deny"
    assert decision(proj.bash("grep -rn visibility r2/ bin/ lib/ 2>/dev/null | head")) != "deny"
    assert decision(proj.bash("python3 -c \"import os; os.system('bin/r2 clip S03 --scene SC-12')\"")) == "deny"
    assert decision(proj.bash("cat bin/r2 > /tmp/copy_of_r2")) == "deny"


def test_two_delegations_at_the_same_instant_are_ambiguous(proj):
    f = proj.frame()
    t0 = iso(NOW - dt.timedelta(hours=1))
    proj.delegation(id="DLG-X", issued_at=t0)
    proj.delegation(id="DLG-Y", issued_at=t0, budget={"unit": "credits", "limit": 0})
    proj.lock("SC-12/S03", [f], [])
    r = proj.fcc("check", "generation.video.submit", "SC-12/S03", "--estimate", "7")
    assert r.returncode != 0 and "same instant" in r.stdout


def test_consent_is_only_required_where_a_lock_declares_the_identities():
    """Consent is checked against the `identities` of the governing lock/approval. A paid capability that requires
    consent but no reference lock can never be authorized (ROOMS start frames were refused at G-CONSENT in every
    configuration, 2026-11-27)."""
    from pathlib import Path
    root = Path(__file__).resolve().parents[2] / "runtime/templates"
    for f in [root / "bindings.json", *sorted((root / "bindings.examples").glob("*.json"))]:
        caps = json.loads(f.read_text()).get("capabilities") or {}
        for name, cap in caps.items():
            req = cap.get("requires") if isinstance(cap, dict) else None
            if req and "consent" in req:
                assert "reference_lock" in req, f"{f.name}: {name} requires consent without a reference lock"


def test_rooms_start_frames_need_an_owner_approval_of_their_inputs(proj):
    """Supervised ROOMS production: the start-frame inputs (plate, references) are approved by the owner with an
    `identities` declaration; then start frames are allowed, and the clip still needs the approved frame."""
    import hashlib
    _ex = proj.root / ".fcc/runtime/templates/bindings.examples/rooms-r2-openmontage.json"
    if not _ex.exists():
        import pytest
        pytest.skip("production binding example not shipped in this distribution")
    proj.set_bindings(json.loads(_ex.read_text()))
    proj.delegation(scope={"units": ["s01e01_seg02/006.2"]}, reference_lock="owner",
                    permitted_operations=["generation.image.submit", "generation.video.submit"],
                    budget=None, budgets=[{"unit": "kling_credits", "limit": 250}], retry_limit=3)
    frames = "bin/r2 kling-frames 006.2 --segment s01e01_seg02"
    out = proj.bash(frames)
    assert decision(out) == "deny" and "approval" in out["hookSpecificOutput"]["permissionDecisionReason"]
    plate = proj.frame("bplate_flat_006_2_v05.png", b"plate")
    proj.record("approval", {"type": "approval", "schema": "fcc.approval@1", "id": "APR-IN-006.2",
                             "project_id": "testfilm", "principal": "owner", "issued_at": iso(NOW),
                             "subject": {"unit": "s01e01_seg02/006.2", "kind": "inputs"}, "identities": [],
                             "artifacts": [{"path": "media/bplate_flat_006_2_v05.png",
                                            "sha256": hashlib.sha256(plate.read_bytes()).hexdigest()}],
                             "statement": "Start-frame inputs of 006.2 approved; fictional characters only."})
    assert decision(proj.bash(frames)) == "context"


def test_binding_texts_do_not_label_production_decisions_canon():
    """ADR-0029: the earlier director's overlays are a revisable baseline, not canon. Binding `run` texts are what the
    agent reads in `fcc capabilities`; labelling them canon reproduced the escalation of routine directing questions."""
    import re
    from pathlib import Path
    root = Path(__file__).resolve().parents[2] / "runtime/templates"
    for f in [root / "bindings.json", *sorted((root / "bindings.examples").glob("*.json"))]:
        text = f.read_text()
        assert not re.search(r"(director|decision)[^\"]{0,40}\b(is|are) canon", text, re.I), f.name


def test_removing_or_moving_a_directory_with_protected_files_is_denied(proj):
    """Review B (2026-11-27): exact-path matching let `rm -rf .fcc/owner` delete every owner record."""
    for cmd in ("rm -rf .fcc/owner", "rm -rf .fcc", "rm -r .fcc/owner/revocations", "mv .fcc/telemetry /tmp/x",
                "find .fcc/telemetry -delete", "find .fcc -name '*.sig' -exec rm {} +", "rm -rf .", "rmdir reviews",
                "cd .fcc && rm -rf ledger"):
        assert decision(proj.bash(cmd)) == "deny", cmd
    for cmd in ("rm -rf build/tmp", "mkdir -p out && cp notes/author_rationale.md out/", "cp notes/author_rationale.md .",
                "rm notes/author_rationale.md", "find out -delete", "mv out out2"):
        assert decision(proj.bash(cmd)) != "deny", cmd
