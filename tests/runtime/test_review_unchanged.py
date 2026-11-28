"""ADR-0039: approved, unchanged canon is not re-judged in every packet. In one production segment a single approved
portrait was reviewed 66 times across inputs packets. A file whose exact bytes the owner approved, or that an earlier
PASS of the same unit and kind covered, is marked `unchanged` in the packet; it stays in the hash coverage, so G-REVIEW
semantics do not change."""
from __future__ import annotations

import datetime as dt
import json

from conftest import NOW, VIDEO, decision
from fcclib.util import iso, sha256_file

R = "fcc-core:fcc-reviewer"
U = "SC-12/S03"


def _canon(proj, name="portrait.png", data=b"approved-portrait"):
    p = proj.root / "canon" / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(data)
    return p


def _approve(proj, f, rid="APR-CANON-1", sign_it=True):
    rec = {"type": "approval", "schema": "fcc.approval@1", "id": rid, "project_id": "testfilm", "principal": "owner",
           "issued_at": iso(NOW - dt.timedelta(minutes=10)), "subject": {"unit": "CANON", "kind": "identity"},
           "artifacts": [{"path": str(f.relative_to(proj.root)), "sha256": sha256_file(f)}],
           "statement": "Identity portrait approved."}
    return proj.record("approval", rec, sign_it=sign_it)


def _packet(proj, pid, files, kind="inputs"):
    args = []
    for f in files:
        args += ["--artifact", str(f.relative_to(proj.root))]
    r = proj.fcc("review", "packet", "--id", pid, "--unit", U, "--kind", kind, *args)
    assert r.returncode == 0, r.stderr
    man = json.loads((proj.root / ".fcc/review-packets" / pid / "MANIFEST.json").read_text())
    return {f["path"]: f.get("unchanged") for f in man["files"] if f["role"] == "artifact"}, r.stdout


def _pass(proj, pid):
    proj.delegate_review(pid)
    proj.hook("SubagentStop", {}, R, event="subagent-stop",
              extra={"last_assistant_message": f"PACKET: {pid}\nVERDICT: PASS"})


def test_owner_approved_file_is_marked_and_still_covered_by_g_review(proj):
    portrait = _canon(proj)
    _approve(proj, portrait)
    frame = proj.frame()
    marks, out = _packet(proj, "IN-1", [portrait, frame])
    assert marks["canon/portrait.png"] == {"basis": "owner approval", "record": "APR-CANON-1"}
    assert marks["media/SC-12_S03.png"] is None
    assert "not re-judged" in out
    readme = (proj.root / ".fcc/review-packets/IN-1/README.md").read_text()
    assert "Approved and unchanged" in readme and "artifact/canon/portrait.png" in readme
    assert "consistent" in readme
    # coverage: the PASS covers both files, so G-REVIEW passes for a lock of both
    proj.delegation(require_review=True)
    proj.lock(U, [portrait, frame], identities=[])
    assert decision(proj.bash(VIDEO)) == "deny"
    _pass(proj, "IN-1")
    led = [json.loads(x) for x in (proj.root / ".fcc/ledger/reviews.jsonl").read_text().splitlines()]
    assert {a["path"] for a in led[-1]["artifacts"]} == {"canon/portrait.png", "media/SC-12_S03.png"}
    assert decision(proj.bash(VIDEO)) == "context"


def test_unsigned_or_changed_approval_does_not_mark(proj):
    portrait = _canon(proj)
    _approve(proj, portrait, rid="APR-UNSIGNED", sign_it=False)
    marks, _ = _packet(proj, "IN-2", [portrait])
    assert marks["canon/portrait.png"] is None
    other = _canon(proj, "portrait2.png", b"v1")
    _approve(proj, other, rid="APR-CANON-2")
    other.write_bytes(b"v2 edited after approval")
    marks, _ = _packet(proj, "IN-3", [other])
    assert marks["canon/portrait2.png"] is None


def test_earlier_pass_of_same_unit_and_kind_marks_only_identical_bytes(proj):
    ref = _canon(proj, "bag.png", b"bag-v1")
    frame = proj.frame()
    marks, _ = _packet(proj, "IN-A", [ref, frame])
    assert marks == {"canon/bag.png": None, "media/SC-12_S03.png": None}
    _pass(proj, "IN-A")
    frame.write_bytes(b"frame-v2")                       # the new input
    marks, _ = _packet(proj, "IN-B", [ref, frame])
    assert marks["canon/bag.png"] == {"basis": "earlier review PASS", "record": "IN-A"}
    assert marks["media/SC-12_S03.png"] is None          # changed bytes are judged again
    marks, _ = _packet(proj, "CLIP-B", [ref], kind="clip")
    assert marks["canon/bag.png"] is None                # another kind of review proves nothing about this one


def test_a_failed_review_marks_nothing(proj):
    ref = _canon(proj, "bag.png", b"bag-v1")
    _packet(proj, "IN-F", [ref])
    proj.delegate_review("IN-F")
    proj.hook("SubagentStop", {}, R, event="subagent-stop",
              extra={"last_assistant_message": "PACKET: IN-F\nF2 | bag | wrong size | canon | origin=ref | fix=x\n"
                                               "VERDICT: FAIL"})
    marks, _ = _packet(proj, "IN-G", [ref])
    assert marks["canon/bag.png"] is None
