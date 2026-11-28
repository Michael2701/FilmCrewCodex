"""ADR-0035: attempt outcomes, the repeat gate G-REPEAT, attempt history in review packets, batch review packets."""
from __future__ import annotations

import json

from conftest import VIDEO, decision

R = "fcc-core:fcc-reviewer"
UNIT = "SC-12/S03"
OP = "generation.video.submit"


def _ready(proj):
    proj.delegation()
    proj.lock(UNIT, [proj.frame()], identities=[])


def _reject(proj, cls="F-CAMERA-PULLBACK", obs="camera pulled back, deep set drawn"):
    r = proj.fcc("attempt", UNIT, "--operation", OP, "--verdict", "reject", "--failure-class", cls, "--observed", obs)
    assert r.returncode == 0, r.stderr
    return r.stdout


def _review(proj, pid, msg, *args):
    r = proj.fcc("review", "packet", "--id", pid, "--kind", "inputs", *args)
    assert r.returncode == 0, r.stderr
    proj.delegate_review(pid)
    proj.hook("SubagentStop", {}, R, event="subagent-stop", extra={"last_assistant_message": f"PACKET: {pid}\n{msg}"})
    return proj.root / ".fcc/review-packets" / pid


def test_a_reject_needs_its_class_and_what_was_seen(proj):
    _ready(proj)
    r = proj.fcc("attempt", UNIT, "--operation", OP, "--verdict", "reject")
    assert r.returncode != 0 and "failure-class" in (r.stderr + r.stdout)
    r = proj.fcc("attempt", UNIT, "--operation", OP, "--verdict", "reject", "--failure-class", "F-X")
    assert r.returncode != 0 and "observed" in (r.stderr + r.stdout)


def test_one_reject_and_two_different_classes_do_not_stop(proj):
    _ready(proj)
    _reject(proj)
    assert decision(proj.bash(VIDEO)) == "context"
    _reject(proj, "F-FACING", "turned to the lens")
    assert decision(proj.bash(VIDEO)) == "context"


def test_the_same_class_twice_stops_until_a_review_addresses_it(proj):
    _ready(proj)
    _reject(proj)
    out = _reject(proj)
    assert "G-REPEAT" in out
    deny = proj.bash(VIDEO)
    assert decision(deny) == "deny" and "F-CAMERA-PULLBACK" in deny["hookSpecificOutput"]["permissionDecisionReason"]
    # a PASS that does not name the class is not enough: the hypothesis was not checked
    pkt = _review(proj, "IN-1", "VERDICT: PASS", "--unit", UNIT, "--artifact", "media/SC-12_S03.png")
    assert (pkt / "requirement/attempt_history").is_dir()            # the reviewer sees what failed before
    hist = json.loads(next((pkt / "requirement/attempt_history").glob("*.json")).read_text())
    assert [h["failure_class"] for h in hist] == ["F-CAMERA-PULLBACK", "F-CAMERA-PULLBACK"]
    assert decision(proj.bash(VIDEO)) == "deny"
    _review(proj, "IN-2", "ADDRESSES: F-CAMERA-PULLBACK — the text named a deep space over a wall — removed\nVERDICT: PASS",
            "--unit", UNIT, "--artifact", "media/SC-12_S03.png")
    assert decision(proj.bash(VIDEO)) == "context"


def test_an_addresses_line_with_a_blocking_finding_does_not_clear(proj):
    _ready(proj)
    _reject(proj)
    _reject(proj)
    _review(proj, "IN-3", "ADDRESSES: F-CAMERA-PULLBACK — x — y\n| F1 | claim 2 | CONTRADICTED | inputs consistency |\n"
            "VERDICT: PASS", "--unit", UNIT, "--artifact", "media/SC-12_S03.png")
    assert decision(proj.bash(VIDEO)) == "deny"


def test_the_review_must_cover_the_current_inputs(proj):
    _ready(proj)
    _reject(proj)
    _reject(proj)
    _review(proj, "IN-4", "ADDRESSES: F-CAMERA-PULLBACK — x — y\nVERDICT: PASS",
            "--unit", UNIT, "--artifact", "media/SC-12_S03.png")
    proj.frame(content=b"frame-v2")                                   # the inputs change after the review
    r = proj.fcc("lock", UNIT, "media/SC-12_S03.png", "--identities", "", "--replace")
    assert r.returncode == 0, r.stderr
    assert decision(proj.bash(VIDEO)) == "deny"


def test_a_pick_ends_the_streak(proj):
    _ready(proj)
    _reject(proj)
    r = proj.fcc("attempt", UNIT, "--operation", OP, "--verdict", "pick", "--observed", "take 3")
    assert r.returncode == 0, r.stderr
    _reject(proj)
    assert decision(proj.bash(VIDEO)) == "context"


def test_a_batch_packet_gives_one_verdict_per_unit(proj):
    proj.frame()
    proj.frame("SC-12_S04.png", b"other")
    msg = ("## Unit: SC-12/S03\n| F1 | claim 1 | CONTRADICTED | inputs consistency |\nUNIT-VERDICT: SC-12/S03 FAIL\n"
           "## Unit: SC-12/S04\nADDRESSES: F-SCALE — two sizes — one size\nUNIT-VERDICT: SC-12/S04 PASS\nVERDICT: FAIL")
    pkt = _review(proj, "IN-B", msg, "--unit-artifact", "SC-12/S03", "media/SC-12_S03.png",
                  "--unit-artifact", "SC-12/S04", "media/SC-12_S04.png")
    man = json.loads((pkt / "MANIFEST.json").read_text())
    assert man["units"] == ["SC-12/S03", "SC-12/S04"]
    assert {f["unit"] for f in man["files"] if f["role"] == "artifact"} == {"SC-12/S03", "SC-12/S04"}
    led = [json.loads(x) for x in (proj.root / ".fcc/ledger/reviews.jsonl").read_text().splitlines()]
    by = {e["unit"]: e for e in led if e.get("packet") == "IN-B"}
    assert by["SC-12/S03"]["verdict"] == "FAIL" and by["SC-12/S03"]["blocking"] == 1
    assert by["SC-12/S04"]["verdict"] == "PASS" and by["SC-12/S04"]["addresses"] == ["F-SCALE"]
    assert [a["path"] for a in by["SC-12/S04"]["artifacts"]] == ["media/SC-12_S04.png"]


