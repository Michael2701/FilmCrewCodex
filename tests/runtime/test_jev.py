"""Jev decision provider: client contract, caps, cache, fallbacks, context economy, routing, precheck, visual."""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from fcclib import jev as J
from fcclib import jev_context, jev_report, jev_review, jev_route, jev_visual
from fcclib.project import load

ON = {"mode": "active", "send": list(J.DATA_CLASSES), "max_usd": 0.25, "max_requests": 100}


class Fake:
    """Instrument stand-in: answers every question validly; `override` sets answers, `fail` queues errors."""

    def __init__(self, override=None, fail=None, tokens=400):
        self.calls, self.override, self.fail, self.tokens = [], dict(override or {}), list(fail or []), tokens

    def __call__(self, inputs, attempt):
        self.calls.append((inputs, attempt))
        if self.fail:
            return self.fail.pop(0)
        ans = {}
        for n, q in inputs["questions"].items():
            t = q["type"]
            if n in self.override:
                ans[n] = self.override[n]
            elif t == "noul":
                ans[n] = {"type": "noul", "noul": 0.1}
            elif t == "choice":
                first = next(iter(q["criteria"]))
                ans[n] = {"type": "choice", "choice": first, "confidence": 0.95,
                          "probabilities": {first: 0.95, **{k: 0.05 / len(q["criteria"]) for k in q["criteria"]
                                                            if k != first}}}
            elif t == "score":
                ans[n] = {"type": "score", "score": len(q["criteria"]) - 1, "confidence": 0.9}
            else:
                ans[n] = {"type": "box", "box": {"top": 0.1, "bottom": 0.5, "left": 0.2, "right": 0.6}}
        return {"success": True, "data": {"answers": ans, "usage": {"input_tokens": self.tokens}, "model": "jev-1.14.0"},
                "cost_usd": self.tokens * J.USD_PER_INPUT_TOKEN}


class P:
    def __init__(self, root, data, bindings=None):
        self.root, self.data, self.bindings = root, data, bindings or {"capabilities": {}}

    def rel(self, path, cwd=None):
        p = Path(path)
        p = p if p.is_absolute() else self.root / p
        try:
            return p.resolve().relative_to(self.root.resolve()).as_posix()
        except ValueError:
            return None

    def capabilities(self):
        return self.bindings["capabilities"]


@pytest.fixture
def root(tmp_path):
    (tmp_path / ".fcc").mkdir()
    return tmp_path


def client(root, cfg=None, fake=None):
    p = P(root, {"jev": {**ON, **(cfg or {})}})
    f = fake or Fake()
    return J.Jev(p, transport=f), f


Q = {"ok": J.noul("Is `x` fine?"), "kind": J.choice("Which?", {"a": "first", "b": "second"})}


# --------------------------------------------------------------------------- client

def test_default_is_off_and_env_switch_only_disables(root, monkeypatch):
    assert J.JevConfig.from_project({}).feature_mode("context") == "off"
    cfg = J.JevConfig.from_project({"jev": {"mode": "shadow", "features": {"routing": "active", "review": "off"}}})
    assert cfg.feature_mode("routing") == "shadow" and cfg.feature_mode("review") == "off"
    assert cfg.feature_mode("visual") == "shadow"
    monkeypatch.setenv("FCC_JEV", "off")
    assert cfg.feature_mode("routing") == "off"
    jv, f = client(root)
    with pytest.raises(J.JevDisabled):
        jv.ask("review", "s", Q, data_class="synthetic")
    assert not f.calls


def test_ask_batches_questions_validates_caches_and_logs(root):
    jv, f = client(root)
    a = jv.ask("review", {"x": 1}, Q, data_class="synthetic")
    assert set(a.answers) == {"ok", "kind"} and not a.cached and len(f.calls) == 1
    b = jv.ask("review", {"x": 1}, Q, data_class="synthetic")
    assert b.cached and len(f.calls) == 1
    u = jv.usage()
    assert u["billable_requests"] == 1 and u["spent_usd"] == pytest.approx(400 * J.USD_PER_INPUT_TOKEN)
    ev = [json.loads(x) for x in (root / ".fcc/telemetry/events.jsonl").read_text().splitlines()]
    assert {e["type"] for e in ev} == {"jev.decision"} and {e["outcome"] for e in ev} == {"ok", "cache"}


