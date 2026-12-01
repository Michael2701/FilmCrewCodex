"""Context economy for large, noisy tool output (Bash) before it enters Claude's context.

Principles adapted from jev-pruner (MIT, tamaratran/jev-pruner @ edbc602): skip small outputs and outputs the agent
asked to read verbatim; protect diagnostics and results by rule; archive the original before anything is dropped and
point to it; keep the first and last part; when in doubt, keep. Unlike jev-pruner, nothing of the session history is
sent: Jev sees only the command, its description and the candidate chunks (redacted).

Order: deterministic filtering first (carriage-return progress, runs of near-identical lines, head/tail + protected
lines). Jev (noul per chunk) is asked only about the middle chunks deterministic rules could not classify, and only
when the `context` feature is ACTIVE and `tool_output` is in the owner's `jev.send` allowlist. Any failure returns the
original output. In SHADOW mode the original is delivered and only the would-be savings are recorded.

Project settings (`.fcc/project.json` → `jev`): "context_min_chars" (default 4000; measured on 30 production sessions: 16000 caught 1 Bash output in 3886), "context_head" (40),
"context_tail" (60).
"""

from __future__ import annotations

import json
import re
from dataclasses import replace
from pathlib import Path
from typing import Any

from .util import iso, now_utc, sha256_bytes

MIN_CHARS = 4_000
HEAD, TAIL = 40, 60
CHUNK_LINES = 20
MAX_JEV_CHUNKS = 40
KEEP_IF = 0.35                    # noul ≥ this keeps the chunk (lean towards keeping)
CHARS_PER_TOKEN = 4

# Lines never dropped: diagnostics, results, identifiers, paths, money, production constraints.
PROTECT = re.compile(
    r"(?i)(error|warn|fail|exception|traceback|fatal|denied|refus|abort|assert|panic|segfault|killed|"
    r"exit (code|status)|returncode|exited|\bpassed\b|\bskipped\b|\bxfail|\bok\b|✓|✗|\bG-[A-Z-]+\b|"
    r"budget|credit|cost|\$\d|\busd\b|canon|continuity|\b(APR|DLG|REV|CR|ENG|M)-?\d|op_id|unit[ =:]|"
    r"RENDER_OK|Saved:|written|wrote|created|sha256|verdict|summary|total|result|blocked|done\b|"
    r"\bids?\b|_id\b|\buuid\b|\b[0-9a-f]{12,}\b|\bstatus\b|\bhttps?\b|HTTP/\d|\bexit\b)")
PATHLIKE = re.compile(r"(?:^|[\s'\"=(])(?:(?:/|\./|~/)[\w.-]+/[\w./-]*|[\w.-]+/[\w./-]+\.\w{1,5}\b)")
VERBATIM_CMD = re.compile(r"^\s*(cat|less|head|tail|sed\s+-n|jq|git\s+(-C\s+\S+\s+)?(diff|show|log)|diff|nl|bat|"
                          r"awk|grep|rg|find|ls|tree|python3?\s+-m\s+json\.tool)\b")
# progress-like lines: only these are collapsed into "[… N similar lines …]" (a column of measurements is data)
PROGRESS = re.compile(r"(?i)\d+\s*/\s*\d+|%|\bit/s\b|\bETA\b|Fra:|\bsample|progress|\bstep\b|\bchunk|\bepoch|"
                      r"\btile\b|\bdownload|\bupload|\b(kb|mb|gb)/s\b|^\s*[.=#>-]+\s*$")
SECRET_CMD = re.compile(r"(?i)\b(env|printenv|set)\b\s*($|\|)|\.env\b|credential|secret|token|passw|ssh-key|gpg")
STRUCTURED = re.compile(r"^\s*[\[{]")
NUM = re.compile(r"\d+(?:\.\d+)?")


WEAK = re.compile(r"(?i)\bok\b|\bdone\b|✓")     # on every line of a progress stream: not a reason to keep it


def _protected(line: str) -> bool:
    line = WEAK.sub("", line)
    return bool(PROTECT.search(line) or PATHLIKE.search(line))


def _cr(text: str) -> str:
    """Progress bars rewrite one line with carriage returns: keep only what the terminal finally shows."""
    return "\n".join(ln.rsplit("\r", 1)[-1] if "\r" in ln else ln for ln in text.split("\n"))


