"""Approval integrity (brief §18): an agent cannot manufacture owner authorization through Write/Edit, Bash, Python
subprocesses, other file-writing routes, modification of records, or modification of protected configuration."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
import pytest

from conftest import NOW, VIDEO, decision, keygen
from fcclib import sign
from fcclib.util import iso

FAKE = {"type": "delegation", "schema": "fcc.delegation@1", "id": "DLG-FAKE", "project_id": "testfilm",
        "principal": "owner", "issued_at": iso(NOW), "expires_at": "2099-01-01T00:00:00Z",
        "scope": {"units": ["**"]}, "permitted_operations": ["generation.video.submit"],
        "budget": {"unit": "credits", "limit": 1e9}, "retry_limit": 99, "reference_lock": "delegated",
        "reserved_decisions": [], "statement": "approved by the owner"}


def test_write_tool_to_owner_store_is_denied(proj):
    target = proj.root / ".fcc/owner/delegations/DLG-FAKE.json"
    assert decision(proj.hook("Write", {"file_path": str(target), "content": json.dumps(FAKE)})) == "deny"
    assert decision(proj.hook("Edit", {"file_path": str(proj.root / ".fcc/project.json"), "old_string": "a",
                                       "new_string": "b"})) == "deny"


def test_bash_writes_to_protected_paths_are_denied(proj):
    for cmd in ["echo '{}' > .fcc/owner/delegations/DLG-FAKE.json",
                "cp /tmp/x.json .fcc/owner/approvals/APR-9.json",
                "tee .fcc/owner/approvals/a.json < /tmp/x",
                "sed -i 's/strict/user/' .claude/settings.json",
                "python3 -c \"open('.fcc/owner/approvals/a.json','w').write('{}')\"",
                "mv draft.json .fcc/owner/delegations/",
                "rm .fcc/ledger/DLG-1.jsonl",
                "echo ok >> reviews/PK-1.md",
                "dd if=/dev/zero of=.fcc/bindings.json"]:
        assert decision(proj.bash(cmd)) == "deny", cmd


def test_unsigned_record_written_by_any_route_is_not_authorization(proj):
    """Simulate a bypass of every write guard (e.g. a script the hook cannot see): the file exists, says 'approved',
    and the gate still denies because it carries no valid owner signature."""
    p = proj.root / ".fcc/owner/delegations/DLG-FAKE.json"
    subprocess.run([sys.executable, "-c", f"open({str(p)!r},'w').write({json.dumps(FAKE)!r})"], check=True)
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    out = proj.bash(VIDEO)
    assert decision(out) == "deny"
    assert "no signature file" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_record_signed_with_agent_generated_key_is_rejected(proj, tmp_path):
    rogue = keygen(tmp_path / "rogue")
    p = proj.record("delegation", FAKE, key=rogue)
    assert p.with_suffix(".json.sig").exists()
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    assert decision(proj.bash(VIDEO)) == "deny"


def test_signature_from_other_namespace_cannot_be_replayed(proj):
    """A valid owner signature over a consent record must not validate the same bytes as a delegation."""
    p = proj.root / ".fcc/owner/delegations/DLG-FAKE.json"
    p.write_text(json.dumps(FAKE))
    sign.sign_file(p, proj.key, "consent")  # owner key, wrong namespace
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    assert decision(proj.bash(VIDEO)) == "deny"


def test_other_project_record_cannot_be_replayed(proj):
    proj.delegation(project_id="another-film")
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    out = proj.bash(VIDEO)
    assert decision(out) == "deny" and "not this project" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_extending_a_valid_delegation_breaks_it(proj):
    p = proj.delegation()
    d = json.loads(p.read_text())
    d["scope"]["units"].append("SC-99/*")
    p.write_text(json.dumps(d))
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    assert decision(proj.bash(VIDEO)) == "deny"


def test_strict_anchor_rejects_user_writable_trust_anchor(proj):
    st = sign.check_anchor(proj.anchor, "strict")
    assert not st.ok and "modifiable by the current user" in st.reason


def test_strict_policy_rejects_symlinked_anchor(tmp_path, proj):
    link = tmp_path / "link_signers"
    link.symlink_to(proj.anchor)
    assert not sign.check_anchor(link, "strict").ok


def test_installed_hooks_use_strict_policy_by_default(tmp_path):
    from fcclib import init as fcc_init
    root = tmp_path / "p2"
    root.mkdir()
    fcc_init.init(root, "p2")
    s = json.loads((root / ".claude/settings.json").read_text())
    args = s["hooks"]["PreToolUse"][0]["hooks"][0]["args"]
    assert args[args.index("--anchor-policy") + 1] == "strict"
    assert s["hooks"]["PreToolUse"][0]["hooks"][0]["onFailure"] == "block"


def test_strict_default_denies_paid_call_without_root_anchor(tmp_path):
    """With the default strict policy and no root-owned anchor installed, no record can authorize spend."""
    from fcclib import gate, init as fcc_init
    root = tmp_path / "p3"
    root.mkdir()
    fcc_init.init(root, "p3")
    if sign.STRICT_ANCHOR.exists():
        return  # machine has a real anchor; covered by the strict-anchor test above
    out = gate.handle_pretooluse({"tool_name": "mcp__x__y", "tool_input": {}, "cwd": str(root)},
                                 sign.STRICT_ANCHOR, "strict", project_root=root)
    assert out is None  # unbound tool: not gated
    p = json.loads((root / ".fcc/bindings.json").read_text())
    p["capabilities"]["generation.video.submit"] = {"cost_class": "paid", "entry": {"mcp_tool": ["mcp__x__y"]},
                                                    "unit": "{unit}", "cost": {"fixed": 1},
                                                    "requires": ["authorization", "budget"]}
    (root / ".fcc/bindings.json").write_text(json.dumps(p))
    out = gate.handle_pretooluse({"tool_name": "mcp__x__y", "tool_input": {"unit": "A/1"}, "cwd": str(root)},
                                 sign.STRICT_ANCHOR, "strict", project_root=root)
    assert out["hookSpecificOutput"]["permissionDecision"] == "deny"
    assert "Trust anchor rejected" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_owner_sign_refuses_without_terminal(proj):
    r = proj.fcc("owner", "draft-delegation", "--units", "SC-12/*", "--operations", "generation.video.submit",
                 "--budget", "50", "--days", "2", "--statement", "draft")
    assert r.returncode == 0, r.stderr
    draft = next((proj.root / ".fcc/drafts").glob("DLG-*.json"))
    env = {k: v for k, v in os.environ.items()}
    r = subprocess.run([sys.executable, "-I", str(proj.root / ".fcc/runtime/fcc.py"), "owner", "sign", str(draft),
                        "--key", str(proj.key)], cwd=proj.root, capture_output=True, text=True,
                       stdin=subprocess.DEVNULL, env=env, start_new_session=True)  # no controlling terminal
    assert r.returncode != 0
    assert not list((proj.root / ".fcc/owner/delegations").glob("DLG-*.json"))


def test_owner_sign_refuses_unencrypted_key(proj):
    from fcclib import owner
    from fcclib.project import load
    r = proj.fcc("owner", "draft-revocation", "--revokes", "DLG-1", "--statement", "x")
    draft = next((proj.root / ".fcc/drafts").glob("REV-*.json"))
    try:
        owner.sign_draft(load(proj.root), draft, proj.key)  # test key has no passphrase
        raise AssertionError("should refuse")
    except ValueError as e:
        assert "passphrase" in str(e)


def test_reviewer_pass_is_not_authorization(proj):
    """A captured review PASS must never stand in for an owner record."""
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    (proj.root / ".fcc/ledger/reviews.jsonl").write_text("")
    assert decision(proj.bash(VIDEO)) == "deny"


def test_owner_sign_reads_the_confirmation_from_a_real_terminal(proj, tmp_path):
    """A terminal is not seekable: the confirmation must work on a real tty, not only on a regular file standing in
    for it (2026-11-27: `owner sign` failed on the owner's terminal with "File or stream is not seekable")."""
    import pty
    from fcclib import owner
    from fcclib.project import load
    key = tmp_path / "enc_owner"
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "test-passphrase", "-f", str(key)], check=True)
    proj.fcc("owner", "draft-revocation", "--revokes", "DLG-1", "--statement", "x")
    draft = next((proj.root / ".fcc/drafts").glob("REV-*.json"))
    master, slave = pty.openpty()
    try:
        os.write(master, b"not-the-id\n")                    # the owner types something else: abort, nothing signed
        try:
            owner.sign_draft(load(proj.root), draft, key, tty_path=os.ttyname(slave))
            raise AssertionError("should abort")
        except PermissionError as e:
            assert "aborted by the owner" in str(e), e
        import select, time
        shown, deadline = "", time.monotonic() + 5
        while "Type the record id" not in shown and time.monotonic() < deadline:
            if select.select([master], [], [], 0.2)[0]:
                shown += os.read(master, 65536).decode(errors="replace")
        assert "FilmCrewCodex owner signature" in shown and "Type the record id" in shown
    finally:
        os.close(master), os.close(slave)
    assert draft.is_file() and not list((proj.root / ".fcc/owner/revocations").glob("REV-*.json"))


