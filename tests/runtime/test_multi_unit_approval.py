"""One owner-signed approval covering many production units (ADR-0031): `subject.units` + artifacts tagged with their
unit. Each unit is locked with only its own files; the newest approval covering a unit wins, single or multi."""

from __future__ import annotations

import datetime as dt
import json
import os
import subprocess

import pytest

from conftest import NOW, VIDEO, decision
from fcclib import ledger, records
from fcclib.util import iso, sha256_file

S3, S4, S5 = "SC-12/S03", "SC-12/S04", "SC-12/S05"


def _art(proj, f, unit=None):
    a = {"path": str(f.relative_to(proj.root)), "sha256": sha256_file(f)}
    if unit:
        a["unit"] = unit
    return a


def _multi(proj, rid, files_by_unit, issued=None, kind="reference_frame"):
    arts = [_art(proj, f, u) for u, fs in files_by_unit.items() for f in fs]
    return proj.record("approval", {"type": "approval", "schema": "fcc.approval@1", "id": rid,
                                    "project_id": "testfilm", "principal": "owner",
                                    "issued_at": iso(issued or NOW - dt.timedelta(minutes=5)),
                                    "subject": {"units": list(files_by_unit), "kind": kind}, "artifacts": arts,
                                    "identities": [], "statement": "Start frames of SC-12 approved."})


def _single(proj, rid, unit, files, issued):
    return proj.record("approval", {"type": "approval", "schema": "fcc.approval@1", "id": rid,
                                    "project_id": "testfilm", "principal": "owner", "issued_at": iso(issued),
                                    "subject": {"unit": unit, "kind": "reference_frame"},
                                    "artifacts": [_art(proj, f) for f in files], "identities": [],
                                    "statement": f"Frame of {unit} approved."})


def check(proj, unit):
    r = proj.fcc("check", "generation.video.submit", unit, "--estimate", "7")
    return r.returncode == 0, r.stdout


def _review(proj, unit, files):
    """A captured independent review PASS for exactly these files (as the SubagentStop hook records it)."""
    rec = proj.root / "reviews" / f"PK-{unit.replace('/', '_')}.md"
    rec.parent.mkdir(exist_ok=True)
    rec.write_text("VERDICT: PASS\n")
    path = proj.root / ".fcc/ledger/reviews.jsonl"
    ledger.append(path, ledger.read(path), {"unit": unit, "record": str(rec.relative_to(proj.root)),
                                            "record_sha256": sha256_file(rec), "verdict": "PASS", "blocking": 0,
                                            "artifacts": [_art(proj, f) for f in files]})


@pytest.fixture
def frames(proj):
    proj.delegation(reference_lock="owner", budget={"unit": "credits", "limit": 1000}, retry_limit=5)
    return {S3: proj.frame("SC-12_S03.png", b"s03"), S4: proj.frame("SC-12_S04.png", b"s04")}


def test_each_unit_is_locked_with_only_its_own_files(proj, frames):
    _multi(proj, "APR-BATCH-1", {S3: [frames[S3]], S4: [frames[S4]]})
    assert check(proj, S3)[0] and check(proj, S4)[0]
    assert decision(proj.bash(VIDEO)) == "context"            # VIDEO is SC-12/S03
    led = [json.loads(x) for x in (proj.root / ".fcc/ledger/DLG-1.jsonl").read_text().splitlines()]
    assert [a["path"] for a in led[-1]["inputs"]] == ["media/SC-12_S03.png"]


def test_a_unit_not_listed_gets_nothing(proj, frames):
    _multi(proj, "APR-BATCH-1", {S3: [frames[S3]], S4: [frames[S4]]})
    ok, out = check(proj, S5)
    assert not ok and "No valid signed owner approval of the reference inputs for SC-12/S05" in out


def test_a_changed_file_makes_only_its_unit_stale(proj, frames):
    _multi(proj, "APR-BATCH-1", {S3: [frames[S3]], S4: [frames[S4]]})
    frames[S4].write_bytes(b"s04 retouched")
    ok, out = check(proj, S4)
    assert not ok and "APR-BATCH-1 is stale" in out and "SC-12_S04.png" in out
    assert check(proj, S3)[0]


def test_newest_wins_across_single_and_multi_records(proj, frames):
    old_s3 = proj.frame("SC-12_S03_old.png", b"s03-old")
    _single(proj, "APR-S03-OLD", S3, [old_s3], NOW - dt.timedelta(minutes=20))
    _multi(proj, "APR-BATCH-1", {S3: [frames[S3]], S4: [frames[S4]]}, NOW - dt.timedelta(minutes=10))
    frames[S3].unlink()                                         # the batch is newest for S03: its file is required
    ok, out = check(proj, S3)
    assert not ok and "APR-BATCH-1 is stale" in out
    frames[S3] = proj.frame("SC-12_S03.png", b"s03-v2")
    _single(proj, "APR-S03-NEW", S3, [frames[S3]], NOW - dt.timedelta(minutes=5))
    assert check(proj, S3)[0]                                   # a newer single-unit record supersedes the batch for S03
    assert check(proj, S4)[0]                                   # ... and only for S03


