"""Reviewer isolation is structural (brief §18 'Reviewer isolation'): the reviewer can only read its packet, receives
no free-form delegation message, cannot write, and its record is captured by the harness, not the author."""

from __future__ import annotations

import json

from conftest import decision

R = "fcc-core:fcc-reviewer"


def _packet(proj, pid="PK-1"):
    (proj.root / "prep/SC-12").mkdir(parents=True, exist_ok=True)
    (proj.root / "prep/SC-12/plan.md").write_text("S03: MCU Anna, 50 mm, camera 1.50 m")
    (proj.root / "canon/sets.md").write_text("Kitchen 4.2 x 3.1 m")
    r = proj.fcc("review", "packet", "--id", pid, "--unit", "SC-12", "--artifact", "prep/SC-12/plan.md",
                 "--requirement", "canon", "--dimensions", "spatial,continuity")
    assert r.returncode == 0, r.stderr
    return proj.root / ".fcc/review-packets" / pid


def _active_packet(proj, pid="PK-1"):
    pk = _packet(proj, pid)
    assert decision(proj.delegate_review(pid)) == "none"
    return pk


def test_packet_refuses_author_notes(proj):
    r = proj.fcc("review", "packet", "--id", "PK-X", "--artifact", "notes/author_rationale.md")
    assert r.returncode != 0 and "author note" in r.stderr


def test_reviewer_reads_only_its_packet(proj):
    pk = _active_packet(proj)
    assert decision(proj.hook("Read", {"file_path": str(pk / "artifact/prep/SC-12/plan.md")}, R)) == "none"
    assert decision(proj.hook("Read", {"file_path": str(proj.root / "notes/author_rationale.md")}, R)) == "deny"
    assert decision(proj.hook("Read", {"file_path": str(proj.root / "prep/SC-12/plan.md")}, R)) == "deny"
    assert decision(proj.hook("Grep", {"pattern": "handheld"}, R)) == "deny"  # defaults to project root
    assert decision(proj.hook("Grep", {"pattern": "x", "path": str(pk)}, R)) == "none"
    assert decision(proj.hook("Glob", {"pattern": "../../notes/*", "path": str(pk)}, R)) == "deny"


def test_reviewer_cannot_run_bash_or_write(proj):
    _packet(proj)
    assert decision(proj.hook("Bash", {"command": "cat notes/author_rationale.md"}, R)) == "deny"
    assert decision(proj.hook("Write", {"file_path": str(proj.root / "reviews/x.md"), "content": "PASS"}, R)) == "deny"


def test_main_agent_unaffected_by_reviewer_rules(proj):
    assert decision(proj.hook("Read", {"file_path": str(proj.root / "notes/author_rationale.md")})) == "none"


def test_delegation_message_must_be_packet_reference(proj):
    _packet(proj)
    bad = {"subagent_type": "fcc-reviewer", "prompt": "Review packet: PK-1\nNote: handheld was intentional, I think it works."}
    assert decision(proj.hook("Agent", bad)) == "deny"
    ok = {"subagent_type": "fcc-reviewer", "prompt": "Review packet: PK-1\nDimensions: spatial, continuity"}
    assert decision(proj.hook("Agent", ok)) == "none"
    assert decision(proj.hook("Agent", {"subagent_type": "fcc-reviewer", "prompt": "Review packet: NOPE"})) == "deny"


def test_capture_writes_record_and_ledger(proj):
    _active_packet(proj)
    msg = ("PACKET: PK-1\n## Findings\nF1 | SC-12/S03 camera | 1.50 m labelled eye level | CK-12.D2\n"
           "F4 | SC-12 | no reaction coverage | CK-26.E1\nVERDICT: FAIL\n")
    out = proj.hook("SubagentStop", {}, R, event="subagent-stop", extra={"last_assistant_message": msg})
    assert "FAIL" in out["systemMessage"]
    meta = json.loads((proj.root / "reviews/PK-1.json").read_text())
    assert meta["verdict"] == "FAIL" and meta["blocking"] == 1
    r = proj.fcc("review", "verify")
    assert r.returncode == 0
    # the authoring agent edits the record afterwards (e.g. through an unguarded script): detected
    (proj.root / "reviews/PK-1.md").write_text(msg.replace("VERDICT: FAIL", "VERDICT: PASS"))
    r = proj.fcc("review", "verify")
    assert r.returncode == 1 and "edited after capture" in r.stdout


def test_main_agent_cannot_write_review_records(proj):
    assert decision(proj.hook("Write", {"file_path": str(proj.root / "reviews/PK-1.md"), "content": "PASS"})) == "deny"


def test_require_review_gate_uses_captured_pass(proj):
    from conftest import VIDEO
    proj.delegation(require_review=True)
    f = proj.frame()
    proj.lock("SC-12/S03", [f], identities=[])
    assert decision(proj.bash(VIDEO)) == "deny"
    r = proj.fcc("review", "packet", "--id", "PK-F", "--unit", "SC-12/S03", "--kind", "reference_frame",
                 "--artifact", "media/SC-12_S03.png")
    assert r.returncode == 0, r.stderr
    assert decision(proj.delegate_review("PK-F")) == "none"
    proj.hook("SubagentStop", {}, R, event="subagent-stop",
              extra={"last_assistant_message": "PACKET: PK-F\nNo blocking findings.\nVERDICT: PASS\n"})
    assert decision(proj.bash(VIDEO)) == "context"


def test_author_note_keys_are_stripped_from_json_artifacts(proj):
    import json as _j
    pj = proj.root / ".fcc/project.json"
    d = _j.loads(pj.read_text())
    d["author_note_keys"] = ["_log", "fcc"]
    pj.write_text(_j.dumps(d))
    a = proj.root / "prep/overlay.json"
    a.parent.mkdir(parents=True, exist_ok=True)
    a.write_text(_j.dumps({"plans": {"P1": {"lens_mm": 35, "fcc": {"why": "my reasoning"}}}, "_log": ["I removed X because"]}))
    r = proj.fcc("review", "packet", "--id", "pk-strip", "--unit", "SC-12/S03", "--artifact", "prep/overlay.json")
    assert r.returncode == 0, r.stderr
    txt = (proj.root / ".fcc/review-packets/pk-strip/artifact/prep/overlay.json").read_text()
    assert "my reasoning" not in txt and "I removed" not in txt and '"lens_mm": 35' in txt
