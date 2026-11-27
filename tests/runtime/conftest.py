"""Fixtures: an isolated FilmCrewCodex project initialised by the real `fcc init`, an owner test key, and a helper
that runs the *installed* hook entry point exactly as Claude Code does (python3 -I .fcc/runtime/fcc.py hook ...,
JSON on stdin)."""

from __future__ import annotations

import datetime as dt
import json
import os
import stat
import subprocess
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "runtime"))

from fcclib import init as fcc_init  # noqa: E402
from fcclib import sign  # noqa: E402
from fcclib.util import iso, sha256_file  # noqa: E402

NOW = dt.datetime.now(dt.timezone.utc)


def keygen(path: Path, comment: str = "test") -> Path:
    subprocess.run(["ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-C", comment, "-f", str(path)], check=True)
    return path


class Proj:
    def __init__(self, root: Path, anchor: Path, key: Path):
        self.root, self.anchor, self.key = root, anchor, key

    # ---- owner records (signed with the test owner key through the library, as `fcc owner sign` does)
    def record(self, kind: str, data: dict, key: Path | None = None, sign_it: bool = True) -> Path:
        d = {"approval": "approvals", "delegation": "delegations", "revocation": "revocations",
             "consent": "consent"}[kind]
        p = self.root / ".fcc/owner" / d / f"{data['id']}.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(data, indent=2))
        if sign_it:
            sign.sign_file(p, key or self.key, kind)
        return p

    def delegation(self, **kw) -> Path:
        base = {"type": "delegation", "schema": "fcc.delegation@1", "id": "DLG-1", "project_id": "testfilm",
                "principal": "owner", "issued_at": iso(NOW - dt.timedelta(hours=1)),
                "expires_at": iso(NOW + dt.timedelta(days=3)), "scope": {"units": ["SC-12/*"]},
                "permitted_operations": ["generation.video.submit"], "budget": {"unit": "credits", "limit": 100},
                "retry_limit": 2, "reference_lock": "delegated", "require_review": False,
                "reserved_decisions": ["story"], "statement": "Produce SC-12 within 100 credits."}
        base.update(kw)
        return self.record("delegation", base)

    def approve_config(self, n: int = 1) -> Path:
        """Owner approval of the exact binding/project configuration (kind `config`, audit A-04)."""
        arts = [{"path": f, "sha256": sha256_file(self.root / f)} for f in (".fcc/bindings.json", ".fcc/project.json")]
        return self.record("approval", {"type": "approval", "schema": "fcc.approval@1", "id": f"APR-CONFIG-{n}",
                                        "project_id": "testfilm", "principal": "owner",
                                        "issued_at": iso(NOW - dt.timedelta(minutes=30) + dt.timedelta(seconds=n)),
                                        "subject": {"unit": "CONFIG", "kind": "config"}, "artifacts": arts,
                                        "statement": "Bindings and project configuration approved."})

    def set_bindings(self, b: dict) -> None:
        (self.root / ".fcc/bindings.json").write_text(json.dumps(b, indent=2))
        n = len(list((self.root / ".fcc/owner/approvals").glob("APR-CONFIG-*.json"))) + 1
        self.approve_config(n)

    def delegate_review(self, pid: str) -> dict | None:
        return self.hook("Agent", {"subagent_type": "fcc-reviewer", "prompt": f"Review packet: {pid}"})

    def frame(self, name: str = "SC-12_S03.png", content: bytes = b"frame-v1") -> Path:
        p = self.root / "media" / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(content)
        return p

    def lock(self, unit: str, files: list[Path], identities: list[str] | None = None) -> None:
        args = ["lock", unit] + [str(f) for f in files]
        if identities is not None:
            args += ["--identities", ",".join(identities)]
        r = self.fcc(*args)
        assert r.returncode == 0, r.stderr

    def fcc(self, *args: str) -> subprocess.CompletedProcess:
        return subprocess.run([sys.executable, "-I", str(self.root / ".fcc/runtime/fcc.py"), *args,
                               "--anchor", str(self.anchor), "--anchor-policy", "user"] if args[0] not in ("init",)
                              else [sys.executable, "-I", str(self.root / ".fcc/runtime/fcc.py"), *args],
                              cwd=self.root, capture_output=True, text=True)

    # ---- the installed PreToolUse hook, invoked like Claude Code
    def hook(self, tool: str, tool_input: dict, agent_type: str | None = None, event: str = "pretooluse",
             extra: dict | None = None) -> dict | None:
        payload = {"session_id": "t", "cwd": str(self.root), "hook_event_name": "PreToolUse", "tool_name": tool,
                   "tool_input": tool_input}
        if agent_type:
            payload["agent_type"] = agent_type
        payload.update(extra or {})
        settings = json.loads((self.root / ".claude/settings.json").read_text())
        ev = {"pretooluse": "PreToolUse", "session-start": "SessionStart", "subagent-stop": "SubagentStop",
              "user-prompt": "UserPromptSubmit"}[event]
        h = settings["hooks"][ev][0]["hooks"][0]
        args = [a.replace("${CLAUDE_PROJECT_DIR}", str(self.root)) for a in h["args"]]
        env = {"PATH": os.environ["PATH"], "HOME": os.environ.get("HOME", ""), "CLAUDE_PROJECT_DIR": str(self.root)}
        r = subprocess.run([h["command"], *args], input=json.dumps(payload), capture_output=True, text=True,
                           cwd=self.root, env=env, timeout=60)
        assert r.returncode == 0, f"hook exited {r.returncode}: {r.stderr}"
        return json.loads(r.stdout) if r.stdout.strip() else None

    def bash(self, command: str, agent_type: str | None = None) -> dict | None:
        return self.hook("Bash", {"command": command}, agent_type)