def test_review_is_checked_per_unit_with_that_units_files(proj):
    proj.delegation(reference_lock="owner", require_review=True, budget={"unit": "credits", "limit": 1000})
    f3, f4 = proj.frame("SC-12_S03.png", b"s03"), proj.frame("SC-12_S04.png", b"s04")
    _multi(proj, "APR-BATCH-1", {S3: [f3], S4: [f4]})
    _review(proj, S3, [f3])                                     # covers S03's file only, not the whole record
    assert check(proj, S3)[0]
    ok, out = check(proj, S4)
    assert not ok and "No captured independent review PASS" in out


def test_draft_is_multi_unit_and_refused_when_one_unit_is_unreviewed(proj):
    f3, f4 = proj.frame("SC-12_S03.png", b"s03"), proj.frame("SC-12_S04.png", b"s04")
    _review(proj, S3, [f3])
    args = ("owner", "draft-approval", "--kind", "reference_frame", "--unit-artifact", S3, str(f3),
            "--unit-artifact", S4, str(f4), "--identities", "", "--statement", "start frames of SC-12")
    r = proj.fcc(*args)
    assert r.returncode != 0 and "unreviewed inputs" in r.stderr and S4 in r.stderr and f"{S3}:" not in r.stderr
    assert not list((proj.root / ".fcc/drafts").glob("APR-*.json"))
    _review(proj, S4, [f4])
    r = proj.fcc(*args)
    assert r.returncode == 0, r.stderr
    rec = json.loads(next((proj.root / ".fcc/drafts").glob("APR-*.json")).read_text())
    assert rec["subject"] == {"units": [S3, S4], "kind": "reference_frame"} and rec["identities"] == []
    assert [(a["unit"], a["path"]) for a in rec["artifacts"]] == [(S3, "media/SC-12_S03.png"),
                                                                    (S4, "media/SC-12_S04.png")]
    assert not records.validate_structure("approval", rec)


def test_multi_unit_draft_still_needs_identities_and_no_mixed_forms(proj, monkeypatch):
    from fcclib import owner
    from fcclib.project import load
    monkeypatch.setattr(owner, "review_status", lambda p, unit, arts: (True, "review PASS"))
    f3 = proj.frame("SC-12_S03.png", b"s03")
    with pytest.raises(ValueError, match="must declare identities"):
        owner.draft_approval(load(proj.root), None, "inputs", [], "x", [], None, "owner", None,
                             unit_artifacts=[(S3, str(f3))])
    with pytest.raises(ValueError, match="only --unit-artifact"):
        owner.draft_approval(load(proj.root), S3, "inputs", [], "x", [], [], "owner", None,
                             unit_artifacts=[(S3, str(f3))])


@pytest.mark.parametrize("subject,arts,msg", [
    ({"units": [S3, S4], "kind": "inputs"}, [{"unit": S3}], "units without an artifact: SC-12/S04"),
    ({"units": [S3], "kind": "inputs"}, [{}], "must carry a unit from subject.units"),
    ({"units": [S3], "kind": "inputs"}, [{"unit": S4}], "must carry a unit from subject.units"),
    ({"units": [], "kind": "inputs"}, [{"unit": S3}], "subject.units must be a non-empty list"),
    ({"units": [S3, S3], "kind": "inputs"}, [{"unit": S3}], "lists a unit twice"),
    ({"units": [S3], "unit": S4, "kind": "inputs"}, [{"unit": S3}], "mutually exclusive"),
    ({"units": [S3], "unit": S3, "kind": "inputs"}, [{"unit": S3}], "mutually exclusive"),
    ({"units": ["SC-12/*"], "kind": "inputs"}, [{"unit": "SC-12/*"}], "exact units, not patterns"),
    ({"units": ["SC-12/S0?"], "kind": "inputs"}, [{"unit": "SC-12/S0?"}], "exact units, not patterns"),
    ({"units": ["SC-12/S[34]"], "kind": "inputs"}, [{"unit": "SC-12/S[34]"}], "exact units, not patterns"),
    ({"kind": "inputs"}, [{}], "subject must be {unit, kind} or {units, kind}"),
])
def test_multi_unit_validation_errors(subject, arts, msg):
    rec = {"type": "approval", "schema": "fcc.approval@1", "id": "APR-X", "project_id": "testfilm",
           "principal": "owner", "issued_at": iso(NOW), "subject": subject, "statement": "x",
           "artifacts": [{"path": "media/a.png", "sha256": "0" * 64, **a} for a in arts]}
    assert any(msg in p for p in records.validate_structure("approval", rec)), records.validate_structure("approval", rec)