def test_allowlist_refuses_unlisted_data_and_outside_images(root, tmp_path_factory):
    jv, f = client(root, {"send": ["synthetic"]})
    with pytest.raises(J.JevRefused):
        jv.ask("review", "s", Q, data_class="production_spec")
    outside = tmp_path_factory.mktemp("o") / "a.png"
    outside.write_bytes(b"x")
    with pytest.raises(J.JevRefused):
        jv.ask("visual", "img", {"q": J.noul("`img`?")}, data_class="synthetic", images={"img": outside})
    assert not f.calls


def test_request_and_spend_caps_stop_before_sending(root):
    jv, f = client(root, {"max_requests": 2})
    jv.ask("review", "a", Q, data_class="synthetic")
    jv.ask("review", "b", Q, data_class="synthetic")
    with pytest.raises(J.JevBudgetExceeded):
        jv.ask("review", "c", Q, data_class="synthetic")
    assert len(f.calls) == 2
    jv2, f2 = client(root / ".." / root.name, {"max_usd": 0.0000001, "max_requests": 1000})
    with pytest.raises(J.JevBudgetExceeded):
        jv2.ask("review", "d" * 5000, Q, data_class="synthetic")


def test_invalid_answer_is_an_error_not_a_decision(root):
    jv, _ = client(root, fake=Fake(override={"kind": {"choice": "zzz"}}))
    with pytest.raises(J.JevError, match="validation"):
        jv.ask("review", "s", Q, data_class="synthetic")
    assert not list((root / ".fcc/jev/cache").glob("*")) if (root / ".fcc/jev/cache").exists() else True


def test_transient_error_is_retried_once_refusal_never(root, monkeypatch):
    monkeypatch.setattr(J.time, "sleep", lambda s: None)
    jv, f = client(root, fake=Fake(fail=[{"success": False, "error": "TypeSafe 529: overloaded"}]))
    assert jv.ask("review", "s", Q, data_class="synthetic").answers
    assert [a for _, a in f.calls] == [1, 2]
    jv, f = client(root, fake=Fake(fail=[{"success": False, "refused": True, "error": "G-BUDGET"}]))
    with pytest.raises(J.JevRefused):
        jv.ask("review", "t", Q, data_class="synthetic")
    assert len(f.calls) == 1
    jv, f = client(root, fake=Fake(fail=[{"success": False, "error": "TypeSafe refused the request (422)",
                                          "data": {"provider_submitted": False}}]))
    before = jv.usage()["billable_requests"]
    with pytest.raises(J.JevError):
        jv.ask("review", "u", Q, data_class="synthetic")
    assert jv.usage()["billable_requests"] == before        # not submitted → not counted


def test_redact_strips_credentials():
    s = J.redact("TYPESAFE_API_KEY=abc123456789xyz and Authorization: Bearer abcdefghijklmnop sk-ABCDEFGHIJKLMNOP")
    assert "abc123456789xyz" not in s and "abcdefghijklmnop" not in s and "ABCDEFGHIJKLMNOP" not in s


def test_instrument_transport_runs_the_bound_command_with_a_project_request_file(root):
    bindir = root / "bin"
    bindir.mkdir()
    om = bindir / "om"
    om.write_text("#!/usr/bin/env python3\nimport json,sys\na=sys.argv[1:]\nreq=json.load(open(a[a.index('--inputs')+1]))\n"
                  "print(json.dumps({'success':True,'data':{'answers':{k:{'noul':0.5} for k in req['questions']},"
                  "'usage':{'input_tokens':10}},'cost_usd':4.2e-07,'argv':a}))\n")
    om.chmod(0o755)
    bindings = {"capabilities": {"analysis.external": {
        "cost_class": "paid", "cost": {"fixed": 0.01, "resource": "usd"},
        "entries": [{"entry": {"program": ["bin/om"], "subcommand": ["typesafe_jev"]}, "unit": "{--unit}"},
                    {"entry": {"instrument": "openmontage"}}]}}}
    p = P(root, {"jev": ON}, bindings)
    assert J.bound_command(p) == ["bin/om", "typesafe_jev"]
    a = J.Jev(p).ask("review", "s", {"q": J.noul("ok?")}, data_class="synthetic")
    assert a.answers["q"]["noul"] == 0.5 and a.cost_usd == pytest.approx(4.2e-07)
    req = next((root / ".fcc/jev/requests").glob("*.json"))
    assert "output_path" in json.loads(req.read_text())
    with pytest.raises(J.JevRefused):
        J.bound_command(P(root, {}, {"capabilities": {}}))


