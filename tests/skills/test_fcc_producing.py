"""Tests for src/skills/fcc-producing/scripts/cost_report.py (stdlib + pytest, no network)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/skills/fcc-producing"
SCRIPT = SKILL / "scripts/cost_report.py"
EXAMPLE = SKILL / "assets/templates/attempt-ledger.example.jsonl"
sys.path.insert(0, str(SKILL / "scripts"))

import cost_report  # noqa: E402


def row(unit, attempt, credits, outcome, waste=None, origin=None, sec=0.0, **kw):
    r = {"unit": unit, "attempt": attempt, "credits": credits, "outcome": outcome, "waste_class": waste,
         "origin": origin, "seconds_used": sec}
    r.update(kw)
    return r


def analyse(rows, **kw):
    findings: list[str] = []
    norm = cost_report.normalise(rows, findings)
    return cost_report.analyse(norm, findings=findings, **kw)


def write_jsonl(tmp_path: Path, rows) -> Path:
    p = tmp_path / "ledger.jsonl"
    p.write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    return p


def test_rejects_are_counted_in_cost_per_accepted_shot():
    rep = analyse([row("A/1", 1, 10, "rejected", "stochastic", "technical-execution"),
                   row("A/1", 2, 10, "accepted", sec=4), row("A/2", 1, 10, "accepted", sec=3)])
    m = rep["metrics"]
    assert m["total_credits"] == 30
    assert m["cost_per_accepted_shot"] == 15          # 30 credits / 2 accepted units, not 20 / 2
    assert m["attempts_per_accepted_shot"] == 1.5
    assert m["first_attempt_acceptance"] == 0.5
    assert m["cost_per_accepted_used_second"] == round(30 / 7, 4)
    assert rep["findings"] == []


def test_example_ledger_metrics_and_preventable_share():
    findings: list[str] = []
    rep = cost_report.analyse(cost_report.normalise(cost_report.load(EXAMPLE), findings), findings=findings)
    m = rep["metrics"]
    assert m["accepted_units"] == 3 and m["attempts"] == 6
    assert m["waste_by_class"]["superseded-upstream"]["credits"] == 40
    assert m["preventable_share"] == round(65 / 195, 4)
    assert m["rejects_by_origin"]["performance"]["attempts"] == 1
    assert m["by_class"]["R3"]["cost_per_accepted_shot"] == 120


def test_missing_waste_class_is_a_finding():
    rep = analyse([row("A/1", 1, 10, "rejected", None, "performance"), row("A/1", 2, 10, "accepted", sec=2)])
    assert any("PRD-D1" in f and f.startswith("F1") for f in rep["findings"])
    assert rep["metrics"]["unclassified_waste_credits"] == 10


def test_unused_accepted_attempt_needs_editorial_tag_once_cut_is_locked():
    rows = [row("A/1", 1, 10, "accepted", sec=0), row("A/2", 1, 10, "accepted", sec=5)]
    assert analyse(rows)["findings"] == []
    rep = analyse(rows, cut_seconds=5)
    assert any("PRD-D1" in f and "editorial" in f for f in rep["findings"])
    rows[0]["waste_class"] = "editorial"
    rep = analyse(rows, cut_seconds=5)
    assert rep["findings"] == []
    assert rep["metrics"]["waste_by_class"]["editorial"]["credits"] == 10
    assert rep["metrics"]["cost_per_finished_minute"] == 240.0


def test_budget_exceeded_and_efc_forecast():
    rows = [row("A/1", 1, 60, "accepted", sec=4), row("A/2", 1, 60, "accepted", sec=4)]
    rep = analyse(rows, budget=100)
    assert any("PRD-D3" in f and "> limit" in f for f in rep["findings"])
    rep = analyse(rows, budget=200, remaining_units=2)
    assert rep["budget"]["efc"] == 240 and rep["budget"]["variance"] == 40
    assert any("EFC" in f for f in rep["findings"])
    rep = analyse(rows, budget=140)
    assert rep["findings"] == [] and any("80 %" in n for n in rep["notes"])


def test_retry_limit_and_repeated_origin():
    rows = [row("A/1", 1, 5, "rejected", "planning-defect", "performance"),
            row("A/1", 2, 5, "rejected", "planning-defect", "performance"),
            row("A/1", 3, 5, "rejected", "stochastic", "technical-execution")]
    rep = analyse(rows, retry_limit=2)
    assert any("PRD-D4" in f for f in rep["findings"])
    assert any(f.startswith("F4") and "PRD-D5" in f for f in rep["findings"])
    assert rep["metrics"]["cost_per_accepted_shot"] is None


def test_stochastic_repeats_are_not_flagged_as_redesign():
    rows = [row("A/1", 1, 5, "rejected", "stochastic", "performance"),
            row("A/1", 2, 5, "rejected", "stochastic", "performance"), row("A/1", 3, 5, "accepted", sec=2)]
    assert not any("PRD-D5" in f for f in analyse(rows)["findings"])


def test_ledger_integrity_duplicates_and_bad_outcome():
    rep = analyse([row("A/1", 1, 5, "accepted", sec=1), row("A/1", 1, 5, "accepted", sec=1),
                   row("A/2", 1, -3, "accepted"), row("A/3", 1, 5, "maybe")])
    assert sum("PRD-D6" in f for f in rep["findings"]) == 3


def test_completed_sequence_cost():
    rows = [row("S1/1", 1, 10, "accepted", sec=2), row("S1/2", 1, 20, "accepted", sec=2),
            row("S2/1", 1, 40, "rejected", "model-limitation", "model-limitation")]
    rep = analyse(rows, completed=["S1"])
    assert rep["metrics"]["cost_per_completed_sequence"] == 30
    rep = analyse(rows, completed=["S1", "S2"])
    assert any("S2" in n for n in rep["notes"])


def test_cli_csv_exit_codes(tmp_path: Path):
    p = tmp_path / "ledger.csv"
    p.write_text("unit,attempt,credits,outcome,waste_class,origin,seconds_used\n"
                 "A/1,1,10,rejected,stochastic,technical-execution,0\nA/1,2,10,accepted,,,3\n", encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(p)], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    assert "VERDICT: PASS" in r.stdout and "Not proven" in r.stdout
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(p), "--budget", "5", "--json"], capture_output=True,
                       text=True)
    assert r.returncode == 1
    assert json.loads(r.stdout)["schema"] == "fcc.cost_report@1"
    r = subprocess.run([sys.executable, "-I", str(SCRIPT)], capture_output=True, text=True)
    assert r.returncode == 2
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(tmp_path / "missing.jsonl")], capture_output=True,
                       text=True)
    assert r.returncode == 2


def test_cli_jsonl(tmp_path: Path):
    p = write_jsonl(tmp_path, [row("A/1", 1, 10, "superseded", "superseded-upstream", "environment-geometry"),
                               row("A/1", 2, 10, "accepted", sec=4)])
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), str(p), "--retry-limit", "3"], capture_output=True, text=True)
    assert r.returncode == 0
    assert "superseded-upstream: 10" in r.stdout