def _sign_screen(proj, tmp_path, rec, typed):
    """What `owner sign` shows on a real terminal for this draft; the typed answer aborts (nothing is signed)."""
    import pty, select, time
    from fcclib import owner
    from fcclib.project import load
    key = tmp_path / "enc_owner"
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "test-passphrase", "-f", str(key)], check=True)
    draft = proj.root / f".fcc/drafts/{rec['id']}.json"
    draft.parent.mkdir(parents=True, exist_ok=True)
    draft.write_text(json.dumps(rec))
    master, slave = pty.openpty()
    try:
        os.write(master, typed.encode() + b"\n")
        with pytest.raises(PermissionError, match="aborted by the owner"):
            owner.sign_draft(load(proj.root), draft, key, tty_path=os.ttyname(slave))
        shown, deadline = "", time.monotonic() + 5
        while "to sign it" not in shown and time.monotonic() < deadline:
            if select.select([master], [], [], 0.2)[0]:
                shown += os.read(master, 65536).decode(errors="replace")
    finally:
        os.close(master), os.close(slave)
    assert draft.is_file() and not list((proj.root / ".fcc/owner/approvals").glob(f"{rec['id']}*"))
    return shown


def _hand_rec(proj, rid, files_by_unit, **extra):
    return {"type": "approval", "schema": "fcc.approval@1", "id": rid, "project_id": "testfilm", "principal": "owner",
            "issued_at": iso(NOW), "subject": {"units": list(files_by_unit), "kind": "inputs"},
            "artifacts": [_art(proj, f, u) for u, fs in files_by_unit.items() for f in fs], "authorizes": [],
            "identities": [], "statement": "x", **extra}


def test_signing_terminal_lists_units_with_files_and_review_status(proj, tmp_path):
    f3, f4 = proj.frame("SC-12_S03.png", b"s03"), proj.frame("SC-12_S04.png", b"s04")
    _review(proj, S3, [f3])
    shown = _sign_screen(proj, tmp_path, _hand_rec(proj, "APR-HAND-2", {S3: [f3], S4: [f4]}),
                         "APR-HAND-2")                      # the id alone does not sign: S04 is unreviewed
    s3 = shown[shown.index(f"unit {S3}:"):shown.index(f"unit {S4}:")]
    s4 = shown[shown.index(f"unit {S4}:"):shown.index("WARNING")]
    assert "media/SC-12_S03.png: matches" in s3 and "review: PASS" in s3 and "S04" not in s3
    assert "media/SC-12_S04.png: matches" in s4 and "review: NONE" in s4
    assert "UNREVIEWED APR-HAND-2" in shown and "AUTHORITY" not in shown


def test_signing_terminal_states_the_authority_scope_of_a_multi_record(proj, tmp_path):
    f3, f4 = proj.frame("SC-12_S03.png", b"s03"), proj.frame("SC-12_S04.png", b"s04")
    _review(proj, S3, [f3]), _review(proj, S4, [f4])
    rec = _hand_rec(proj, "APR-HAND-3", {S3: [f3], S4: [f4]}, authorizes=["generation.video.submit"],
                    budget={"unit": "credits", "limit": 70}, retry_limit=2)
    shown = _sign_screen(proj, tmp_path, rec, "no")
    line = next(x for x in shown.splitlines() if "AUTHORITY:" in x)
    assert ("authorizes generation.video.submit on 2 units, one shared budget of 70 credits across all of them, "
            "retry limit 2 per unit") in line


# ---- review fixes (blind review of 158f6df)

def _approval(proj, rid, subject, arts, issued, **extra):
    return proj.record("approval", {"type": "approval", "schema": "fcc.approval@1", "id": rid,
                                    "project_id": "testfilm", "principal": "owner", "issued_at": iso(issued),
                                    "subject": subject, "artifacts": arts, "identities": [], "statement": "x",
                                    **extra})


def test_a_hybrid_record_is_invalid_and_locks_nothing(proj, frames):
    """subject.unit next to subject.units: an older gate would read it as a single-unit record and lock S03 with every
    artifact. It is refused, so no gate uses it."""
    _approval(proj, "APR-HYBRID", {"unit": S3, "units": [S3, S4], "kind": "reference_frame"},
              [_art(proj, frames[S3], S3), _art(proj, frames[S4], S4)], NOW - dt.timedelta(minutes=5))
    ok, out = check(proj, S3)
    assert not ok and "No valid signed owner approval" in out and "mutually exclusive" in out