# --------------------------------------------------------------------------- context economy

def blender_log(n=600):
    lines = ["Blender 5.3.0", "Read blend: /p/scenes/flat_detail.blend"]
    lines += [f"Fra:1 Mem:{100 + i}M | Rendering | Sample {i}/4096" for i in range(n)]
    lines += ["WARNING HIPEW initialization failed"] + [f"Fra:1 Mem:9M | Path Tracing Tile {i}" for i in range(n)]
    lines += ["Saved: '/p/renders/PLATE_019_4.png'", "RENDER_OK PLATE_019_4 187.7s", "Blender quit"]
    return "\n".join(lines)


def test_small_verbatim_and_structured_outputs_are_untouched(root):
    for cmd, text in (("make", "x" * 100), ("cat big.log", "a\n" * 20000), ("python q.py", json.dumps(list(range(9000))))):
        out, st = jev_context.squeeze(root, cmd, text)
        assert out == text and st.get("skipped")


def test_deterministic_filter_keeps_diagnostics_results_paths_and_archives_original(root):
    log = blender_log()
    out, st = jev_context.squeeze(root, "blender -b x.blend", log)
    assert st["method"] == "deterministic" and st["delivered_chars"] < len(log) / 5
    for must in ("WARNING HIPEW", "Saved: '/p/renders/PLATE_019_4.png'", "RENDER_OK PLATE_019_4 187.7s",
                 "Blender quit", "Read blend"):
        assert must in out
    arch = root / st["archive"]
    assert arch.read_text() == log and st["archive"] in out


def test_jev_decides_middle_chunks_and_failure_keeps_them(root):
    noisy = "\n".join(f"step {i} {'abcdefghij' * (i % 7)} done-ish" for i in range(2000))
    noisy = noisy.replace("done-ish", "progress")
    jv, f = client(root, fake=Fake(override={"c0": {"noul": 0.9}}))
    out, st = jev_context.squeeze(root, "run job", noisy, jev=jv, min_chars=1000)
    assert st["method"] == "deterministic+jev" and len(f.calls) == 1
    state = f.calls[0][0]["state"]
    assert set(state) == {"task", "chunks"}                    # no session history, only task + chunks
    jv, _ = client(root, fake=Fake(fail=[{"success": False, "error": "boom"}]))
    out2, st2 = jev_context.squeeze(root, "run job 2", noisy, jev=jv, min_chars=1000)
    assert "jev_error" in st2 and len(out2) >= len(out)        # failure keeps every chunk Jev did not decide


def _project(proj, jev_cfg):
    pj = proj.root / ".fcc/project.json"
    d = json.loads(pj.read_text())
    d["jev"] = jev_cfg
    pj.write_text(json.dumps(d))


def _post_hook(proj, command, stdout):
    payload = {"session_id": "t", "cwd": str(proj.root), "hook_event_name": "PostToolUse", "tool_name": "Bash",
               "tool_input": {"command": command}, "tool_response": {"stdout": stdout, "stderr": "",
                                                                    "interrupted": False, "isImage": False}}
    env = {"PATH": os.environ["PATH"], "HOME": os.environ.get("HOME", ""), "CLAUDE_PROJECT_DIR": str(proj.root)}
    r = subprocess.run([sys.executable, "-I", str(proj.root / ".fcc/runtime/fcc.py"), "hook", "post-tool-use"],
                       input=json.dumps(payload), capture_output=True, text=True, cwd=proj.root, env=env, timeout=60)
    assert r.returncode == 0, r.stderr
    return json.loads(r.stdout) if r.stdout.strip() else None