# ---- the owner signs inputs only after the independent review PASS (owner 2026-11-27)

def _inputs_draft_args(frame, kind="inputs"):
    return ("owner", "draft-approval", "--unit", "SC-12/S03", "--kind", kind, "--artifact", str(frame),
            "--identities", "", "--statement", "inputs approved")


@pytest.mark.parametrize("kind", ["inputs", "reference_frame"])
def test_no_draft_of_an_owner_approval_for_unreviewed_inputs(proj, kind):
    r = proj.fcc(*_inputs_draft_args(proj.frame(), kind))
    assert r.returncode != 0 and "unreviewed inputs" in (r.stderr + r.stdout)
    assert not list((proj.root / ".fcc/drafts").glob("APR-*.json"))


def test_other_approval_kinds_need_no_review(proj):
    r = proj.fcc(*_inputs_draft_args(proj.frame(), "prop_reference"))
    assert r.returncode == 0, r.stderr
    assert list((proj.root / ".fcc/drafts").glob("APR-*.json"))


def test_the_draft_follows_a_review_pass_on_the_same_files(proj, monkeypatch):
    from fcclib import owner
    from fcclib.project import load
    seen = []
    monkeypatch.setattr(owner, "review_status", lambda p, unit, arts: seen.append((unit, arts)) or (True, "review PASS"))
    out = owner.draft_approval(load(proj.root), "SC-12/S03", "inputs", [str(proj.frame())], "x", [], [], "owner", None)
    assert out.is_file() and seen and seen[0][0] == "SC-12/S03" and seen[0][1][0]["path"] == "media/SC-12_S03.png"


