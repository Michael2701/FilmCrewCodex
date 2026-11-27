"""Tests for src/skills/fcc-provenance-consent/scripts/check_provenance.py (stdlib + pytest, no network)."""

from __future__ import annotations

import copy
import datetime as dt
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/skills/fcc-provenance-consent"
SCRIPT = SKILL / "scripts/check_provenance.py"
sys.path.insert(0, str(SKILL / "scripts"))
sys.path.insert(0, str(ROOT / "runtime"))

import check_provenance as cp  # noqa: E402
from fcclib import schema as fcc_schema  # noqa: E402

H = "a" * 64
PROV_SCHEMA = json.loads((ROOT / "runtime/schemas/provenance_record.schema.json").read_text(encoding="utf-8"))
CONS_SCHEMA = json.loads((ROOT / "runtime/schemas/consent_request.schema.json").read_text(encoding="utf-8"))
TODAY = dt.date(2027, 3, 1)


def record(**over):
    r = {"schema": "fcc.provenance_record@1", "record_id": "PRV-1", "project_id": "p",
         "asset": {"id": "AST-1", "sha256": H, "kind": "video"}, "unit": "SC-01/S01", "created": "2026-12-03",
         "operation": {"capability": "generation.video.submit", "c2pa_action": "c2pa.created", "tool": "opaque-tool"},
         "inputs": [{"role": "start_frame", "sha256": "b" * 64, "relationship": "inputTo", "licence": "own",
                     "real_person": "IDN-A"}],
         "identities": ["IDN-A"],
         "human_contributions": [{"role": "director", "kind": "selection", "description": "chose v3", "date": "2026-12-03"}],
         "status": "accepted", "acceptance": {"accepted_by": "owner", "record": "APR-1", "date": "2026-12-03"}}
    r.update(over)
    assert fcc_schema.validate(r, PROV_SCHEMA) == [], fcc_schema.validate(r, PROV_SCHEMA)
    return r


def consent(**over):
    c = {"schema": "fcc.consent_request@1", "request_id": "CNSQ-1", "project_id": "p", "identity": "IDN-A",
         "person": {"role": "lead performer"}, "likeness_kinds": ["face", "voice"],
         "uses": ["generation.image.submit", "generation.video.submit"], "purposes": ["this film"],
         "alteration_types": ["timing"], "languages": ["en"], "territories": ["GB", "IE"], "media": ["festival"],
         "valid_from": "2026-11-01", "valid_until": "2027-12-31", "training": "not-permitted",
         "revocation": {"how": "notice", "effect_on_existing": "future uses stop"}, "evidence_ref": "REL-1",
         "status": "signed", "runtime_record": "CNS-1"}
    c.update(over)
    assert fcc_schema.validate(c, CONS_SCHEMA) == [], fcc_schema.validate(c, CONS_SCHEMA)
    return c


OWNER = {"type": "consent", "schema": "fcc.consent@1", "id": "CNS-1", "identity": "IDN-A",
         "uses": ["generation.image.submit", "generation.video.submit"], "expires_at": "2027-12-31T00:00:00Z"}


def ids(rep, check_id):
    return [f for f in rep["findings"] if check_id in f]


def test_clean_pass():
    rep = cp.check([record()], [consent()], owner_consent=[OWNER], territories=["GB"], languages=["en-GB"],
                   media=["festival"], today=TODAY)
    assert rep["findings"] == [], rep["findings"]
    assert rep["verdict"] == "PASS"


def test_accepted_asset_without_record():
    rep = cp.check([record()], [consent()], assets=[{"id": "AST-1", "sha256": H}, {"id": "AST-2", "sha256": "c" * 64}],
                   today=TODAY)
    assert len(ids(rep, "PVC-D1")) == 1 and "AST-2" in ids(rep, "PVC-D1")[0]


def test_hash_mismatch_is_d1():
    rep = cp.check([record()], [consent()], assets=[{"id": "AST-1", "sha256": "d" * 64}], today=TODAY)
    assert ids(rep, "PVC-D1")


def test_incomplete_record_and_agent_acceptance():
    r = record(human_contributions=[], acceptance={"accepted_by": None, "record": None})
    rep = cp.check([r], [consent()], today=TODAY)
    assert ids(rep, "PVC-D2") and ids(rep, "PVC-D3")


def test_undeclared_real_person_in_inputs():
    r = record(identities=[])
    rep = cp.check([r], [consent()], today=TODAY)
    assert any("identities declared" in f for f in ids(rep, "PVC-D4"))