def test_installed_hook_off_shadow_active(proj):
    settings = json.loads((proj.root / ".claude/settings.json").read_text())
    cmds = [" ".join(h.get("args", [])) for e in settings["hooks"]["PostToolUse"] for h in e["hooks"]]
    assert any("post-tool-use" in c for c in cmds) and any(h["command"] == "echo logged"
                                                            for e in settings["hooks"]["PostToolUse"] for h in e["hooks"])
    log = blender_log()
    assert _post_hook(proj, "blender -b", log) is None                       # default: off
    _project(proj, {"mode": "shadow", "features": {"context": "shadow"}})
    assert _post_hook(proj, "blender -b", log) is None                       # shadow: original delivered
    rec = json.loads((proj.root / ".fcc/jev/context.jsonl").read_text().splitlines()[-1])
    assert rec["mode"] == "shadow" and rec["est_tokens_would_exclude"] > 1000
    _project(proj, {"mode": "active", "features": {"context": "active"}})   # active, no data sent (send empty)
    out = _post_hook(proj, "blender -b", log)
    upd = out["hookSpecificOutput"]["updatedToolOutput"]
    assert set(upd) == {"stdout", "stderr", "interrupted", "isImage"} and "RENDER_OK" in upd["stdout"]
    assert len(upd["stdout"]) < len(log) / 5
    assert proj.root.joinpath(".fcc/jev/context.jsonl").exists()
    from fcclib.project import load as pload
    assert pload(proj.root).is_protected(".fcc/jev/cache/x.json")
    summ = jev_report.summary(proj.root)
    assert summ["context"]["filtered"] >= 1 and summ["jev_calls"]["billable"] == 0


# --------------------------------------------------------------------------- routing, precheck

def test_routing_is_advisory_and_never_downgrades_creative_roles(root):
    cat = jev_route.catalog()
    assert "fcc-cinematography" in cat and len(cat) <= 255
    over = {"skill": {"choice": "fcc-cinematography", "confidence": 0.95, "probabilities": {"fcc-cinematography": 0.95}},
            "opus": {"noul": 0.05}}
    jv, f = client(root, fake=Fake(override=over))
    rec = jev_route.route(jv, "Plan the coverage of the kitchen argument, three angles")
    assert rec["advisory"] and rec["skill"] == "fcc-cinematography" and rec["tier"] == "opus"
    sent = json.dumps(f.calls[0][0])
    assert "SKILL.md" not in sent and len(sent) < 60_000                   # compact descriptions only
    assert jev_route.advice_line(rec).startswith("Jev routing (advisory")


def test_precheck_never_passes_and_finds_missing_assets_by_code(root):
    pk = root / ".fcc/review-packets/p1"
    (pk / "artifact").mkdir(parents=True)
    (pk / "requirement").mkdir()
    (pk / "artifact/spec.md").write_text("Shot 18.1: Anna at the table. Start frame frames/18_1_start.png.\n")
    (pk / "requirement/req.md").write_text("- CI-14: relative size of people sharing a frame\n- DD-15: business\n")
    jv, f = client(root, fake=Fake(override={"contradiction": {"noul": 0.9}, "req_DD-15": {"noul": 0.5}}))
    res = jev_review.precheck_packet(jv, root, pk, failure="identity drift on take 3")
    assert res["verdict"] is None and res["professional_review_required"] is True
    ids = {x["id"]: x for x in res["findings"]}
    assert ids["missing_asset"]["escalation"] == "fix_before_review" and "18_1_start.png" in ids["missing_asset"]["decision"]
    assert ids["contradiction"]["escalation"] == "fix_before_review"
    assert ids["req_DD-15"]["decision"] == "requirement uncertain" and ids["req_DD-15"]["requirement"] == "DD-15"
    assert "failure_class" in res and len(f.calls) == 1                    # one batched request
    assert (root / res["path"]).is_file()


# --------------------------------------------------------------------------- visual