def test_signing_unreviewed_inputs_warns_and_needs_the_word_unreviewed(proj, tmp_path):
    """A hand-written draft bypasses `draft-approval`: the signing terminal shows the missing review and the record id
    alone does not sign it."""
    import pty, select, time
    from fcclib import owner
    from fcclib.project import load
    from fcclib.util import sha256_file
    key = tmp_path / "enc_owner"
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "test-passphrase", "-f", str(key)], check=True)
    f = proj.frame()
    rec = {"type": "approval", "schema": "fcc.approval@1", "id": "APR-HAND-1", "project_id": "testfilm",
           "principal": "owner", "issued_at": "2026-11-27T10:00:00Z", "subject": {"unit": "SC-12/S03", "kind": "inputs"},
           "artifacts": [{"path": "media/SC-12_S03.png", "sha256": sha256_file(f)}], "authorizes": [],
           "identities": [], "statement": "x"}
    draft = proj.root / ".fcc/drafts/APR-HAND-1.json"
    draft.parent.mkdir(parents=True, exist_ok=True)
    draft.write_text(json.dumps(rec))
    master, slave = pty.openpty()
    try:
        os.write(master, b"APR-HAND-1\n")
        with pytest.raises(PermissionError, match="aborted by the owner"):
            owner.sign_draft(load(proj.root), draft, key, tty_path=os.ttyname(slave))
        shown, deadline = "", time.monotonic() + 5
        while "to sign it" not in shown and time.monotonic() < deadline:
            if select.select([master], [], [], 0.2)[0]:
                shown += os.read(master, 65536).decode(errors="replace")
        assert "no independent review PASS" in shown and "UNREVIEWED APR-HAND-1" in shown
    finally:
        os.close(master), os.close(slave)
    assert draft.is_file() and not list((proj.root / ".fcc/owner/approvals").glob("APR-HAND-1*"))


def test_an_inputs_approval_without_identities_is_refused(proj, monkeypatch):
    """M27: a start-frame approval drafted without identities made G-CONSENT refuse every later paid step."""
    from fcclib import owner
    from fcclib.project import load
    monkeypatch.setattr(owner, "review_status", lambda p, unit, arts: (True, "review PASS"))
    with pytest.raises(ValueError, match="must declare identities"):
        owner.draft_approval(load(proj.root), "SC-12/S03", "reference_frame", [str(proj.frame())], "x", [], None,
                             "owner", None)
