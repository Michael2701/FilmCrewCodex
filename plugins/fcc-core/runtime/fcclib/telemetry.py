"""Professional production telemetry (portable, ADR-0030): versioned JSONL events in the project's local spool.

FilmCrewCodex emits; any analytics system may consume (OpenMontage ingests it, docs/TELEMETRY.md). No dependency on
a running service or database. Collection is automatic at the Claude Code hook boundaries that already exist:

  SessionStart      session.started      source startup|resume|clear|compact, FCC + skill-library version
  UserPromptSubmit  prompt.submitted     a turn: size, origin (owner | system-injected), slash command; never text
  PreToolUse        skill.invoked        Skill tool calls, with the skill's content hash at invocation time
                    agent.requested      Agent tool calls (subagent type; the review packet id when there is one)
                    gate.denied          every denial the hook returns (gate, reason class) — paid-gate decisions
                                         are also in the authoritative gate log; this event adds protection denials
  SubagentStop      agent.stopped        subagent type and the review packet it answered, if any

Rules (TELEMETRY.md §Privacy): no prompt or message text, no hidden reasoning, no tool input beyond the fields named
above, no secrets or key material. Strings are truncated. Telemetry never decides anything and never fails a hook:
an emission error is written to `.fcc/telemetry/emit_errors.log` (never silently dropped) and the hook continues.
Authoritative records (gate log, review ledger, owner records, production state) stay where they are; events point at
them by id instead of copying them.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import uuid
from pathlib import Path
from typing import Any

from .util import iso, now_utc

SCHEMA = "fcc.event@1"
SPOOL = ".fcc/telemetry/events.jsonl"
ERRORS = ".fcc/telemetry/emit_errors.log"
EVENT_TYPES = {"session.started", "prompt.submitted", "skill.invoked", "agent.requested", "gate.denied",
               "agent.stopped", "jev.decision", "jev.context"}
MAX_STR = 240
_PACKET = re.compile(r"Review packet:\s*([A-Za-z0-9._-]+)")
_GATE = re.compile(r"\b(G-[A-Z-]+)\b")
_UNIT = re.compile(r"\bon unit (\S+?)\.?(?:\s|$)")


def _manifest(root: Path) -> dict[str, Any]:
    for p in (root / ".fcc/runtime/skills_manifest.json", Path(__file__).resolve().parent.parent / "skills_manifest.json"):
        try:
            m = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if isinstance(m, dict) and isinstance(m.get("skills", {}), dict):
            return m
    return {}


def _version() -> str:
    try:
        from . import __version__  # type: ignore[attr-defined]
        return str(__version__)
    except Exception:  # noqa: BLE001
        return "unknown"


def _short(v: Any) -> Any:
    if isinstance(v, str):
        return v if len(v) <= MAX_STR else v[:MAX_STR] + "…"
    return v


def _skill_key(name: str) -> str:
    """'fcc-core:fcc-wf-previs' → 'fcc-wf-previs' (the plugin prefix is reported separately)."""
    return name.split(":", 1)[1] if ":" in name else name


def make_event(root: Path, etype: str, payload: dict[str, Any], fields: dict[str, Any],
               key: str | None = None) -> dict[str, Any]:
    if etype not in EVENT_TYPES:
        raise ValueError(f"unknown event type {etype}")
    man = _manifest(root)
    sid = payload.get("session_id")
    # deterministic id when the event has a natural key (replays and duplicate hook calls collapse); else random
    eid = hashlib.sha256(f"{etype}|{sid}|{key}".encode()).hexdigest()[:32] if key else uuid.uuid4().hex
    project_id = None
    try:
        project_id = json.loads((root / ".fcc/project.json").read_text(encoding="utf-8")).get("project_id")
    except (OSError, ValueError):
        pass
    ev = {"schema": SCHEMA, "event_id": eid, "type": etype, "ts": iso(now_utc()), "project_id": project_id,
          "session_id": sid, "agent_id": payload.get("agent_id"), "agent_type": payload.get("agent_type"),
          "fcc_version": man.get("fcc_version") or _version(), "library_sha256": man.get("library_sha256"),
          "source": "fcc-hook"}
    ev.update({k: _short(v) for k, v in fields.items() if v is not None})
    return {k: v for k, v in ev.items() if v is not None}


def append(root: Path, event: dict[str, Any]) -> None:
    """One os.write on an O_APPEND descriptor: no lock to wait for (an agent holding a lock on the spool cannot stall
    the hook), and Linux appends a single write of a regular file atomically, so concurrent hooks never interleave."""
    p = root / SPOOL
    p.parent.mkdir(parents=True, exist_ok=True)
    data = (json.dumps(event, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
    fd = os.open(p, os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_NONBLOCK, 0o644)
    try:
        n = os.write(fd, data)
        if n != len(data):
            os.write(fd, b"\n")        # terminate the partial line so the next event starts clean (it becomes an issue)
            raise OSError(f"short write {n}/{len(data)}")
    finally:
        os.close(fd)


def emit(root: Path | None, etype: str, payload: dict[str, Any], fields: dict[str, Any], key: str | None = None) -> None:
    """Never raises. Failures are logged next to the spool so missing evidence is visible, not silent."""
    if root is None:
        return
    try:
        append(root, make_event(root, etype, payload, fields, key))
    except Exception as e:  # noqa: BLE001
        log_error(root, etype, e)


def log_error(root: Path | None, etype: str, e: BaseException) -> None:
    """Never raises, never waits."""
    if root is None:
        return
    try:
        ep = root / ERRORS
        ep.parent.mkdir(parents=True, exist_ok=True)
        fd = os.open(ep, os.O_WRONLY | os.O_APPEND | os.O_CREAT | os.O_NONBLOCK, 0o644)
        try:
            os.write(fd, (json.dumps({"ts": iso(now_utc()), "type": etype,
                                      "error": f"{type(e).__name__}: {e}"[:400]}) + "\n").encode())
        finally:
            os.close(fd)
    except Exception:  # noqa: BLE001
        pass


def safe(fn, root: Path | None, payload: Any, *args: Any, **kw: Any) -> None:
    """Hook adapters run behind this guard: a malformed payload or manifest never turns into a hook failure."""
    try:
        if not isinstance(payload, dict):
            raise ValueError("hook payload is not an object")
        fn(root, payload, *args, **kw)
    except Exception as e:  # noqa: BLE001
        log_error(root, getattr(fn, "__name__", "adapter"), e)


# --------------------------------------------------------------------------- hook adapters

def on_session_start(root: Path | None, payload: dict[str, Any]) -> None:
    emit(root, "session.started", payload, {"start_source": payload.get("source"), "model": payload.get("model")})


# Claude Code injects some turns itself (a finished background task, reminders); they are not the owner speaking.
SYSTEM_PROMPT_PREFIXES = ("<task-notification", "<system-reminder", "<local-command", "<bash-", "<command-message")


def on_prompt(root: Path | None, payload: dict[str, Any]) -> None:
    text = str(payload.get("prompt") or "")
    origin = "system" if text.lstrip().startswith(SYSTEM_PROMPT_PREFIXES) else "owner"
    m = re.match(r"\s*/([A-Za-z0-9:._-]+)", text)
    cmd = m.group(1) if m and origin == "owner" else None
    fields: dict[str, Any] = {"chars": len(text), "command": cmd, "origin": origin}
    if cmd:
        skill = _skill_key(cmd)
        info = (_manifest(root or Path(".")).get("skills") or {}).get(skill) if root else None
        if info:
            fields.update({"skill": skill, "skill_sha256": info.get("sha256"), "skill_version": info.get("version"),
                           "skill_kind": info.get("kind"), "invocation": "explicit"})
    emit(root, "prompt.submitted", payload, fields)


def on_pretooluse(root: Path | None, payload: dict[str, Any], decision: dict[str, Any] | None) -> None:
    tool = payload.get("tool_name") or ""
    tin = payload.get("tool_input") if isinstance(payload.get("tool_input"), dict) else {}
    tid = payload.get("tool_use_id")
    denied = bool(decision) and (decision.get("hookSpecificOutput") or {}).get("permissionDecision") == "deny"
    if tool == "Skill":
        name = str(tin.get("skill") or "")
        skill = _skill_key(name)
        info = (_manifest(root).get("skills") or {}).get(skill, {}) if root else {}
        emit(root, "skill.invoked", payload,
             {"skill": skill, "skill_plugin": name.split(":", 1)[0] if ":" in name else None,
              "skill_sha256": info.get("sha256"), "skill_version": info.get("version"), "skill_kind": info.get("kind"),
              "known_skill": bool(info), "args_chars": len(str(tin.get("args") or "")), "tool_use_id": tid,
              "invocation": "model",
              "denied": denied}, key=tid)
    elif tool in ("Agent", "Task"):
        m = _PACKET.search(str(tin.get("prompt") or ""))
        emit(root, "agent.requested", payload,
             {"subagent_type": tin.get("subagent_type"), "packet": m.group(1) if m else None, "tool_use_id": tid,
              "denied": denied}, key=tid)
    if denied:
        reason = str((decision.get("hookSpecificOutput") or {}).get("permissionDecisionReason") or "")
        g = _GATE.search(reason)
        u = _UNIT.search(reason)
        gate = g.group(1) if g else _reason_class(reason)
        emit(root, "gate.denied", payload,
             {"tool": tool, "gate": gate, "unit": u.group(1) if u else None,
              "tool_use_id": tid},             # never the reason text: gate reasons can quote the command
             key=f"deny:{tid}" if tid else None)


def _reason_class(reason: str) -> str:
    r = reason.lower()
    for needle, cls in (("cannot inspect", "OPAQUE-COMMAND"), ("protected", "PROTECTED-PATH"), ("credential", "CREDENTIALS"), ("blind review", "REVIEW-ISOLATION"),
                        ("configuration", "CONFIG"), ("internal error", "INTERNAL-ERROR"), ("unreadable", "INPUT")):
        if needle in r:
            return cls
    return "OTHER"


def on_subagent_stop(root: Path | None, payload: dict[str, Any], captured: str | None = None) -> None:
    msg = str(payload.get("last_assistant_message") or "")
    m = re.search(r"^\s*PACKET:\s*([A-Za-z0-9._-]+)", msg, re.M)
    emit(root, "agent.stopped", payload, {"packet": m.group(1) if m else None, "capture": captured},
         key=payload.get("agent_id"))