def _collapse_runs(lines: list[str]) -> list[str]:
    """Runs of ≥ 4 lines identical after masking numbers → first, '[N similar lines]', last."""
    out: list[str] = []
    i = 0
    while i < len(lines):
        key = NUM.sub("#", lines[i]).strip()
        j = i + 1
        while j < len(lines) and NUM.sub("#", lines[j]).strip() == key and not _protected(lines[j]):
            j += 1
        n = j - i
        if n >= 4 and key and (PROGRESS.search(lines[i]) or NUM.sub("", lines[i]) == lines[i]):
            out += [lines[i], f"[… {n - 2} similar lines …]", lines[j - 1]]
        else:
            out += lines[i:j]
        i = j
    return out


def eligible(command: str, text: str, min_chars: int = MIN_CHARS) -> str | None:
    """None if this output may be filtered, else why not."""
    if len(text) < min_chars:
        return "small"
    if SECRET_CMD.search(command or ""):
        return "secret-looking command"
    if any(VERBATIM_CMD.search(seg) for seg in re.split(r"&&|\|\||;|\|", command or "")):
        return "verbatim read"
    if STRUCTURED.match(text) and text.rstrip()[-1:] in "]}":
        try:
            json.loads(text)
            return "structured data"
        except ValueError:
            pass
    if text.lstrip().startswith(("diff --git", "--- ", "@@ ")):
        return "diff"
    return None


def deterministic(text: str, head: int = HEAD, tail: int = TAIL) -> tuple[list[str], list[tuple[int, list[str]]]]:
    """(kept skeleton with placeholders, middle chunks [(placeholder index, lines)] that rules could not decide)."""
    lines = _collapse_runs(_cr(text).split("\n"))
    if len(lines) <= head + tail:
        return lines, []
    out = lines[:head]
    chunks: list[tuple[int, list[str]]] = []
    pending: list[str] = []

    def flush():
        for k in range(0, len(pending), CHUNK_LINES):
            out.append("")                                   # placeholder, filled after the decision
            chunks.append((len(out) - 1, pending[k:k + CHUNK_LINES]))
        pending.clear()

    for ln in lines[head:len(lines) - tail]:
        if _protected(ln):
            flush()
            out.append(ln)
        else:
            pending.append(ln)
    flush()
    out += lines[len(lines) - tail:]
    return out, chunks


def _assemble(skeleton: list[str], chunks: list[tuple[int, list[str]]], keep: set[int]) -> str:
    out = list(skeleton)
    for i, (pos, lines) in enumerate(chunks):
        out[pos] = "\n".join(lines) if i in keep else f"[… {len(lines)} lines omitted …]"
    # merge adjacent omission markers
    merged: list[str] = []
    for ln in out:
        m, prev = re.fullmatch(r"\[… (\d+) lines omitted …\]", ln), (merged[-1] if merged else "")
        pm = re.fullmatch(r"\[… (\d+) lines omitted …\]", prev)
        if m and pm:
            merged[-1] = f"[… {int(m.group(1)) + int(pm.group(1))} lines omitted …]"
        else:
            merged.append(ln)
    return "\n".join(merged)


def ask_jev(jev: Any, command: str, description: str, chunks: list[tuple[int, list[str]]]) -> set[int]:
    """Indexes of chunks to keep. Chunks beyond the per-request cap, and every chunk on failure, are kept."""
    from .jev import noul, redact

    keep = set(range(len(chunks)))
    asked = list(range(min(len(chunks), MAX_JEV_CHUNKS)))
    if not asked:
        return keep
    state = {"task": redact(f"{description}\n$ {command}")[:600],
             "chunks": {f"c{i}": redact("\n".join(chunks[i][1]))[:3000] for i in asked}}
    qs = {f"c{i}": noul(f"Does chunk `chunks.c{i}` contain any line the agent still needs for this task (an error, "
                        "warning, result, identifier, path, number or decision input)?",
                        true="at least one line is needed to act on or verify the task",
                        false="every line is disposable progress or repetition")
          for i in asked}
    ans = jev.ask("context", state, qs, data_class="tool_output").answers
    for i in asked:
        if float(ans[f"c{i}"]["noul"]) < KEEP_IF:
            keep.discard(i)
    return keep


