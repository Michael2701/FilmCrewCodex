"""Production state (Phase 2 `12`): validation and the SessionStart digest.

`state/production.yaml` is the agent-maintained working state. It is never authority: owner records, canon and
decisions outrank it. The digest is printed by the SessionStart hook on startup/resume/clear/compact so recovery does
not depend on conversation memory.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from . import ledger, records, sign
from .project import ConfigError, Project, load
from .util import now_utc

UNIT_STATUSES = {"planned", "in-review", "reviewed", "needs-correction", "locked", "approved", "generating",
                 "generated", "accepted", "rejected", "needs-recheck", "assembled", "blocked", "escalated", "done"}
CORRECTION_STATUSES = {"open", "applied", "revalidated", "failed", "escalated", "closed"}
DEFECT_ORIGINS = {"screenplay-interpretation", "directorial-intent", "environment-geometry", "character-placement",
                  "character-proportions", "blocking", "camera-placement", "framing", "lighting", "performance",
                  "reference-preparation", "generation-specification", "model-limitation", "editing", "sound",
                  "technical-execution", "continuity", "canon-ambiguity", "grade", "vfx-method", "timed-text",
                  "delivery-packaging"}


def load_yaml(path: Path) -> Any:
    try:
        import yaml  # type: ignore
    except ImportError as e:  # pragma: no cover - environment dependent
        raise RuntimeError("PyYAML is required to parse state files (pip install pyyaml)") from e
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


# Grounds on which a question may leave the directing role (fcc-authority "Always reserved").
RESERVED_BASES = {"story", "screenplay", "dialogue", "character-identity", "canon", "creative-brief",
                  "protected-decision", "budget", "scope", "delegation", "consent-rights", "purchase", "publication",
                  "final-acceptance", "authority-conflict"}
DIRECTOR_ROLES = {"filmcrewcodex", "external"}


def director_role(project_data: dict[str, Any] | None) -> str:
    """The project's directing role (`authority.director`); FilmCrewCodex by default."""
    role = str(((project_data or {}).get("authority") or {}).get("director") or "filmcrewcodex").lower()
    return role if role in DIRECTOR_ROLES else "filmcrewcodex"


def validate(data: Any, director: str = "filmcrewcodex") -> list[str]:
    """Structural and authority checks of a production state file. `director` is the project's directing role: when
    FilmCrewCodex directs, production questions are decisions to make (fcc-authority), never open questions."""
    p: list[str] = []
    if not isinstance(data, dict):
        return ["state is not a mapping"]
    if data.get("schema") != "fcc.state@1":
        p.append("schema must be fcc.state@1")
    for key in ("project_id", "phase", "units"):
        if key not in data:
            p.append(f"missing {key}")
    units = data.get("units") or {}
    if not isinstance(units, dict):
        p.append("units must be a mapping unit-id -> record")
        units = {}
    for uid, u in units.items():
        if not isinstance(u, dict):
            p.append(f"units.{uid} must be a mapping")
            continue
        if u.get("status") not in UNIT_STATUSES:
            p.append(f"units.{uid}.status {u.get('status')!r} not in {sorted(UNIT_STATUSES)}")
        att = u.get("attempts", 0)
        if not isinstance(att, int) or att < 0:
            p.append(f"units.{uid}.attempts must be a non-negative integer")
    for q in data.get("open_questions") or []:
        if not isinstance(q, dict):
            p.append("open_questions entries must be mappings")
            continue
        if str(q.get("status", "open")).lower() in ("answered", "closed", "resolved", "withdrawn"):
            continue
        qid, to = q.get("id", "?"), str(q.get("to") or "owner").lower()
        if director == "external" and to == "director":
            continue                        # a human director decides production questions in this project
        if to == "director":
            p.append(f"question {qid}: addressed to 'director', but the directing role is FilmCrewCodex — decide it, "
                     "record it in decisions_applied, and close the question (fcc-authority)")
        basis = q.get("reserved_basis")
        if basis not in RESERVED_BASES:
            p.append(f"question {qid}: reserved_basis {basis!r} not one of {sorted(RESERVED_BASES)} — only reserved "
                     "decisions are escalated; a production question is decided and recorded (fcc-authority)")
    for d in data.get("decisions_applied") or []:
        if not isinstance(d, dict):
            p.append("decisions_applied entries must be mappings")
            continue
        if not d.get("decision"):
            p.append(f"decision {d.get('id', '?')}: missing decision")
        if d.get("supersedes") or d.get("resolves"):
            miss = [k for k in ("alternatives", "evidence") if not d.get(k)] + \
                   ([] if d.get("why") or d.get("rationale") else ["rationale"])
            if miss:
                p.append(f"decision {d.get('id', '?')}: a decision that supersedes or resolves another needs "
                         f"{', '.join(miss)}")
    for c in data.get("open_corrections") or []:
        if not isinstance(c, dict):
            p.append("open_corrections entries must be mappings")
            continue
        for k in ("id", "unit", "origin", "artifact", "correction", "status"):
            if k not in c:
                p.append(f"correction {c.get('id', '?')}: missing {k}")
        if c.get("origin") not in DEFECT_ORIGINS:
            p.append(f"correction {c.get('id', '?')}: origin {c.get('origin')!r} not in the defect-origin taxonomy")
        if c.get("status") not in CORRECTION_STATUSES:
            p.append(f"correction {c.get('id', '?')}: status {c.get('status')!r} invalid")
        tried = c.get("tried") or []
        seen = set()
        for t in tried:
            key = json.dumps(t.get("change") if isinstance(t, dict) else t, sort_keys=True)
            if key in seen:
                p.append(f"correction {c.get('id', '?')}: the same change was tried twice ({key[:60]})")
            seen.add(key)
    return p


