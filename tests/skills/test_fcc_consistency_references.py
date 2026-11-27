"""Tests for fcc-consistency-references/scripts/check_reference_pack.py (stdlib + pytest, no network)."""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "src/skills/fcc-consistency-references/scripts/check_reference_pack.py"
SCHEMA = ROOT / "runtime/schemas/reference_pack.schema.json"

_spec = importlib.util.spec_from_file_location("check_reference_pack", SCRIPT)
crp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(crp)  # type: ignore[union-attr]


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


@pytest.fixture()
def project(tmp_path):
    """A tiny project: three reference files, a pack, a generation spec and a valid lock."""
    files = {"refs/a_id.png": b"identity-A", "refs/plate.png": b"plate", "frames/s02_start.png": b"start-v1"}
    for p, b in files.items():
        (tmp_path / p).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / p).write_bytes(b)

    def ref(rid, role, subject, path, status="approved", **kw):
        r = {"id": rid, "role": role, "subject": subject, "path": path, "sha256": sha(files[path]), "version": 1,
             "status": status, "approved_by": {"kind": "owner", "ref": "APR-1"},
             "provenance": {"method": "generated", "inputs": [{"ref": "casting/opt-A"}]}}
        r.update(kw)
        return r

    pack = {
        "schema": "fcc.reference_pack@1", "pack_id": "RP-T", "project_id": "t", "version": 2, "status": "in-review",
        "scope_units": ["SC-01/S02"], "units": {"length": "metres", "angle": "degrees", "focal_length": "millimetres"},
        "subjects": [{"id": "CH-A", "kind": "character"}, {"id": "SET-1", "kind": "environment"}],
        "references": [
            ref("REF-A-ID", "identity", "CH-A", "refs/a_id.png", angle={"view": "front"}, lighting={"setup": "L1"}),
            ref("REF-PLATE", "environment", "SET-1", "refs/plate.png", status="locked",
                provenance={"method": "render", "inputs": [{"ref": "SET-1@3"}]}),
            ref("REF-S02-START", "start_frame", "SET-1", "frames/s02_start.png"),
        ],
        "coverage": {"required": [{"id": "COV-1", "subject": "CH-A", "role": "identity", "view": "front", "priority": "must"},
                                  {"id": "COV-2", "subject": "SET-1", "role": "environment", "priority": "must"}]},
        "frames": [{"unit": "SC-01/S02", "kind": "start", "reference": "REF-S02-START",
                    "suitability": {"checks": [{"id": "FS-01", "result": "pass"}], "verdict": "PASS"}}],
        "history": [{"version": 1, "date": "2026-11-24", "change": "init"}, {"version": 2, "date": "2026-11-25", "change": "start"}],
    }
    gen = {"unit": "SC-01/S02", "start_frame": "REF-S02-START",
           "references": [{"ref": "REF-A-ID", "role": "identity"}, "refs/plate.png"]}
    lock = {"schema": "fcc.lock@1", "unit": "SC-01/S02",
            "artifacts": [{"path": p, "sha256": sha(b)} for p, b in files.items()]}
    (tmp_path / "state/locks").mkdir(parents=True)
    (tmp_path / "state/locks/SC-01__S02.json").write_text(json.dumps(lock))
    (tmp_path / "gen.json").write_text(json.dumps(gen))
    return tmp_path, pack, gen


def check(root: Path, pack: dict, specs=(), prev=None, roles=()) -> list[str]:
    ch = crp.PackChecker(pack, root)
    ch.files_and_identity()
    ch.coverage(list(roles))
    ch.specs([Path(s) for s in specs], root / "state/locks")
    ch.versions(prev)
    ch.frames()
    return ch.findings


def blocking(f: list[str]) -> list[str]:
    return [x for x in f if x[:2] in ("F1", "F2", "F3")]


def test_clean_pack_passes(project):
    root, pack, _ = project
    assert blocking(check(root, pack, [root / "gen.json"])) == []