def test_no_consent_and_unsigned_consent():
    assert ids(cp.check([record()], [], today=TODAY), "PVC-D4")
    rep = cp.check([record()], [consent(status="draft", runtime_record=None)], today=TODAY)
    assert any("status 'draft'" in f for f in ids(rep, "PVC-D4"))


def test_capability_outside_uses_and_date_outside_window():
    rep = cp.check([record(operation={"capability": "generation.audio.voice", "c2pa_action": "c2pa.created",
                                      "tool": "t"})], [consent()], today=TODAY)
    assert any("uses lack generation.audio.voice" in f for f in ids(rep, "PVC-D4"))
    rep = cp.check([record(created="2028-02-01")], [consent()], today=TODAY)
    assert any("excludes" in f for f in ids(rep, "PVC-D4"))


def test_release_scope_language_and_territory():
    rep = cp.check([record()], [consent()], territories=["GB", "ES"], languages=["es"], today=TODAY)
    f = ids(rep, "PVC-D5")
    assert f and "territory ES" in f[0] and "language es" in f[0]
    rep = cp.check([record()], [consent(territories=["worldwide"], languages=["*"])], territories=["ES"],
                   languages=["es"], today=TODAY)
    assert not ids(rep, "PVC-D5")


def test_release_after_consent_expiry():
    rep = cp.check([record()], [consent()], territories=["GB"], today=dt.date(2028, 6, 1))
    assert any("after valid_until" in f for f in ids(rep, "PVC-D5"))


def test_revoked_runtime_record_and_missing_owner_record():
    rep = cp.check([record()], [consent()], owner_consent=[OWNER], revoked={"CNS-1"}, today=TODAY)
    assert any("revoked" in f for f in ids(rep, "PVC-D4"))
    rep = cp.check([record()], [consent()], owner_consent=[], today=TODAY)
    assert any("not found" in f for f in ids(rep, "PVC-D6"))
    o = copy.deepcopy(OWNER)
    o["uses"] = ["generation.image.submit"]
    rep = cp.check([record()], [consent()], owner_consent=[o], today=TODAY)
    assert ids(rep, "PVC-D6")


def test_unknown_licence_is_a_rights_question():
    r = record(inputs=[{"role": "environment_ref", "sha256": "e" * 64, "relationship": "inputTo", "licence": "unknown"}],
               identities=[])
    rep = cp.check([r], [], today=TODAY)
    assert ids(rep, "PVC-D7") and "rights question" in ids(rep, "PVC-D7")[0]
    assert not ids(rep, "PVC-D4")


def test_synthetic_cast_needs_no_consent():
    r = record(inputs=[{"role": "prompt", "sha256": "f" * 64, "relationship": "inputTo", "licence": "own"}],
               identities=[])
    assert cp.check([r], [], today=TODAY)["findings"] == []


def test_templates_run_through_cli(tmp_path: Path):
    t = SKILL / "assets/templates"
    r = subprocess.run([sys.executable, str(SCRIPT), "--provenance", str(t / "provenance_record.yaml"),
                        "--consent", str(t / "consent_request.yaml"), "--date", "2026-12-15"],
                       capture_output=True, text=True)
    # the template consent request is still a draft -> the accepted example asset is not covered
    assert r.returncode == 1, r.stdout + r.stderr
    assert "PVC-D4" in r.stdout and "Not proven" in r.stdout


def test_cli_json_dirs_and_usage(tmp_path: Path):
    pd, cd, od = tmp_path / "prov", tmp_path / "cons", tmp_path / "owner"
    for d in (pd, cd, od):
        d.mkdir()
    (pd / "a.json").write_text(json.dumps(record()), encoding="utf-8")
    (cd / "c.json").write_text(json.dumps(consent()), encoding="utf-8")
    (od / "CNS-1.json").write_text(json.dumps(OWNER), encoding="utf-8")
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), "--provenance", str(pd), "--consent", str(cd),
                        "--owner-consent", str(od), "--date", "2027-03-01", "--json"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    out = json.loads(r.stdout)
    assert out["verdict"] == "PASS" and any("signatures not verified" in n for n in out["notes"])
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), "--provenance", str(pd)], capture_output=True, text=True)
    assert r.returncode == 2
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), "--provenance", str(tmp_path / "nope"), "--consent", str(cd)],
                       capture_output=True, text=True)
    assert r.returncode == 2
