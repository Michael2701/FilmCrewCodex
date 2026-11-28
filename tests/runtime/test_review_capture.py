"""ADR-0039: the review capture reads the verdict shapes reviewers really write, and refuses (never stores UNKNOWN for)
a record whose verdict it cannot read. The shapes below are the ones that produced 26 of 35 UNKNOWN unit records in one
production segment: a bullet UNIT-VERDICT, a heading UNIT-VERDICT, a one-unit batch packet without its `## Unit:`
section, and a self-corrected "FAIL? No — PASS"."""
from __future__ import annotations

import json

R = "fcc-core:fcc-reviewer"
A, B = "SC-12/S03", "SC-12/S04"


def _packet(proj, pid, *units):
    args = []
    for i, u in enumerate(units):
        f = proj.frame(f"{u.replace('/', '_')}.png", f"frame-{i}".encode())
        args += ["--unit-artifact", u, str(f.relative_to(proj.root))]
    r = proj.fcc("review", "packet", "--id", pid, "--kind", "inputs", *args)
    assert r.returncode == 0, r.stderr
    proj.delegate_review(pid)


def _stop(proj, msg, again=False):
    extra = {"last_assistant_message": msg}
    if again:
        extra["stop_hook_active"] = True
    return proj.hook("SubagentStop", {}, R, event="subagent-stop", extra=extra)


def _ledger(proj, pid):
    lp = proj.root / ".fcc/ledger/reviews.jsonl"
    if not lp.exists():
        return {}
    return {e["unit"]: e for e in map(json.loads, lp.read_text().splitlines()) if e.get("packet") == pid}


def test_bullet_unit_verdicts_under_subheadings_are_read(proj):
    _packet(proj, "E-B", A, B)
    msg = ("PACKET: E-B\n## Dimension: inputs-consistency — FAIL\n"
           f"### Unit: {A}\n- claims hold\n- UNIT-VERDICT: {A} PASS\n"
           f"### Unit: {B}\n| F2 | size | two sizes | rule | origin=spec | fix=one size |\n- UNIT-VERDICT: {B} FAIL\n"
           "VERDICT: FAIL")
    out = _stop(proj, msg)
    assert "decision" not in out
    led = _ledger(proj, "E-B")
    assert led[A]["verdict"] == "PASS" and led[B]["verdict"] == "FAIL" and led[B]["blocking"] == 1


def test_heading_unit_verdicts_are_read(proj):
    _packet(proj, "E-H", A, B)
    msg = (f"PACKET: E-H\n## Unit: {A}\nF2 | warp | hand | rule | origin=x | fix=y\n## UNIT-VERDICT: {A} FAIL\n"
           f"## Unit: {B}\nfine\n## **UNIT-VERDICT:** `{B}` PASS\nVERDICT: FAIL")
    _stop(proj, msg)
    led = _ledger(proj, "E-H")
    assert led[A]["verdict"] == "FAIL" and led[B]["verdict"] == "PASS"


def test_one_unit_batch_packet_without_its_section_keeps_verdict_and_addresses(proj):
    _packet(proj, "E-1", A)
    msg = ("PACKET: E-1\n## Dimension: inputs-consistency — FAIL? No — PASS\n"
           "ADDRESSES: F-EYES-IN-LENS — face-to-camera pose in the guide — heads now tilted to the targets\n"
           f"UNIT-VERDICT: {A} PASS\nVERDICT: PASS")
    _stop(proj, msg)
    led = _ledger(proj, "E-1")
    assert led[A]["verdict"] == "PASS" and led[A]["addresses"] == ["F-EYES-IN-LENS"]


def test_one_unit_batch_packet_with_only_the_final_verdict(proj):
    _packet(proj, "E-1F", A)
    _stop(proj, "PACKET: E-1F\nF3 | coat | absent | D-1 | origin=inputs | fix=add coat\nVERDICT: FAIL")
    led = _ledger(proj, "E-1F")
    assert led[A]["verdict"] == "FAIL" and led[A]["blocking"] == 1


def test_self_corrected_verdict_counts_as_its_answer(proj):
    r = proj.fcc("review", "packet", "--id", "E-Q", "--unit", A, "--kind", "plan", "--artifact",
                 str(proj.frame().relative_to(proj.root)))
    assert r.returncode == 0, r.stderr
    proj.delegate_review("E-Q")
    _stop(proj, "PACKET: E-Q\n## Dimension: directing — FAIL? No — PASS\n- **VERDICT:** FAIL? No — PASS")
    assert json.loads((proj.root / "reviews/E-Q.json").read_text())["verdict"] == "PASS"


def test_a_longer_unit_id_is_not_read_as_its_prefix(proj):
    a, b = "SC-12/S1", "SC-12/S10"
    _packet(proj, "E-P", a, b)
    _stop(proj, f"PACKET: E-P\n## Unit: {a}\nUNIT-VERDICT: {a} PASS\n## Unit: {b}\nUNIT-VERDICT: {b} FAIL\n"
                "VERDICT: FAIL")
    led = _ledger(proj, "E-P")
    assert led[a]["verdict"] == "PASS" and led[b]["verdict"] == "FAIL"