def test_layout_stays_inside_api_limits():
    for n in (1, 6, 20, 24, 48):
        for aspect in (16 / 9, 2.39, 1.0, 9 / 16):
            c, r, w, h = jev_visual.layout(n, aspect)
            assert c * r >= n and c * w <= 1568 and r * h <= 1568 and w > 0 and h > 0


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="ffmpeg not installed")
def test_inspect_clip_contact_sheet_and_full_frame_verification(root):
    clip = root / "media/clip.mp4"
    clip.parent.mkdir()
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                    "testsrc2=size=1280x720:rate=24:duration=5", "-pix_fmt", "yuv420p", str(clip)], check=True)
    sheet = jev_visual.contact_sheet(clip, root / "s.png")
    assert len(sheet["tiles"]) == 20 and sheet["tiles"]["T01"] == 0.0
    info = jev_visual.probe(sheet["path"])
    assert 280 <= info["width"] <= 1024 and 280 <= info["height"] <= 1024 and max(info["width"], info["height"]) > 900
    over = {"defects": {"noul": 0.9}, "defects__where": {"choice": "T05", "confidence": 0.9}}
    jv, f = client(root, fake=Fake(override={**over, "v": {"noul": 0.2}}))
    res = jev_visual.inspect(jv, root, clip, {"expected_count": 0, "required_objects": ["a colour test pattern"]},
                             data_class="synthetic")
    sheet_calls = [c for c, _ in f.calls if any(i["key"] == "sheet" for i in c.get("images", []))]
    frame_calls = [c for c, _ in f.calls if any(i["key"] == "frame" for i in c.get("images", []))]
    assert len(frame_calls) == 1                                           # one full-frame verification
    fpath = root / frame_calls[0]["images"][0]["path"]
    assert jev_visual.probe(fpath)["width"] == 1280                        # detail question: full size (720p clip)
    assert all(jev_visual.probe(root / i["path"])["width"] <= 1024 for c in sheet_calls for i in c["images"])
    assert all(len(c["questions"]) <= jev_visual.QUESTIONS_PER_IMAGE_REQUEST for c in sheet_calls)
    d = next(x for x in res["findings"] if x["id"] == "defects") if any(x["id"] == "defects" for x in res["findings"]) else None
    assert d is None or d["verified_probability"] == 0.2                    # not confirmed at full resolution
    assert "lip sync" in res["not_judged"] and (root / res["path"]).is_file()


# --------------------------------------------------------------------------- review findings (blind review 2026-12-01)

def test_parallel_asks_cannot_overrun_the_request_cap(root):
    import threading
    import time as _t

    class Slow(Fake):
        def __call__(self, inputs, attempt):
            _t.sleep(0.2)
            return super().__call__(inputs, attempt)

    jv, f = client(root, {"max_requests": 3}, fake=Slow())
    errs = []

    def go(i):
        try:
            jv.ask("context", f"s{i}", Q, data_class="synthetic")
        except J.JevBudgetExceeded as e:
            errs.append(e)

    th = [threading.Thread(target=go, args=(i,)) for i in range(8)]
    [t.start() for t in th]
    [t.join() for t in th]
    assert len(f.calls) == 3 and len(errs) == 5 and jv.usage()["billable_requests"] == 3


def test_unsettled_reservation_counts_against_the_cap(root):
    jv, f = client(root, {"max_requests": 1}, fake=Fake(fail=[RuntimeError("killed")]))

    def boom(inputs, attempt):
        raise RuntimeError("hook killed mid-call")

    jv._transport = boom
    with pytest.raises(RuntimeError):
        jv.ask("context", "x", Q, data_class="synthetic")
    assert jv.usage()["billable_requests"] == 1                  # the in-flight call stays counted


@pytest.mark.parametrize("s,secret", [('{"api_key": "abcdef123456"}', "abcdef123456"),
                                      ('"token":"abcdefghijkl"', "abcdefghijkl"),
                                      ("--api-key abcdef123456", "abcdef123456"),
                                      ("https://u:pw123456@h/x", "pw123456")])
def test_redact_json_flags_and_url_credentials(s, secret):
    assert secret not in J.redact(s)


def test_ids_status_and_directories_survive_and_chained_reads_are_verbatim(root):
    body = [f"line {i} " + "x" * 60 for i in range(400)]
    body[200] = "job_id: 8f3a9c2d1e0b7a6f"
    body[210] = "HTTP/1.1 404 Not Found"
    body[220] = "output dir /home/x/proj/out"
    body[230] = "commit 1a2b3c4d5e6f7a8b9c0d"
    out, st = jev_context.squeeze(root, "python job.py", "\n".join(body), min_chars=1000)
    for must in body[200], body[210], body[220], body[230]:
        assert must in out
    assert str(root) in out                                       # absolute archive path
    out, st = jev_context.squeeze(root, "cd d && cat file.txt", "\n".join(body), min_chars=1000)
    assert st["skipped"] == "verbatim read"


