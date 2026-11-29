"""A paid tool of a hosted MCP provider, bound the only way the 0.7.x gate can gate it: its own capability, the unit
from a top-level field, a fixed cost per call in its own resource, `instrument_enforced: false`, and every other tool
of the provider forbidden by one negative-lookahead pattern. Learned from binding a hosted video model in a
production (2026-11-29); the generic gaps are L-34."""

from __future__ import annotations

import json

import pytest

from conftest import decision

TOOL = "mcp__hosted__generate_video"


def _bind(proj, extra_entry_under_submit: bool = False) -> None:
    b = json.loads((proj.root / ".fcc/bindings.json").read_text())
    b["capabilities"]["generation.video.hosted"] = {
        "cost_class": "paid", "entry": {"mcp_tool": [TOOL]}, "unit": "{context}",
        "cost": {"fixed": 15, "resource": "hosted_credits"}, "retry_limit": 2, "instrument_enforced": False,
        "requires": ["authorization", "reference_lock", "budget", "retry_limit"]}
    b["forbidden_mcp_tools"] = [{"pattern": r"mcp__hosted__(?!(generate_video|balance|estimate_video_cost)$).*",
                                 "reason": "only the bound tool and the free ones"}]
    proj.set_bindings(b)


def _call(proj, unit: str | None):
    tin = {"params": {"model": "m", "duration": 6, "count": 1}}
    if unit is not None:
        tin["context"] = unit
    return proj.hook(TOOL, tin)


def test_unbound_tool_of_a_provider_passes_unchecked(proj):
    """L-34 as it is today: an MCP tool that is neither bound nor forbidden gets no gate output at all."""
    assert decision(proj.hook("mcp__otherhost__generate_video", {"params": {}})) == "none"


def test_bound_hosted_tool_is_gated_on_unit_budget_and_retry(proj):
    _bind(proj)
    proj.delegation(permitted_operations=["generation.video.hosted"], scope={"units": ["SC-12/*"]},
                    budget={"unit": "hosted_credits", "limit": 50}, retry_limit=5)
    assert decision(_call(proj, None)) == "deny"                   # no context → no unit → denied
    assert decision(_call(proj, "SC-12/S01")) == "deny"            # no lock
    for u in ("SC-12/S01", "SC-12/S02", "SC-12/S03"):
        proj.lock(u, [proj.frame(u.replace("/", "_") + ".png", u.encode())], identities=[])
    assert decision(_call(proj, "SC-99/S01")) == "deny"            # outside the delegation
    assert decision(_call(proj, "SC-12/S01")) == "context"         # 15/50
    assert decision(_call(proj, "SC-12/S01")) == "context"         # 30/50, attempt 2 of the binding's 2
    out = _call(proj, "SC-12/S01")
    assert decision(out) == "deny" and "Attempt limit" in out["hookSpecificOutput"]["permissionDecisionReason"]
    assert decision(_call(proj, "SC-12/S02")) == "context"         # 45/50
    out = _call(proj, "SC-12/S03")                                 # 45 + 15 > 50
    assert decision(out) == "deny" and "Budget exhausted" in out["hookSpecificOutput"]["permissionDecisionReason"]
    led = (proj.root / ".fcc/ledger/DLG-1.jsonl").read_text().splitlines()
    assert [json.loads(x)["resource"] for x in led] == ["hosted_credits"] * 3


def test_negative_lookahead_forbids_every_other_tool_of_the_provider(proj):
    _bind(proj)
    for tool in ("mcp__hosted__generate_video_batch", "mcp__hosted__generate_image", "mcp__hosted__generate_video_x",
                 "mcp__hosted__execute_preset"):
        assert decision(proj.hook(tool, {"params": {}})) == "deny", tool
    for tool in ("mcp__hosted__balance", "mcp__hosted__estimate_video_cost"):
        assert decision(proj.hook(tool, {"params": {}})) == "none", tool


@pytest.mark.xfail(strict=True, reason="L-34: evaluate_operation reads the capability-level cost and "
                                       "instrument_enforced, not the matched entry's")
def test_entry_level_cost_and_enforcement_are_used(proj):
    b = json.loads((proj.root / ".fcc/bindings.json").read_text())
    b["capabilities"]["generation.video.submit"]["instrument_enforced"] = True
    b["capabilities"]["generation.video.submit"]["entries"] = [
        {"entry": b["capabilities"]["generation.video.submit"].pop("entry")},
        {"entry": {"mcp_tool": [TOOL]}, "unit": "{context}", "cost": {"fixed": 15, "resource": "hosted_credits"},
         "instrument_enforced": False}]
    proj.set_bindings(b)
    proj.delegation(budget={"unit": "credits", "limit": 1}, retry_limit=5)
    proj.lock("SC-12/S03", [proj.frame()], identities=[])
    assert decision(_call(proj, "SC-12/S03")) == "deny"            # today: allowed, no budget checked