def digest(root: Path, anchor: Path, anchor_policy: str, max_chars: int = 3500) -> str:
    try:
        return _digest(root, anchor, anchor_policy, max_chars)
    except Exception as e:  # noqa: BLE001 - recovery context must always print something (audit A-16)
        return (f"FilmCrewCodex: the state digest failed ({type(e).__name__}: {e}). Read state/production.yaml and "
                "run `python3 -I .fcc/runtime/fcc.py state validate` before acting.")


def _digest(root: Path, anchor: Path, anchor_policy: str, max_chars: int = 3500) -> str:
    lines: list[str] = []
    try:
        project = load(root)
    except ConfigError as e:
        return f"FilmCrewCodex: project configuration problem: {e}. Gated work is blocked until it is fixed."
    lines.append(f"FilmCrewCodex project {project.id}. Authoritative production state is "
                 f"{project.role('state', 'state/production.yaml')} (read it before acting; update it after every "
                 "decision, gate result or correction). Conversation memory is not production state.")
    a = sign.check_anchor(anchor, anchor_policy)
    lines.append(f"Trust anchor: {'OK' if a.ok else 'REJECTED'} ({a.reason}).")
    now = now_utc()
    if a.ok:
        store = records.load_store(project.owner_store, project.id, anchor, now)
        enforced = all(c.get("instrument_enforced") for c in project.capabilities().values()
                       if c.get("cost_class") == "paid") and project.instrument_paths() is not None
        for r in store.valid("delegation"):
            st = ledger.read(project.ledger_dir / f"{r.id}.jsonl")
            if enforced:   # the instrument is authoritative; its consumption is printed below (audit B M6)
                budgets = "; ".join(f"budget limit {b['limit']:g} {b['unit']}" for b in records.budgets_of(r.data))
            else:
                budgets = "; ".join(f"budget {st.reserved_for(b['unit']):g}/{b['limit']:g} {b['unit']} "
                                    "(gate reservations)" for b in records.budgets_of(r.data))
            lines.append(f"Delegation {r.id}: units {', '.join(r.data['scope']['units'])}; ops "
                         f"{', '.join(r.data['permitted_operations'])}; {budgets}; retry limit {r.data['retry_limit']}; "
                         f"lock mode {r.data['reference_lock']}; expires {r.data['expires_at']}"
                         + ("" if st.ok else f"; LEDGER BROKEN ({st.problem})"))
        if not store.valid("delegation"):
            lines.append("No valid delegation: paid operations need per-unit owner approval.")
        bad = store.invalid()
        if bad:
            lines.append("Ignored owner records: " + "; ".join(f"{r.id} ({r.problems[0]})" for r in bad[:4]))
    lines += instrument_status(project)
    for scope, sp in state_files(project):
        lines += _state_lines(sp, scope, director_role(project.data))
    if not state_files(project):
        lines.append("No production state file yet.")
    gl = project.gate_log
    if gl.is_file():
        denies = []
        for x in gl.read_text(encoding="utf-8", errors="replace").splitlines()[-50:]:
            try:
                denies.append(json.loads(x))
            except ValueError:
                lines.append("Gate log has an unreadable line (ignored).")
        denies = [d for d in denies if isinstance(d, dict) and not d.get("allowed")][-3:]
        for d in denies:
            lines.append(f"Recent gate denial {d.get('gate')} {d.get('unit')}: {' '.join(d.get('reasons', []))[:160]}")
    out = "\n".join(lines)
    out = out[:max_chars] + ("\n[digest truncated]" if len(out) > max_chars else "")
    return out + "\n\n" + project_map(project)