def decision(out: dict | None) -> str:
    if out is None:
        return "none"
    return out.get("hookSpecificOutput", {}).get("permissionDecision", "context")


@pytest.fixture(autouse=True)
def _isolated_from_the_machine_anchor(tmp_path_factory, monkeypatch):
    """A root-owned /etc/filmcrewcodex/allowed_signers always wins in production (no downgrade). Tests sign with
    their own key, so they must not see the machine's anchor (it exists once the owner installed it)."""
    fake = tmp_path_factory.mktemp("no-machine-anchor") / "allowed_signers"
    monkeypatch.setattr(sign, "STRICT_ANCHOR", fake)
    return fake


def isolate_installed_runtime(root: Path, fake: Path) -> None:
    """The installed runtime runs in a subprocess: point its strict-anchor constant at the test's (absent) path."""
    f = root / ".fcc/runtime/fcclib/sign.py"
    s = f.read_text()
    old = 'STRICT_ANCHOR = Path("/etc/filmcrewcodex/allowed_signers")'
    assert old in s
    f.write_text(s.replace(old, f"STRICT_ANCHOR = Path({str(fake)!r})"))


@pytest.fixture
def proj(tmp_path: Path, _isolated_from_the_machine_anchor: Path) -> Proj:
    root = tmp_path / "film"
    root.mkdir()
    (root / "CLAUDE.md").write_text("# My film\n\nHouse rule: keep takes under 8 s.\n")
    (root / ".claude").mkdir()
    (root / ".claude/settings.json").write_text(json.dumps({
        "model": "opus", "permissions": {"allow": ["Bash(ls:*)"], "deny": ["Read(./secrets/**)"]},
        "hooks": {"PostToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "echo logged"}]}]}}))
    keys = tmp_path / "keys"
    keys.mkdir()
    key = keygen(keys / "owner")
    anchor = keys / "allowed_signers"
    anchor.write_text('owner namespaces="filmcrewcodex-approval,filmcrewcodex-delegation,filmcrewcodex-revocation,'
                      f'filmcrewcodex-consent" {(keys / "owner.pub").read_text().strip()}\n')
    fcc_init.init(root, "testfilm", anchor_policy="user", anchor=anchor)
    isolate_installed_runtime(root, _isolated_from_the_machine_anchor)
    bindings = {
        "schema": "fcc.bindings@1",
        "capabilities": {
            "generation.video.submit": {
                "cost_class": "paid", "entry": {"program": ["bin/studio"], "subcommand": ["clip"]},
                "args": {"value_flags": ["--scene", "--duration"], "dry_run_flags": ["--dry-run"]},
                "unit": "{--scene}/{0}", "cost": {"rate": 7, "per": "--duration", "default": 5},
                "requires": ["authorization", "reference_lock", "budget", "retry_limit", "consent"]},
            "generation.audio.voice": {
                "cost_class": "paid", "entry": {"mcp_tool": ["mcp__studio__speak"]}, "unit": "{unit}",
                "cost": {"fixed": 3}, "requires": ["authorization", "budget", "retry_limit"]},
            "camera.verify": {"cost_class": "free", "run": "bin/studio verify {unit}"},
        },
        "forbidden_programs": [{"name": "vendorcli", "reason": "use generation.video.submit"}],
    }
    (root / ".fcc/bindings.json").write_text(json.dumps(bindings, indent=2))
    (root / "bin").mkdir()
    (root / "bin/studio").write_text("#!/bin/sh\necho studio \"$@\"\n")
    (root / "bin/studio").chmod(0o755)
    (root / "notes").mkdir(exist_ok=True)
    (root / "canon").mkdir(exist_ok=True)
    (root / "notes/author_rationale.md").write_text("I chose handheld because it feels alive.")
    pr = Proj(root, anchor, key)
    pr.approve_config()
    return pr


VIDEO = "bin/studio clip S03 --scene SC-12 --duration 5"