def test_a_revoked_newest_approval_refuses_without_fallback(proj, frames):
    _single(proj, "APR-S03-OLD", S3, [frames[S3]], NOW - dt.timedelta(minutes=20))
    _multi(proj, "APR-BATCH-1", {S3: [frames[S3]], S4: [frames[S4]]}, NOW - dt.timedelta(minutes=10))
    assert check(proj, S3)[0]
    proj.record("revocation", {"type": "revocation", "schema": "fcc.revocation@1", "id": "REV-BATCH",
                               "project_id": "testfilm", "principal": "owner", "issued_at": iso(NOW),
                               "revokes": ["APR-BATCH-1"], "statement": "batch withdrawn"})
    ok, out = check(proj, S3)
    assert not ok and "APR-BATCH-1 and it is revoked" in out           # the older single approval is not used


def test_an_expired_newest_approval_refuses_without_fallback(proj, frames):
    _single(proj, "APR-S03-OLD", S3, [frames[S3]], NOW - dt.timedelta(minutes=20))
    _approval(proj, "APR-S03-EXP", {"unit": S3, "kind": "reference_frame"}, [_art(proj, frames[S3])],
              NOW - dt.timedelta(minutes=10), expires_at=iso(NOW - dt.timedelta(minutes=1)))
    ok, out = check(proj, S3)
    assert not ok and "APR-S03-EXP and it is expired" in out


def test_two_approvals_at_the_same_instant_are_ambiguous(proj, frames):
    t0 = NOW - dt.timedelta(minutes=10)
    _single(proj, "APR-S03-A", S3, [frames[S3]], t0)
    _multi(proj, "APR-BATCH-1", {S3: [frames[S3]], S4: [frames[S4]]}, t0)
    ok, out = check(proj, S3)
    assert not ok and "same instant" in out


def test_an_authorizing_multi_record_shares_its_budget_and_counts_attempts_per_unit(proj):
    """Approval as authority: one ledger (one budget) for the batch, attempts per unit. VIDEO costs 35."""
    fs = {u: proj.frame(f"{u.replace('/', '_')}.png", u.encode()) for u in (S3, S4, S5)}
    _approval(proj, "APR-AUTH", {"units": [S3, S4, S5], "kind": "inputs"}, [_art(proj, f, u) for u, f in fs.items()],
              NOW - dt.timedelta(minutes=5), authorizes=["generation.video.submit"],
              budget={"unit": "credits", "limit": 70}, retry_limit=1)
    clip = "bin/studio clip {} --scene SC-12 --duration 5"
    assert decision(proj.bash(clip.format("S03"))) == "context"
    out = proj.bash(clip.format("S03"))
    assert decision(out) == "deny" and "Attempt limit reached: 1 of 1" in out["hookSpecificOutput"]["permissionDecisionReason"]
    assert decision(proj.bash(clip.format("S04"))) == "context"       # S04 has its own attempt; budget now 70/70
    out = proj.bash(clip.format("S05"))
    assert decision(out) == "deny" and "Budget exhausted: reserved 70" in out["hookSpecificOutput"]["permissionDecisionReason"]
    led = [json.loads(x) for x in (proj.root / ".fcc/ledger/APR-AUTH.jsonl").read_text().splitlines()]
    assert [e["unit"] for e in led] == [S3, S4]


# the owner-lock choice filters kinds first (independent review of 1eb6d9f)
def test_newer_config_kind_record_covering_unit_does_not_block_inputs(proj, frames):
    _multi(proj, "APR-BATCH", {S3: [frames[S3]], S4: [frames[S4]]}, NOW - dt.timedelta(minutes=20))
    _approval(proj, "APR-OTHERKIND", {"unit": S3, "kind": "config"}, [_art(proj, frames[S3])],
              NOW - dt.timedelta(minutes=5), expires_at=iso(NOW - dt.timedelta(minutes=1)))
    ok, out = check(proj, S3)
    assert ok, out

def test_inputs_vs_reference_frame_same_family(proj, frames):
    _single(proj, "APR-RF", S3, [frames[S3]], NOW - dt.timedelta(minutes=20))
    _approval(proj, "APR-IN", {"unit": S3, "kind": "inputs"}, [_art(proj, frames[S3])],
              NOW - dt.timedelta(minutes=5), expires_at=iso(NOW - dt.timedelta(minutes=1)))
    ok, out = check(proj, S3)
    assert not ok and "APR-IN" in out, out