MAP_MAX_CHARS = 16000


def project_map(project: Project, max_chars: int = MAP_MAX_CHARS) -> str:
    """The production's own map (ADR-0036; owner 2026-11-28 "pochemu voobshe nado iskat vsio kazdiy raz?"): cast
    with their approved faces and voices, every unit's status, budgets, open corrections, the commands per stage.
    It is generated by the production's tool from its real records (`roles.map`, default `state/project_map.md`)
    and handed to every session at start, so no session rediscovers the project. Its age is shown: a stale map says
    so instead of passing for the truth."""
    rel = str(project.role("map", "state/project_map.md"))
    f = project.root / rel
    if not f.is_file():
        return (f"No project map ({rel}): the production's tool has not written one. Without it, read the state and "
                "the registry before acting and never assume an asset is missing until you have searched for it.")
    import datetime as _dt
    age_h = (now_utc() - _dt.datetime.fromtimestamp(f.stat().st_mtime, _dt.timezone.utc)).total_seconds() / 3600
    text = f.read_text(encoding="utf-8", errors="replace")
    head = (f"PROJECT MAP ({rel}, generated {age_h:.1f} h ago"
            + ("; OLDER THAN A DAY - regenerate it before relying on it" if age_h > 24 else "") + "):\n")
    from .economy import settings
    summary = int(settings(project)["map_summary_chars"])
    if 0 < summary < min(len(text), max_chars):          # E36: a pointer plus a summary; the session reads the rest on need
        cut = text[:summary]
        cut = cut[:cut.rfind("\n")] if "\n" in cut else cut
        return (head + cut + f"\n[map summary: {len(cut)} of {len(text)} characters; read {project.root / rel} "
                "in full only for the part you need]")
    return head + text[:max_chars] + ("\n[map truncated]" if len(text) > max_chars else "")


def state_files(project: Project) -> list[tuple[str, Path]]:
    """(scope, path) of every production state file. `roles.state` is one file, or a pattern with one `*` per scope
    (e.g. `segments/*/state/production.yaml`: one state file per segment, R-1)."""
    role = str(project.role("state", "state/production.yaml"))
    if "*" not in role:
        p = project.root / role
        return [("", p)] if p.is_file() else []
    pre, post = role.split("*", 1)
    out = []
    for p in sorted(project.root.glob(role)):
        rel = p.relative_to(project.root).as_posix()
        out.append((rel[len(pre):len(rel) - len(post)] if post else rel[len(pre):], p))
    return out


