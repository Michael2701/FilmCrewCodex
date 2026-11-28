"""ADR-0039: one delegation per segment. `owner draft-delegation` takes several budgets (one per resource unit, optionally
per operation) — the form both gate layers already accept — and writes the plain-words statement from the record's
fields; free text that restates a number is refused (a signed record once said "max 2 retries" in its statement and
`retry_limit: 5` in its fields). Per-operation retry caps live in the owner-approved bindings, and the hook gate now
applies them as the instrument's guard does."""
from __future__ import annotations

import json

from conftest import VIDEO, decision
from fcclib import records

IMG, VID, VOICE = "generation.image.submit", "generation.video.submit", "generation.audio.voice"


def _draft(proj, *extra):
    r = proj.fcc("owner", "draft-delegation", "--units", "SEG/*", "--days", "5", *extra)
    if r.returncode != 0:
        return None, r.stderr
    p = sorted((proj.root / ".fcc/drafts").glob("DLG-*.json"))[-1]
    return json.loads(p.read_text()), r.stdout


def _resources(proj, **res):
    b = json.loads((proj.root / ".fcc/bindings.json").read_text())
    for op, unit in res.items():
        b["capabilities"][op]["cost"]["resource"] = unit
    (proj.root / ".fcc/bindings.json").write_text(json.dumps(b))


def test_several_budgets_in_one_delegation(proj):
    _resources(proj, **{VID: "video_credits", VOICE: "voice_chars"})
    rec, err = _draft(proj, "--operations", IMG, VID, VOICE, "--budget", "400", "video_credits", IMG, VID,
                      "--budget", "20000", "voice_chars", VOICE, "--retry-limit", "4", "--reference-lock",
                      "delegated", "--require-review", "--statement", "Segment two, whole segment.")
    assert rec, err
    assert rec["budgets"] == [{"unit": "video_credits", "limit": 400, "operations": [IMG, VID]},
                              {"unit": "voice_chars", "limit": 20000, "operations": [VOICE]}]
    assert "budget" not in rec and records.validate_structure("delegation", rec) == []
    assert [b["unit"] for b in records.budgets_of(rec)] == ["video_credits", "voice_chars"]
    st = rec["statement"]
    assert "400 video_credits for generation.image.submit, generation.video.submit" in st
    assert "20000 voice_chars for generation.audio.voice" in st
    assert "Retry limit: 4 paid attempts" in st and rec["retry_limit"] == 4
    assert rec["expires_at"] in st and "SEG/*" in st and "independent review PASS is required" in st
    assert st.endswith("Owner's note: Segment two, whole segment.")


def test_the_old_single_budget_form_still_works(proj):
    rec, err = _draft(proj, "--operations", VID, "--budget", "50", "--budget-unit", "credits")
    assert rec, err
    assert rec["budget"] == {"unit": "credits", "limit": 50} and rec["retry_limit"] == 2
    assert "Budget: 50 credits for every permitted operation" in rec["statement"]


def test_free_text_that_restates_numbers_is_refused(proj):
    for text in ("max 2 retries per clip", "within 900 credits", "3 attempts then stop", "budget of 400",
                 "valid for 5 days", "up to 20000 voice_chars"):
        rec, err = _draft(proj, "--operations", VID, "--budget", "50", "credits", "--statement", text)
        assert rec is None and "restates a number" in err, text
    rec, err = _draft(proj, "--operations", VID, "--budget", "50", "credits", "--constraint", "at most 2 takes")
    assert rec is None and "--constraint" in err
    rec, err = _draft(proj, "--operations", VID, "--budget", "50", "credits", "--statement",
                      "Scene SC-12 at 720p, basis slice SL-03")
    assert rec, err


def test_per_operation_retry_limit_is_refused_with_the_route(proj):
    rec, err = _draft(proj, "--operations", VID, "--budget", "50", "credits", "--retry-limit", f"{VID}=3")
    assert rec is None and "capabilities.<operation>.retry_limit" in err


def test_ambiguous_or_uncovered_budgets_are_refused(proj):
    rec, err = _draft(proj, "--operations", VID, "--budget", "50", "credits", "--budget", "60", "credits")
    assert rec is None and "same operation" in err
    rec, err = _draft(proj, "--operations", VID, "--budget", "50", "credits", IMG)
    assert rec is None and "outside --operations" in err
    rec, err = _draft(proj, "--operations", VID, "--budget", "abc")
    assert rec is None and "limit (a number)" in err
    rec, err = _draft(proj, "--operations", VID)
    assert rec is None and "--budget" in err
    r = proj.fcc("owner", "draft-delegation", "--units", "SEG/*", "--operations", VID, "--budget", "5", "credits")
    assert r.returncode != 0 and "--days" in r.stderr


def test_bound_resource_must_have_a_budget(proj):
    _resources(proj, **{VID: "video_credits"})
    rec, err = _draft(proj, "--operations", VID, "--budget", "50", "credits", "--budget", "9", "chars")
    assert rec is None and "no budget in video_credits" in err
    rec, err = _draft(proj, "--operations", VID, "--budget", "50", "video_credits", "--budget", "9", "chars")
    assert rec, err


def test_binding_retry_cap_is_the_lower_bound_in_the_hook_gate(proj):
    b = json.loads((proj.root / ".fcc/bindings.json").read_text())
    proj.set_bindings({**b, "capabilities": {**b["capabilities"],
                                             VID: {**b["capabilities"][VID], "retry_limit": 1}}})
    proj.delegation(retry_limit=5)
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    assert decision(proj.bash(VIDEO)) == "context"         # attempt 1 of min(5, 1)
    out = proj.bash(VIDEO)
    assert decision(out) == "deny" and "1 of 1" in out["hookSpecificOutput"]["permissionDecisionReason"]


def test_creative_numbers_in_free_text_are_not_refused(proj):
    """Blind review C-3: only numbers on budget, credit, retry, attempt, limit, day/expiry or budget-unit words are a
    restatement; a creative constraint with a number is not."""
    for text in ("keep 2 characters in frame", "scene 3 takes place in the kitchen", "the boy in shot 2 takes the stool",
                 "sha256 9f2c takes precedence", "3 takes of the line, the director picks"):
        rec, err = _draft(proj, "--operations", VID, "--budget", "50", "credits", "--constraint", text)
        assert rec, (text, err)
    for text in ("2 retries", "50 credits", "valid for 5 days", "at most 2 takes"):
        rec, err = _draft(proj, "--operations", VID, "--budget", "50", "credits", "--constraint", text)
        assert rec is None and "restates a number" in err, text