def test_unreadable_verdict_is_refused_then_rewritten_without_a_new_review(proj):
    _packet(proj, "E-X", A, B)
    out = _stop(proj, f"PACKET: E-X\n## Unit: {A}\nlooks right\n## Unit: {B}\nUNIT-VERDICT: {B} PASS\nVERDICT: PASS")
    assert out["decision"] == "block"
    assert "UNIT-VERDICT: <unit> PASS|FAIL|UNKNOWN" in out["reason"] and A in out["reason"]
    assert _ledger(proj, "E-X") == {} and not (proj.root / "reviews/E-X.md").exists()
    # the same reviewer rewrites its final message (the stop hook continues it): captured, no new packet
    out = _stop(proj, f"PACKET: E-X\n## Unit: {A}\nUNIT-VERDICT: {A} PASS\n## Unit: {B}\nUNIT-VERDICT: {B} PASS\n"
                      "VERDICT: PASS", again=True)
    assert "decision" not in out
    assert {u: e["verdict"] for u, e in _ledger(proj, "E-X").items()} == {A: "PASS", B: "PASS"}


def test_refused_twice_stores_nothing_and_leaves_the_packet_open(proj):
    _packet(proj, "E-Y", A)
    assert _stop(proj, "PACKET: E-Y\nall good")["decision"] == "block"
    out = _stop(proj, "PACKET: E-Y\nstill all good", again=True)
    assert "decision" not in out and "nothing captured" in out["systemMessage"]
    assert _ledger(proj, "E-Y") == {}
    assert "E-Y" in json.loads((proj.root / ".fcc/review-packets/.active.json").read_text())


def test_missing_packet_line_is_refused(proj):
    _packet(proj, "E-Z", A)
    out = _stop(proj, "VERDICT: PASS")
    assert out["decision"] == "block" and "PACKET: <id>" in out["reason"]


def test_an_explicit_unknown_is_still_recorded(proj):
    _packet(proj, "E-U", A)
    _stop(proj, f"PACKET: E-U\nThe spatial model is missing from requirement/.\nUNIT-VERDICT: {A} UNKNOWN\n"
                "VERDICT: UNKNOWN")
    assert _ledger(proj, "E-U")[A]["verdict"] == "UNKNOWN"


def test_a_misspelt_unit_section_falls_back_for_one_unit_and_is_refused_in_a_batch(proj):
    _packet(proj, "E-S", A)
    _stop(proj, "PACKET: E-S\n## Unit: S03\nF2 | x | y | rule | origin=a | fix=b\nUNIT-VERDICT: S03 FAIL\nVERDICT: FAIL")
    assert _ledger(proj, "E-S")[A]["verdict"] == "FAIL"
    _packet(proj, "E-T", A, B)
    out = _stop(proj, f"PACKET: E-T\n## Unit: {A}\nUNIT-VERDICT: {A} PASS\n## Unit: S99\nF1 | x | y | rule | origin=a | "
                      f"fix=b\n## Unit: {B}\nUNIT-VERDICT: {B} PASS\nVERDICT: FAIL")
    assert out["decision"] == "block" and "S99" in out["reason"] and _ledger(proj, "E-T") == {}


# ADR-0040 (blind review C-1): the verdict is the first token after the label; a negation, two answers or the echoed
# template never reads as PASS — the record is refused with the expected line, nothing is stored.
import hashlib  # noqa: E402

import pytest  # noqa: E402


@pytest.mark.parametrize("line", ["VERDICT: Not PASS", "VERDICT: does not PASS", "VERDICT: PASS|FAIL|UNKNOWN",
                                  "**VERDICT:** not PASS yet", "VERDICT: PASS, not FAIL", "- VERDICT: overall PASS"])
def test_a_negated_ambiguous_or_template_verdict_is_refused(proj, line):
    pid = "E-N" + hashlib.sha1(line.encode()).hexdigest()[:6]
    _packet(proj, pid, A)
    out = _stop(proj, f"PACKET: {pid}\nall claims hold\n{line}")
    assert out["decision"] == "block" and "VERDICT: PASS|FAIL|UNKNOWN" in out["reason"]
    assert _ledger(proj, pid) == {} and not (proj.root / f"reviews/{pid}.md").exists()


@pytest.mark.parametrize("line", [f"UNIT-VERDICT: {B} Not PASS", f"UNIT-VERDICT: {B} PASS|FAIL|UNKNOWN",
                                  "UNIT-VERDICT: <unit> PASS|FAIL|UNKNOWN", f"- UNIT-VERDICT: {B} does not PASS"])
def test_a_negated_or_template_unit_verdict_is_refused(proj, line):
    pid = "E-UN" + hashlib.sha1(line.encode()).hexdigest()[:6]
    _packet(proj, pid, A, B)
    out = _stop(proj, f"PACKET: {pid}\n## Unit: {A}\nUNIT-VERDICT: {A} PASS\n## Unit: {B}\nfine\n{line}\nVERDICT: PASS")
    assert out["decision"] == "block" and "UNIT-VERDICT: <unit> PASS|FAIL|UNKNOWN" in out["reason"]
    assert _ledger(proj, pid) == {}


def test_the_readable_shapes_still_read_under_the_first_token_rule():
    from fcclib import review
    for rest, v in [("PASS", "PASS"), ("**PASS**", "PASS"), ("`FAIL`", "FAIL"), ("FAIL? No — PASS", "PASS"),
                    ("— PASS (minor notes only)", "PASS"), ("UNKNOWN", "UNKNOWN"), ("PASS? see below", None)]:
        assert review._token(rest) == v, rest
    for line, v in [("- VERDICT: PASS", "PASS"), ("## **VERDICT:** FAIL", "FAIL"), ("**VERDICT:** FAIL? No — PASS", "PASS")]:
        assert review._final_verdict(line) == v, line