def instrument_status(project: Project) -> list[str]:
    """The instrument's authoritative spend and open operations (OpenMontage production control), so a restarted
    session never repeats a paid operation whose status is pending or unknown (brief §13)."""
    import os
    import subprocess

    paths = project.instrument_paths()
    if paths is None:
        return []
    root, py = paths
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONPATH", "PYTHONHOME")}
    try:
        r = subprocess.run([str(py), "-m", "lib.production_control", "status", "--project", str(project.root),
                            "--json"], cwd=str(root), capture_output=True, text=True, timeout=10, env=env)
        st = json.loads(r.stdout)
    except Exception as e:  # noqa: BLE001
        return [f"Instrument status unavailable ({type(e).__name__}); check `python -m lib.production_control status` "
                "before any paid retry."]
    out = []
    summ = st.get("summary") or {}
    for auth, res in (summ.get("consumed") or {}).items():
        out.append(f"Instrument spend under {auth} (authoritative): " + ", ".join(f"{v:g} {k}" for k, v in res.items())
                   + f" ({st.get('mode')}).")
    for unit, u in sorted((st.get("units") or {}).items())[:12]:
        out.append(f"Instrument unit {unit}: completed {u.get('completed', 0)}, failed {u.get('failed', 0)}, "
                   f"open {u.get('open', 0)}; last {u.get('last_op')} → {u.get('last_output') or '-'} "
                   "(a completed operation is reused, never bought again).")
    for o in (st.get("open") or st.get("reservations") or [])[:5]:
        if isinstance(o, dict) and o.get("state") in ("reserved", "unknown"):
            out.append(f"OPEN paid operation {o.get('op_id')} {o.get('unit')} {o.get('operation')} is {o.get('state')}: "
                       "never resubmit it; reconcile first.")
    return out


def _state_lines(sp: Path, scope: str, director: str = "filmcrewcodex") -> list[str]:
    lines: list[str] = []
    tag = f"[{scope}] " if scope else ""
    if sp.is_file():
        try:
            data = load_yaml(sp)
            probs = validate(data, director)
            lines.append(f"Phase: {data.get('phase')}. Assignment: {(data.get('assignment') or {}).get('id', '-')}.")
            units = data.get("units") or {}
            counts: dict[str, int] = {}
            for u in units.values():
                if isinstance(u, dict):
                    counts[str(u.get("status"))] = counts.get(str(u.get("status")), 0) + 1
            if counts:
                lines.append("Units: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())) + ".")
            oc = [c for c in data.get("open_corrections") or [] if isinstance(c, dict)
                  and c.get("status") not in ("closed",)]
            for c in oc[:5]:
                lines.append(f"Open correction {c.get('id')}: {c.get('unit')} origin={c.get('origin')} "
                             f"artifact={c.get('artifact')} status={c.get('status')}.")
            qs = [q for q in (data.get("open_questions") or []) if isinstance(q, dict)
                  and str(q.get("status", "open")).lower() not in ("answered", "closed")]
            if director == "filmcrewcodex":
                lines.append("Directing role: FilmCrewCodex (you direct; escalate only reserved decisions).")
            for q in qs[:8]:
                lines.append(f"Open question {q.get('id')} for {q.get('to') or q.get('needs') or 'owner'}"
                             f" [{q.get('reserved_basis') or 'NO RESERVED BASIS — decide it'}]: "
                             f"{str(q.get('question'))[:160]}")
            if len(qs) > 8:
                lines.append(f"… {len(qs) - 8} more open questions in the state file.")
            for pa in (data.get("pending_approvals") or [])[:3]:
                if isinstance(pa, dict):
                    lines.append(f"Pending owner approval: {pa.get('unit')} {pa.get('kind')}.")
            nxt = data.get("next") or []
            if nxt:
                lines.append("Next: " + "; ".join(str(x) for x in nxt[:3]))
            if probs:
                lines.append("State file problems: " + "; ".join(probs[:3]))
        except Exception as e:  # noqa: BLE001 - digest must never crash the session
            lines.append(f"{tag}State file unreadable ({e}); read it directly.")
    return [tag + x if tag and not x.startswith(tag) else x for x in lines]