def test_measurement_columns_are_not_collapsed(root):
    rows = [f"shot {i}: duration {3 + i * 0.37:.2f} s" for i in range(300)]
    out, _ = jev_context.squeeze(root, "python durations.py", "\n".join(rows), min_chars=1000, head=400, tail=10)
    assert all(r in out for r in rows)


def test_cli_falls_back_on_any_error_and_keeps_paths_inside(proj, tmp_path_factory):
    _project(proj, {"mode": "active", "send": ["production_spec", "production_images"]})
    r = proj.fcc("jev", "inspect", "--media", "/nonexistent/clip.mp4", "--project", str(proj.root))
    assert r.returncode == 0 and '"fallback"' in r.stdout
    r = proj.fcc("jev", "precheck", "--packet", "../../etc", "--project", str(proj.root))
    assert r.returncode == 0 and "no review packet" in r.stdout
    out = tmp_path_factory.mktemp("o") / "cred.md"
    out.write_text("secret")
    r = proj.fcc("jev", "precheck", "--spec", str(out), "--project", str(proj.root))
    assert r.returncode == 0 and "outside the project" in r.stdout


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="ffmpeg not installed")
def test_cross_frame_findings_are_not_downgraded_by_one_frame(root):
    clip = root / "media/clip.mp4"
    clip.parent.mkdir(exist_ok=True)
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                    "testsrc2=size=640x360:rate=24:duration=3", "-pix_fmt", "yuv420p", str(clip)], check=True)
    over = {"continuity": {"noul": 0.9}, "continuity__where": {"choice": "T03", "confidence": 0.9}, "v": {"noul": 0.0}}
    jv, f = client(root, fake=Fake(override=over))
    res = jev_visual.inspect(jv, root, clip, {}, data_class="synthetic")
    c = next(x for x in res["findings"] if x["id"] == "continuity")
    assert c["status"] == "problem" and "verified_probability" not in c
    assert not any(any(i["key"] == "frame" for i in x.get("images", [])) for x, _ in f.calls)


def test_progress_lines_with_ok_collapse_but_errors_stay(root):
    lines = [f"[{i:04d}] uploading chunk {i}/3000 ... ok" for i in range(3000)]
    lines.insert(1500, "ERROR: checksum mismatch on chunk 1500")
    out, st = jev_context.squeeze(root, "python upload.py", "\n".join(lines), min_chars=1000)
    assert "ERROR: checksum mismatch on chunk 1500" in out and st["delivered_chars"] < 20_000


@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="ffmpeg not installed")
def test_identity_uses_face_crops_side_by_side(root):
    media = root / "media"
    media.mkdir(exist_ok=True)
    clip, ref = media / "c.mp4", media / "anna_ref.png"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                    "testsrc2=size=1920x1080:rate=24:duration=2", "-pix_fmt", "yuv420p", str(clip)], check=True)
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i",
                    "color=c=gray:s=1024x1536", "-frames:v", "1", str(ref)], check=True)
    over = {"face0__where": {"choice": "T04", "confidence": 0.9},
            "face": {"type": "box", "box": {"top": 0.2, "bottom": 0.4, "left": 0.4, "right": 0.55}, "confidence": 0.9},
            "different": {"noul": 0.85}}
    jv, f = client(root, fake=Fake(override=over))
    res = jev_visual.inspect(jv, root, clip, {"characters": [{"name": "Anna", "look": "grey coat"}]},
                             references={"Anna": ref}, data_class="synthetic")
    idf = next(x for x in res["findings"] if x["id"] == "identity_Anna")
    assert idf["status"] == "problem" and idf["t"] == pytest.approx(0.75, abs=0.01)
    pair = Path(idf["pair"])
    w, h = jev_visual._dims(pair)
    assert h == jev_visual.FACE_HEIGHT and 280 <= w <= 1568
    last = f.calls[-1][0]
    assert [i["key"] for i in last["images"]] == ["pair"]               # judged on the pair, not on whole frames
    sheet_calls = [c for c, _ in f.calls if any(i["key"] == "sheet" for i in c.get("images", []))]
    assert all(len(c["images"]) == 1 for c in sheet_calls)               # references are not sent with the sheet
