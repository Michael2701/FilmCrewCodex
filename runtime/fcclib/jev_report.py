"""Aggregate Jev analytics from the project's own ledgers (.fcc/jev/*.jsonl; events also go to the FCC telemetry
spool as jev.decision / jev.context). Measured values and estimates are reported separately; no conversion of
token estimates into Claude-plan savings."""

from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any


def _rows(p: Path) -> list[dict[str, Any]]:
    try:
        lines = p.read_text(encoding="utf-8").splitlines()
    except OSError:
        return []
    out = []
    for ln in lines:
        try:
            out.append(json.loads(ln))
        except ValueError:
            pass
    return out


def summary(root: Path) -> dict[str, Any]:
    d = root / ".fcc/jev"
    use, ctx, rt = _rows(d / "usage.jsonl"), _rows(d / "context.jsonl"), _rows(d / "routing.jsonl")
    billable = [r for r in use if r.get("billable")]
    lat = sorted(r["latency_ms"] for r in use if isinstance(r.get("latency_ms"), int) and not r.get("cached"))
    by_feature = Counter(r.get("feature") for r in use)
    outcomes = Counter(r.get("outcome") for r in use)
    filtered = [r for r in ctx if r.get("method") not in (None, "none")]
    return {
        "jev_calls": {"total": len(use), "billable": len(billable), "cache_hits": outcomes.get("cache", 0),
                      "by_feature": dict(by_feature), "outcomes": dict(outcomes)},
        "cost_usd": {"provider_reported": round(sum(r.get("cost_usd") or 0 for r in billable), 8),
                     "estimated_unreported": round(sum(r.get("estimate_usd") or 0 for r in billable
                                                       if r.get("cost_usd") is None), 8)},
        "input_tokens_reported": sum(r.get("input_tokens") or 0 for r in billable),
        "latency_ms": {"median": lat[len(lat) // 2] if lat else None, "max": lat[-1] if lat else None},
        "context": {"outputs_seen": len(ctx), "filtered": len(filtered),
                    "measured_chars_original": sum(r.get("original_chars", 0) for r in filtered),
                    "measured_chars_delivered": sum(r.get("delivered_chars", 0) for r in filtered),
                    "estimated_tokens_excluded": sum(r.get("est_tokens_excluded", 0) for r in ctx),
                    "estimated_tokens_would_exclude_shadow": sum(r.get("est_tokens_would_exclude", 0) for r in ctx
                                                                 if r.get("mode") == "shadow"),
                    "skipped": dict(Counter(r.get("skipped") for r in ctx if r.get("skipped"))),
                    "errors": sum(1 for r in ctx if r.get("jev_error") or r.get("error"))},
        "routing": {"recommendations": len(rt), "tiers": dict(Counter(r.get("tier") for r in rt)),
                    "skills": dict(Counter(r.get("skill") for r in rt if r.get("skill")).most_common(5))},
        "errors_and_fallbacks": {k: v for k, v in outcomes.items() if k in ("error", "invalid", "refused")},
        "claude_usage": "not measured here: Claude Code does not expose per-call usage to hooks",
    }


def report(root: Path) -> str:
    return json.dumps(summary(root), indent=1, ensure_ascii=False)