def test_missing_file_and_hash_mismatch(project):
    root, pack, _ = project
    (root / "refs/plate.png").write_bytes(b"plate edited in place")
    (root / "refs/a_id.png").unlink()
    f = blocking(check(root, pack))
    assert any("RP-D1" in x and "REF-A-ID" in x for x in f)
    assert any("RP-D2" in x and "REF-PLATE" in x for x in f)


def test_coverage_missing_view_and_waiver(project):
    root, pack, _ = project
    pack["coverage"]["required"].append({"id": "COV-3", "subject": "CH-A", "role": "identity", "view": "profile-left"})
    assert any("COV-3" in x and "RP-D4" in x for x in blocking(check(root, pack)))
    pack["coverage"]["waived"] = [{"requirement": "COV-3", "reason": "never seen in profile"}]
    assert blocking(check(root, pack)) == []


def test_candidate_reference_does_not_cover(project):
    root, pack, _ = project
    pack["references"][0]["status"] = "candidate"
    assert any("COV-1" in x for x in blocking(check(root, pack)))


def test_require_roles(project):
    root, pack, _ = project
    assert any("'costume'" in x for x in blocking(check(root, pack, roles=["costume"])))


def test_spec_uses_frame_not_in_pack(project):
    root, pack, gen = project
    gen["end_frame"] = "frames/unknown_end.png"
    (root / "gen.json").write_text(json.dumps(gen))
    assert any("end_frame" in x and "not in pack" in x for x in blocking(check(root, pack, [root / "gen.json"])))


def test_spec_uses_rejected_reference(project):
    root, pack, _ = project
    pack["references"][0]["status"] = "rejected"
    pack["references"][0]["approved_by"] = None
    f = blocking(check(root, pack, [root / "gen.json"]))
    assert any("status=rejected" in x and "RP-D5" in x for x in f)


def test_spec_reference_not_in_lock_or_lock_missing(project):
    root, pack, _ = project
    lockf = root / "state/locks/SC-01__S02.json"
    lock = json.loads(lockf.read_text())
    lock["artifacts"] = [a for a in lock["artifacts"] if a["path"] != "refs/plate.png"]
    lockf.write_text(json.dumps(lock))
    assert any("not in lock" in x for x in blocking(check(root, pack, [root / "gen.json"])))
    lockf.unlink()
    assert any("no valid lock record" in x for x in blocking(check(root, pack, [root / "gen.json"])))


def test_lock_hash_differs_from_pack(project):
    root, pack, _ = project
    lockf = root / "state/locks/SC-01__S02.json"
    lock = json.loads(lockf.read_text())
    lock["artifacts"][0]["sha256"] = "0" * 64
    lockf.write_text(json.dumps(lock))
    assert any("lock hash" in x for x in blocking(check(root, pack, [root / "gen.json"])))


def test_versions_monotonic_and_in_place_edit(project):
    root, pack, _ = project
    prev = copy.deepcopy(pack)
    assert any("RP-D6" in x and "version" in x for x in blocking(check(root, pack, prev=prev)))  # same version
    pack["version"] = 3
    pack["history"].append({"version": 3, "date": "2026-11-26", "change": "x"})
    assert blocking(check(root, pack, prev=prev)) == []
    prev["references"][0]["sha256"] = "f" * 64  # previous version of REF-A-ID had another file
    assert any("edited in place" in x for x in blocking(check(root, pack, prev=prev)))
    prev = copy.deepcopy(pack)
    prev["version"] = 2
    prev["references"][0]["version"] = 3
    assert any("v1 < previous v3" in x for x in blocking(check(root, pack, prev=prev)))


def test_locked_reference_not_rerolled(project):
    root, pack, _ = project
    prev = copy.deepcopy(pack)
    prev["version"] = 1
    pack["references"][1]["status"] = "candidate"
    pack["references"][1]["approved_by"] = None
    assert any(x.startswith("F3") and "rerolled" in x for x in check(root, pack, prev=prev))