def squeeze(root: Path, command: str, text: str, *, description: str = "", jev: Any = None,
            min_chars: int = MIN_CHARS, head: int = HEAD, tail: int = TAIL) -> tuple[str, dict[str, Any]]:
    """(text to deliver, stats). Never raises: any problem delivers the original."""
    stats: dict[str, Any] = {"original_chars": len(text), "delivered_chars": len(text), "method": "none"}
    try:
        why = eligible(command, text, min_chars)
        if why:
            stats["skipped"] = why
            return text, stats
        skeleton, chunks = deterministic(text, head, tail)
        keep = set(range(len(chunks)))
        method = "deterministic"
        if chunks and jev is not None:
            try:
                keep = ask_jev(jev, command, description, chunks)
                method = "deterministic+jev"
            except Exception as e:  # noqa: BLE001 - Jev is optional; keep everything it did not decide
                stats["jev_error"] = f"{type(e).__name__}: {e}"[:200]
        else:
            keep = set()                                          # no Jev: the middle unprotected chunks are dropped
        body = _assemble(skeleton, chunks, keep)
        if len(body) >= len(text) * 0.9:
            stats["skipped"] = "no useful reduction"
            return text, stats
        oid = f"{iso(now_utc()).replace(':', '')}-{sha256_bytes(text.encode('utf-8', 'replace'))[:10]}"
        arch = root / ".fcc/jev/outputs" / f"{oid}.txt"
        arch.parent.mkdir(parents=True, exist_ok=True)
        arch.write_text(text, encoding="utf-8", errors="replace")
        rel = arch.relative_to(root).as_posix()
        footer = (f"\n[fcc context economy: {len(text)} → {len(body)} chars; nothing marked as error/result/path was "
                  f"dropped; full output: {arch.resolve()}]")
        stats.update(delivered_chars=len(body) + len(footer), method=method, archive=rel,
                     chunks=len(chunks), chunks_kept=len(keep))
        return body + footer, stats
    except Exception as e:  # noqa: BLE001
        stats.update(skipped="filter error", error=f"{type(e).__name__}: {e}"[:200], delivered_chars=len(text))
        return text, stats


def record(root: Path, stats: dict[str, Any], mode: str, command: str) -> None:
    """Context ledger (measured characters; tokens are an estimate at 4 chars/token, labelled as such)."""
    orig = stats["original_chars"]
    from .jev import redact
    rec = {"ts": iso(now_utc()), "mode": mode, "command": redact(command)[:120], **stats,
           "est_tokens_excluded": max(0, orig - stats["delivered_chars"]) // CHARS_PER_TOKEN,
           "est_tokens_would_exclude": max(0, orig - stats.get("would_deliver", stats["delivered_chars"]))
           // CHARS_PER_TOKEN}
    p = root / ".fcc/jev/context.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False, sort_keys=True) + "\n")
    try:
        from . import telemetry
        telemetry.emit(root, "jev.context", {}, {k: rec.get(k) for k in (
            "mode", "method", "skipped", "original_chars", "delivered_chars", "est_tokens_excluded",
            "est_tokens_would_exclude")})
    except Exception:  # noqa: BLE001
        pass


def on_posttooluse(root: Path, payload: dict[str, Any], project: Any) -> dict[str, Any] | None:
    """PostToolUse (Bash): the hook output replacing what Claude sees, or None to leave the output alone."""
    from .jev import Jev, JevConfig

    if payload.get("tool_name") != "Bash":
        return None
    resp = payload.get("tool_response")
    if not isinstance(resp, dict) or resp.get("isImage") or resp.get("interrupted"):
        return None
    cfg = JevConfig.from_project(project.data)
    mode = cfg.feature_mode("context")
    if mode == "off":
        return None
    raw = project.data.get("jev") or {}
    tin = payload.get("tool_input") if isinstance(payload.get("tool_input"), dict) else {}
    command, desc = str(tin.get("command") or ""), str(tin.get("description") or "")
    stdout = resp.get("stdout") if isinstance(resp.get("stdout"), str) else ""
    use_jev = mode == "active" and "tool_output" in cfg.send
    jev = Jev(project, config=replace(cfg, timeout_s=min(cfg.timeout_s, 20), max_retries=0)) if use_jev else None
    new, stats = squeeze(root, command, stdout, description=desc, jev=jev,
                         min_chars=int(raw.get("context_min_chars", MIN_CHARS)),
                         head=int(raw.get("context_head", HEAD)), tail=int(raw.get("context_tail", TAIL)))
    if mode == "shadow":
        stats["would_deliver"] = stats["delivered_chars"]
        stats["delivered_chars"] = len(stdout)
        record(root, stats, mode, command)
        return None
    record(root, stats, mode, command)
    if new == stdout:
        return None
    return {"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                   "updatedToolOutput": {"stdout": new, "stderr": resp.get("stderr", ""),
                                                         "interrupted": bool(resp.get("interrupted")),
                                                         "isImage": False}}}