def test_a_unit_without_its_section_is_not_reviewed(proj):
    """ADR-0039: a batch record missing a unit's verdict is refused (nothing stored), not recorded as UNKNOWN."""
    proj.frame()
    proj.frame("SC-12_S04.png", b"other")
    _review(proj, "IN-C", "## Unit: SC-12/S03\nUNIT-VERDICT: SC-12/S03 PASS\nVERDICT: PASS",
            "--unit-artifact", "SC-12/S03", "media/SC-12_S03.png", "--unit-artifact", "SC-12/S04", "media/SC-12_S04.png")
    assert not (proj.root / ".fcc/ledger/reviews.jsonl").exists()
    assert not (proj.root / "reviews/IN-C.json").exists()


def test_a_batch_artifact_must_name_its_unit(proj):
    proj.frame()
    r = proj.fcc("review", "packet", "--id", "IN-D", "--kind", "inputs", "--unit-artifact", "SC-12/S03",
                 "media/SC-12_S03.png", "--artifact", "media/SC-12_S03.png", "--unit", "SC-12/S03")
    assert r.returncode != 0 and "not both" in (r.stderr + r.stdout)


def test_a_review_disproved_by_a_later_reject_clears_nothing(proj):
    """Blind review of ADR-0035: after a PASS that ADDRESSES the class, a new reject of the same class needs a NEW
    review — the paid attempt disproved the earlier one, though it still covers the current inputs."""
    import time
    _ready(proj)
    _reject(proj)
    _reject(proj)
    _review(proj, "IN-5", "ADDRESSES: F-CAMERA-PULLBACK — x — y\nVERDICT: PASS", "--unit", UNIT, "--artifact", "media/SC-12_S03.png")
    assert decision(proj.bash(VIDEO)) == "context"
    time.sleep(1.1)                                                   # the record times have one-second resolution
    _reject(proj)
    assert decision(proj.bash(VIDEO)) == "deny"
    _review(proj, "IN-6", "ADDRESSES: F-CAMERA-PULLBACK — x — z\nVERDICT: PASS", "--unit", UNIT, "--artifact", "media/SC-12_S03.png")
    assert decision(proj.bash(VIDEO)) == "context"


def test_an_unknown_operation_is_refused(proj):
    _ready(proj)
    r = proj.fcc("attempt", UNIT, "--operation", "generation.vidoe.submit", "--verdict", "pick")
    assert r.returncode != 0 and "unknown operation" in (r.stderr + r.stdout)


def test_a_blocking_finding_before_the_unit_sections_counts_for_every_unit(proj):
    proj.frame()
    proj.frame("SC-12_S04.png", b"other")
    msg = ("| F1 | both | shared contradiction | inputs consistency |\n## Unit: `SC-12/S03` — the corridor\n"
           "UNIT-VERDICT: SC-12/S03 PASS\n## Unit: SC-12/S04\nUNIT-VERDICT: SC-12/S04 PASS\n"
           "## Unit: SC-12/S04\nUNIT-VERDICT: SC-12/S04 FAIL\nVERDICT: FAIL")
    _review(proj, "IN-E", msg, "--unit-artifact", "SC-12/S03", "media/SC-12_S03.png",
            "--unit-artifact", "SC-12/S04", "media/SC-12_S04.png")
    led = [json.loads(x) for x in (proj.root / ".fcc/ledger/reviews.jsonl").read_text().splitlines()]
    by = {e["unit"]: e for e in led if e.get("packet") == "IN-E"}
    assert by["SC-12/S03"]["verdict"] == "FAIL" and by["SC-12/S03"]["blocking"] == 1     # heading with backticks parsed
    assert by["SC-12/S04"]["verdict"] == "FAIL"                                          # the worse of two sections


def test_a_file_shared_by_two_units_counts_for_both(proj):
    """T35 (production run 2026-11-28): the same portrait used by two frames was credited only to the last unit."""
    proj.frame()
    proj.frame("SC-12_S04.png", b"other")
    proj.frame("portrait.png", b"face")
    msg = ("## Unit: SC-12/S03\nUNIT-VERDICT: SC-12/S03 PASS\n## Unit: SC-12/S04\nUNIT-VERDICT: SC-12/S04 PASS\n"
           "VERDICT: PASS")
    _review(proj, "IN-F", msg, "--unit-artifact", "SC-12/S03", "media/SC-12_S03.png",
            "--unit-artifact", "SC-12/S03", "media/portrait.png",
            "--unit-artifact", "SC-12/S04", "media/SC-12_S04.png", "--unit-artifact", "SC-12/S04", "media/portrait.png")
    led = [json.loads(x) for x in (proj.root / ".fcc/ledger/reviews.jsonl").read_text().splitlines()]
    by = {e["unit"]: sorted(a["path"] for a in e["artifacts"]) for e in led if e.get("packet") == "IN-F"}
    assert by == {"SC-12/S03": ["media/SC-12_S03.png", "media/portrait.png"],
                  "SC-12/S04": ["media/SC-12_S04.png", "media/portrait.png"]}