def test_history_not_increasing(project):
    root, pack, _ = project
    pack["history"][1]["version"] = 1
    assert any("history versions" in x for x in blocking(check(root, pack)))


def test_automated_or_reviewer_is_not_approval(project):
    root, pack, _ = project
    pack["references"][0]["approved_by"] = {"kind": "automated", "ref": "qc-run-7"}
    assert any("not approval" in x for x in blocking(check(root, pack)))
    pack["references"][0]["approved_by"] = None
    assert any("no approver" in x for x in blocking(check(root, pack)))


def test_generated_without_inputs(project):
    root, pack, _ = project
    pack["references"][0]["provenance"] = {"method": "generated"}
    assert any("RP-D7" in x and "inputs" in x for x in blocking(check(root, pack)))


def test_frame_suitability(project):
    root, pack, _ = project
    fr = pack["frames"][0]["suitability"]
    fr["checks"].append({"id": "FS-02", "result": "unknown"})
    fr["verdict"] = "UNKNOWN"
    assert any("UNKNOWN is not PASS" in x for x in blocking(check(root, pack)))
    fr["checks"][-1]["result"] = "fail"
    fr["verdict"] = "PASS"
    assert any("verdict PASS with failed" in x for x in blocking(check(root, pack)))
    pack["frames"][0]["reference"] = "REF-A-ID"
    fr["checks"].pop()
    assert any("role must be start_frame" in x for x in blocking(check(root, pack)))


def test_duplicate_ids_and_undeclared_subject(project):
    root, pack, _ = project
    pack["references"].append(copy.deepcopy(pack["references"][0]))
    pack["references"][-1]["subject"] = "CH-Z"
    f = blocking(check(root, pack))
    assert any("duplicate" in x for x in f) and any("not declared" in x for x in f)


def test_spec_refs_extraction_recursive():
    gen = {"unit": "U", "shots": [{"start_frame": {"ref_id": "REF-1"}, "tail_frame": "p/t.png",
                                   "references": ["REF-2", {"path": "p/x.png"}], "prompt": "REF-9 is text"}]}
    toks = {t for _, t in crp.spec_refs(gen)}
    assert toks == {"REF-1", "p/t.png", "REF-2", "p/x.png"}


def test_cli_exit_codes(project):
    root, pack, _ = project
    (root / "pack.json").write_text(json.dumps(pack))
    ok = subprocess.run([sys.executable, "-I", str(SCRIPT), str(root / "pack.json"), "--root", str(root),
                         "--spec", str(root / "gen.json")], capture_output=True, text=True)
    assert ok.returncode == 0, ok.stdout
    assert "does not prove" in ok.stdout
    (root / "refs/plate.png").write_bytes(b"changed")
    bad = subprocess.run([sys.executable, "-I", str(SCRIPT), str(root / "pack.json"), "--root", str(root)],
                         capture_output=True, text=True)
    assert bad.returncode == 1 and "F1 |" in bad.stdout
    assert subprocess.run([sys.executable, "-I", str(SCRIPT)], capture_output=True).returncode == 2
    assert subprocess.run([sys.executable, "-I", str(SCRIPT), "x", "--bogus"], capture_output=True).returncode == 2


def test_template_validates_against_schema():
    yaml = pytest.importorskip("yaml")
    sys.path.insert(0, str(ROOT / "runtime"))
    from fcclib import schema as fs  # noqa: E402
    tpl = ROOT / "src/skills/fcc-consistency-references/assets/templates/reference_pack.yaml"
    data = yaml.safe_load(tpl.read_text())
    sch = json.loads(SCHEMA.read_text())
    assert fs.validate(data, sch) == []
    data["references"][0]["role"] = "mood"
    assert fs.validate(data, sch)
