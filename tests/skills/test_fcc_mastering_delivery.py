"""Tests for src/skills/fcc-mastering-delivery/scripts/check_delivery.py (stdlib + pytest, no network)."""

from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/skills/fcc-mastering-delivery"
SCRIPT = SKILL / "scripts/check_delivery.py"
TEMPLATES = SKILL / "assets/templates"
sys.path.insert(0, str(ROOT / "runtime"))
sys.path.insert(0, str(SKILL / "scripts"))

import check_delivery as cd  # noqa: E402
from fcclib import schema as fcc_schema  # noqa: E402

H = "a" * 64


def schema(name: str) -> dict:
    return json.loads((ROOT / f"runtime/schemas/{name}.schema.json").read_text(encoding="utf-8"))


def template(name: str) -> dict:
    return __import__("yaml").safe_load((TEMPLATES / name).read_text(encoding="utf-8"))


LOUD = {"target": -23.0, "unit": "LUFS", "tolerance_lu": 0.2, "method": "programme", "standard": "EBU R 128",
        "standard_version": "v5.0 (2023-11-21); BS.1770-5", "true_peak_max_dbtp": -1, "source": "S-PR2-40"}


def checklist(*deliverables: dict) -> dict:
    return {"schema": "fcc.deliverables_checklist@1", "checklist_id": "DL-T", "date": "2026-11-25", "title": "T",
            "locked_cut": {"id": "EDL-1", "sha256": H}, "recipient": {"name": "B", "kind": "broadcast"},
            "deliverables": list(deliverables), "publication": {"decision": "reserved-owner", "owner_record": None}}


def pm(**over) -> dict:
    d = {"id": "D01", "name": "PM", "kind": "printmaster", "required": True, "language": "en",
         "spec": {"source": "Broadcaster doc", "version": "7", "date": "2026-03-01"},
         "audio": {"layout": "2.0", "loudness": dict(LOUD)}, "status": "not-started"}
    d.update(over)
    return d


def txt(f: list[str]) -> str:
    return "\n".join(f)


def test_templates_valid():
    c = template("deliverables_checklist.yaml")
    m = template("archive_manifest.yaml")
    assert fcc_schema.validate(c, schema("deliverables_checklist")) == []
    assert fcc_schema.validate(m, schema("archive_manifest")) == []
    assert cd.check_checklist(c) == []
    # template hashes are placeholders: the manifest must not close with UNKNOWN hashes
    assert "MDL-R2" in txt(cd.check_manifest(m))
    for i in m["items"]:
        i["sha256"] = H
    assert cd.check_manifest(m) == []


def test_clean_checklist_passes_and_validates():
    c = checklist(pm())
    assert fcc_schema.validate(c, schema("deliverables_checklist")) == []
    assert cd.check_checklist(c) == []


def test_undated_spec_is_unknown():
    c = checklist(pm(spec={"source": "doc", "version": "UNKNOWN", "date": ""}))
    out = txt(cd.check_checklist(c))
    assert out.startswith("UNKNOWN") and "MDL-S1" in out


def test_loudness_needs_method_and_pinned_revision():
    l = dict(LOUD, method="", standard_version="latest")
    out = txt(cd.check_checklist(checklist(pm(audio={"loudness": l}))))
    assert "MDL-A1" in out and "latest" in out


def test_missing_loudness_line():
    assert "MDL-A1" in txt(cd.check_checklist(checklist(pm(audio={"layout": "5.1"}))))


def test_target_looser_than_flag():
    l = dict(LOUD, true_peak_max_dbtp=-0.5, qc_flag_true_peak_dbtp=-1)
    assert "MDL-A2" in txt(cd.check_checklist(checklist(pm(audio={"loudness": l}))))


def test_profile_mismatch_is_note():
    l = dict(LOUD, target=-24.0)
    f = cd.check_checklist(checklist(pm(audio={"loudness": l})))
    assert f and all(x.startswith("NOTE") for x in f)


def test_decimal_fps_and_missing_master():
    d = {"id": "D02", "name": "IMF", "kind": "imf-package", "required": True,
         "spec": {"source": "S-GAP-10", "version": "live", "date": "2026-11-24"},
         "video": {"fps": "23.976"}, "status": "not-started"}
    out = txt(cd.check_checklist(checklist(d)))
    assert "MDL-V1" in out and "MDL-V2" in out


def test_timed_text_bound_to_old_picture():
    d = {"id": "D03", "name": "SDH", "kind": "sdh", "required": True, "language": "en",
         "spec": {"source": "S-GAP-16", "version": "live", "date": "2026-11-24"},
         "timed_text": {"kind": "sdh", "format": "IMSC 1.2", "bound_to_picture": "EDL-0"}, "status": "built"}
    assert "MDL-T2" in txt(cd.check_checklist(checklist(d)))


def test_synthetic_voice_consent_language():
    d = pm(id="D05", kind="dubbed-mix", language="es",
           voices=[{"character": "w", "voice_kind": "synthetic-of-real-person", "consent_ref": "CON-1",
                    "consent_languages": ["en"]}])
    assert "MDL-L1" in txt(cd.check_checklist(checklist(d)))
    d["voices"][0]["consent_languages"] = ["en", "es"]
    assert cd.check_checklist(checklist(d)) == []
    d["voices"][0]["consent_ref"] = None
    assert "MDL-L1" in txt(cd.check_checklist(checklist(d)))


def test_visual_resync_needs_policy():
    assert "MDL-L2" in txt(cd.check_checklist(checklist(pm(visual_resync=True))))


def test_qc_pass_on_other_hash():
    d = pm(status="qc-pass", sha256=H, qc={"report_id": "QC-1", "verdict": "PASS", "sha256": "b" * 64})
    assert "MDL-Q1" in txt(cd.check_checklist(checklist(d)))
    d["qc"]["sha256"] = H
    assert cd.check_checklist(checklist(d)) == []


def test_delivery_needs_owner_record():
    d = pm(status="delivered-by-owner", sha256=H, qc={"report_id": "QC-1", "verdict": "PASS", "sha256": H})
    assert "MDL-P1" in txt(cd.check_checklist(checklist(d)))
    d["owner_record"] = "OWN-APPROVAL-0042"
    assert cd.check_checklist(checklist(d)) == []


def test_manifest_required_categories_and_na():
    m = template("archive_manifest.yaml")
    for i in m["items"]:
        i["sha256"] = H
    m["items"] = [i for i in m["items"] if i["category"] != "generation-records"]
    assert "generation-records" in txt(cd.check_manifest(m))
    m["not_applicable"].append({"category": "generation-records", "reason": "no generated media in this film"})
    assert cd.check_manifest(m) == []


def test_cli(tmp_path):
    good = tmp_path / "c.json"
    good.write_text(json.dumps(checklist(pm())), encoding="utf-8")
    bad = tmp_path / "b.json"
    bad.write_text(json.dumps(checklist(pm(status="waived-by-owner"))), encoding="utf-8")
    junk = tmp_path / "j.json"
    junk.write_text("[]", encoding="utf-8")
    run = lambda *p: subprocess.run([sys.executable, "-I", str(SCRIPT), *map(str, p)], capture_output=True, text=True)  # noqa: E731
    assert run(good).returncode == 0
    r = run(bad)
    assert r.returncode == 1 and "does not prove" in r.stdout
    assert run(junk).returncode == 2
