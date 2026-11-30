"""Deterministic production gates (ADR-0009, ADR-0010; Phase 2 `10`).

Mandatory gates evaluated for every paid capability call:
  G-AUTH       a valid owner authorization (signed delegation covering unit + operation, or a signed approval that
               authorizes this operation for this unit)
  G-REF-FRAME  the inputs are locked and unchanged: every artifact hash in the signed approval (reference_lock=owner)
               or in the agent's lock record (reference_lock=delegated) matches the file on disk now
  G-BUDGET     reserved spend + this estimate <= authorized budget; the ledger chain is intact
  G-RETRY      attempts for this unit and operation < retry_limit
  G-CONSENT    every identity used has a valid signed consent record covering the operation (when required)
  G-REVIEW     (only when the delegation sets require_review) a captured independent review PASS for the locked hashes
  G-REPEAT     after two rejects of one failure class (fcc attempt records), an inputs review PASS of the locked hashes
               that ADDRESSES that class (ADR-0035): the cause is found free before another paid attempt

Anything missing or unverifiable denies (fail closed). Read-only and unrelated commands produce no output at all, so
the normal permission flow applies to them unchanged.
"""

from __future__ import annotations

import datetime as _dt
import fcntl
import json
import math
import os
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from . import economy, ledger, records, sign
from .project import ConfigError, Project, find_root, load
from .shellparse import INTERPRETERS, SHELLS, WRITE_COMMANDS, analyze, is_dynamic
from .util import canonical_json, glob_match, iso, now_utc, parse_time, sha256_bytes, sha256_file

READ_ONLY_PROGRAMS = {"ls", "cat", "head", "tail", "less", "more", "grep", "rg", "ag", "wc", "file", "stat", "du",
                      "df", "pwd", "echo", "printf", "which", "type", "diff", "cmp", "sha256sum", "md5sum", "jq",
                      "yq", "tree", "realpath", "dirname", "basename", "sort", "uniq", "cut", "tr", "column", "true",
                      "false", "test", "[", "date", "env", "whoami", "id", "uname", "ps", "nl", "od", "xxd",
                      "hexdump", "strings", "ffprobe", "exiftool", "identify", "mediainfo"}
GIT_WRITE = {"rm", "mv", "checkout", "restore", "reset", "stash", "clean", "apply", "am", "merge", "rebase",
             "cherry-pick", "revert", "pull"}


@dataclass
class Decision:
    gate: str
    allowed: bool
    reasons: list[str] = field(default_factory=list)
    stage: str = ""
    authority: str = ""
    capability: str = ""
    unit: str = ""
    estimate: float = 0.0
    details: dict[str, Any] = field(default_factory=dict)

    def reason_text(self) -> str:
        head = "allowed" if self.allowed else "denied"
        s = f"FilmCrewCodex {self.gate} {head}"
        if self.capability:
            s += f" for {self.capability}"
        if self.unit:
            s += f" on unit {self.unit}"
        s += ". " + " ".join(self.reasons)
        if self.stage:
            s += f" Return to stage: {self.stage}."
        return s


def is_reviewer(agent_type: str | None) -> bool:
    return bool(agent_type) and (agent_type == "fcc-reviewer" or agent_type.endswith(":fcc-reviewer"))


# --------------------------------------------------------------------------- operation evaluation

def _unit_file(unit: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]", "__", unit)


def _hash_mismatches(project: Project, artifacts: list[dict[str, Any]]) -> list[str]:
    bad = []
    for a in artifacts:
        p = project.root / a["path"]
        if not p.is_file():
            bad.append(f"{a['path']} is missing")
        elif sha256_file(p) != a["sha256"]:
            bad.append(f"{a['path']} changed after it was locked/approved (sha256 differs)")
    return bad


def _newest_usable(signed: list[records.Record], usable: set[str], store: records.OwnerStore,
                   what: str) -> tuple[records.Record | None, str]:
    """The newest signed record decides; a tie at the same instant, or a newest record that is revoked, superseded,
    expired or not yet valid, decides nothing (same rule as the instrument)."""
    top, amb = records.newest(signed)
    if top is None:
        return None, amb + "."
    if top.id not in usable:
        why = "revoked or superseded" if top.id in store.revoked_ids else "expired or not yet valid"
        return None, f"The newest {what} is {top.id} and it is {why}; older approvals are superseded and are not used."
    return top, ""


def _covers(delegation: dict[str, Any], unit: str, operation: str) -> bool:
    return (any(glob_match(str(p), unit) for p in delegation["scope"]["units"])
            and operation in delegation["permitted_operations"])


def evaluate_operation(project: Project, capability: str, unit: str, estimate: float | None, anchor: Path,
                       anchor_policy: str, now: _dt.datetime | None = None, reserve: bool = True) -> Decision:
    now = now or now_utc()
    cap = project.capabilities().get(capability, {})
    requires = set(cap.get("requires", ["authorization", "reference_lock", "budget", "retry_limit"]))
    d = Decision("G-AUTH", False, capability=capability, unit=unit, estimate=estimate or 0.0)
    d.details["anchor_policy"] = anchor_policy

    a = sign.check_anchor(anchor, anchor_policy)
    if not a.ok:
        d.reasons.append(f"Trust anchor rejected: {a.reason}.")
        d.stage = "owner setup (fcc owner setup)"
        return d
    if not unit:
        d.reasons.append("The production unit (scene/shot) could not be determined from the call; the binding's unit "
                         "template did not resolve.")
        d.stage = "binding configuration"
        return d

    cst, cdetail = config_status(project, anchor, anchor_policy, now)
    if cst != "approved":
        d.gate = "G-CONFIG"
        d.reasons.append(f"Paid operations need owner-approved binding configuration: {cdetail}.")
        d.stage = "owner (sign a `config` approval of .fcc/bindings.json and .fcc/project.json)"
        return d
    store = records.load_store(project.owner_store, project.id, anchor, now)
    problems = [f"{r.kind} {r.id}: {'; '.join(r.problems)}" for r in store.invalid()]
    if store.revoked_ids:
        d.details["revoked"] = sorted(store.revoked_ids)

    # --- G-AUTH
    delegations = [r for r in store.valid("delegation") if _covers(r.data, unit, capability)]
    # signed approvals regardless of time or revocation: the newest covering one decides (no fallback, CONTRACT rule 7)
    signed_apprs = [r for r in records.load_kind(project.owner_store, "approval", project.id, anchor, now,
                                                 check_time=False) if r.valid]
    usable_apprs = {r.id for r in store.valid("approval")}
    approvals_auth = [r for r in signed_apprs
                      if records.approval_covers(r.data, unit) and capability in r.data.get("authorizes", [])]
    authority: records.Record | None = None
    # The newest SIGNED covering delegation decides, even when it has expired or been revoked: an older, broader
    # delegation never becomes authoritative again (same rule as the instrument, ADR-0022).
    signed = [r for r in records.load_kind(project.owner_store, "delegation", project.id, anchor, now,
                                           check_time=False) if r.valid and _covers(r.data, unit, capability)]
    if signed:
        newest, amb = records.newest(signed)
        if newest is None:
            d.reasons.append(amb + ".")
            d.stage = "owner authorization"
            return d
        if newest.id not in {r.id for r in delegations}:
            why = "revoked or superseded" if newest.id in store.revoked_ids else "expired or not yet valid"
            d.reasons.append(f"The newest owner delegation covering {capability} on {unit} is {newest.id} and it is "
                             f"{why}; older delegations are superseded and are not used.")
            d.stage = "owner authorization (a new delegation)"
            return d
    if delegations:
        authority = max(delegations, key=lambda r: parse_time(r.data["issued_at"]))  # newest wins (R-A1)
    elif approvals_auth:
        authority, why = _newest_usable(approvals_auth, usable_apprs, store, f"owner approval authorizing "
                                        f"{capability} on {unit}")
        if authority is None:
            d.reasons.append(why)
            d.stage = "owner authorization (a new approval)"
            return d
    if authority is None:
        d.reasons.append(f"No valid owner authorization covers operation {capability} on {unit}.")
        if problems:
            d.reasons.append("Records ignored: " + " | ".join(problems[:6]) + ".")
        d.stage = "owner authorization (request a delegation or approval; the agent cannot create one)"
        return d
    d.authority = authority.id
    auth = authority.data

    # --- G-REF-FRAME
    lock_mode = auth.get("reference_lock", "owner") if authority.kind == "delegation" else "owner"
    identities: list[str] | None = None
    locked_hashes: list[dict[str, Any]] = []
    if "reference_lock" in requires:
        d.gate = "G-REF-FRAME"
        if lock_mode == "owner":
            # single-unit approvals of the unit and multi-unit approvals listing it (ADR-0031); the newest signed one
            # decides: if it is revoked or expired the call is refused, never an older approval (CONTRACT rule 7)
            cands = [r for r in signed_apprs if records.approval_covers(r.data, unit)
                     and r.data["subject"]["kind"] in ("reference_frame", "inputs")]
            if not cands:
                d.reasons.append(f"No valid signed owner approval of the reference inputs for {unit}.")
                if problems:
                    d.reasons.append("Records ignored: " + " | ".join(problems[:6]) + ".")
                d.stage = "frame approval (owner)"
                return d
            appr, why = _newest_usable(cands, usable_apprs, store, f"owner approval of the inputs of {unit}")
            if appr is None:
                d.reasons.append(why)
                d.stage = "frame approval (owner) — a new approval"
                return d
            unit_arts = records.approval_artifacts(appr.data, unit)   # only this unit's files of a multi-unit record
            bad = _hash_mismatches(project, unit_arts)
            if bad:
                d.reasons.append(f"Approval {appr.id} is stale: " + "; ".join(bad) + ".")
                d.stage = "frame approval (owner) — re-approve the current frame or restore the approved one"
                return d
            locked_hashes = unit_arts
            identities = appr.data.get("identities")
            d.details["approval"] = appr.id
        else:
            lf = project.locks_dir / f"{_unit_file(unit)}.json"
            try:
                lock = json.loads(lf.read_text(encoding="utf-8"))
            except (OSError, ValueError):
                d.reasons.append(f"No input lock record for {unit} ({lf.relative_to(project.root)}).")
                d.stage = "reference preparation (lock inputs with `fcc lock`)"
                return d
            if lock.get("schema") != "fcc.lock@1" or lock.get("unit") != unit or not lock.get("artifacts"):
                d.reasons.append(f"Lock record {lf.name} is malformed or for another unit.")
                d.stage = "reference preparation"
                return d
            bad = _hash_mismatches(project, lock["artifacts"])
            if bad:
                d.reasons.append("Inputs changed after lock: " + "; ".join(bad) + ".")
                d.stage = "reference preparation — re-validate and re-lock the changed input"
                return d
            locked_hashes = lock["artifacts"]
            identities = lock.get("identities")
            d.details["lock"] = lf.name

    # --- G-REVIEW (optional, delegation-controlled)
    if authority.kind == "delegation" and auth.get("require_review"):
        d.gate = "G-REVIEW"
        ok, why = _review_pass(project, unit, locked_hashes)
        if not ok:
            d.reasons.append(why)
            d.stage = "independent review (/fcc-wf-review)"
            return d

    # --- G-REPEAT (ADR-0035): the same failure twice is a cause in the inputs, found by review before paying again
    from . import attempts
    hist, problem = attempts.history(project, unit, capability)
    if problem:
        d.gate = "G-REPEAT"
        d.reasons.append(problem)
        d.stage = "owner review of the attempt ledger"
        return d
    repeated = attempts.repeated_class(hist)
    if repeated:
        d.gate = "G-REPEAT"
        last_reject = max(e.get("at", "") for e in hist if e.get("verdict") == "reject")
        # the review must cover the current locked inputs (none locked: nothing it could cover) and come after the
        # newest reject: a review whose hypothesis a paid attempt already disproved clears nothing (blind review)
        entry = _review_entry(project, unit, locked_hashes) if locked_hashes else None
        if not entry or entry.get("verdict") != "PASS" or int(entry.get("blocking", 1)) != 0 \
                or repeated not in (entry.get("addresses") or []) or str(entry.get("captured_at", "")) < last_reject:
            d.reasons.append(f"{unit}: the last two attempts were rejected for {repeated}. Another paid attempt needs an "
                             f"independent inputs review PASS of the current locked inputs whose record ADDRESSES "
                             f"{repeated}: what in the inputs caused it and what changed.")
            d.stage = "inputs review (/fcc-wf-review, packet with the attempt history)"
            return d
        d.details["repeat_addressed"] = repeated

    # --- G-CONSENT
    if "consent" in requires and project.data.get("consent", {}).get("required", False):
        d.gate = "G-CONSENT"
        if identities is None:
            d.reasons.append("The approval/lock does not declare `identities` (use [] when no real person's likeness "
                             "or voice is used).")
            d.stage = "provenance and consent"
            return d
        consents = store.valid("consent")
        for ident in identities:
            if not any(c.data["identity"] == ident and capability in c.data["uses"] for c in consents):
                d.reasons.append(f"No valid consent record covers identity {ident} for {capability}.")
                d.stage = "provenance and consent (owner/legal)"
                return d

    # --- G-BUDGET / G-RETRY (under the ledger lock)
    lpath = project.ledger_dir / f"{_unit_file(authority.id)}.jsonl"
    lpath.parent.mkdir(parents=True, exist_ok=True)
    lockf = open(str(lpath) + ".lock", "a+")
    try:
        fcntl.flock(lockf, fcntl.LOCK_EX)
        st = ledger.read(lpath)
        if not st.ok:
            d.gate = "G-BUDGET"
            d.reasons.append(f"Spend ledger {lpath.name} failed its integrity check ({st.problem}).")
            d.stage = "owner review of the ledger"
            return d
        if cap.get("instrument_enforced"):
            # the owner-approved binding says the instrument (OpenMontage production control) reserves budget and
            # counts attempts authoritatively; the hook does not keep a second, never-released reservation
            requires = requires - {"budget", "retry_limit"}
            d.details["instrument_enforced"] = True
        if "budget" in requires:
            d.gate = "G-BUDGET"
            res_name = (cap.get("cost") or {}).get("resource")
            blist = records.budgets_of(auth) if authority.kind == "delegation" else (
                records.budgets_of({"budget": auth["budget"]}) if isinstance(auth.get("budget"), dict) else [])
            pick = [b for b in blist if (res_name is None and len(blist) == 1) or b["unit"] == res_name]
            pick = [b for b in pick if b["operations"] is None or capability in b["operations"]]
            budget = {"unit": pick[0]["unit"], "limit": pick[0]["limit"]} if pick else None
            if not budget:
                d.reasons.append(f"Authority {authority.id} defines no budget for this operation.")
                d.stage = "owner authorization (budget)"
                return d
            if estimate is None:
                d.reasons.append("The binding provides no cost estimate for this call; spend cannot be checked.")
                d.stage = "binding configuration (cost)"
                return d
            limit = float(budget["limit"])
            reserved = st.reserved_for(budget["unit"])
            if reserved + estimate > limit + 1e-9:
                d.reasons.append(f"Budget exhausted: reserved {reserved:g} + estimate {estimate:g} > limit "
                                 f"{limit:g} {budget.get('unit', '')}.")
                d.stage = "producer/owner (budget increase is an owner decision)"
                return d
            d.details["budget"] = {"reserved_before": reserved, "estimate": estimate, "limit": limit,
                                   "unit": budget.get("unit")}
        if "retry_limit" in requires:
            d.gate = "G-RETRY"
            limit_n = int(auth.get("retry_limit", 1))
            cap_n = cap.get("retry_limit")       # a per-capability cap in the owner-approved bindings: the lower wins
            if isinstance(cap_n, int) and not isinstance(cap_n, bool) and cap_n >= 1:
                limit_n = min(limit_n, cap_n)    # (same rule as the instrument's guard; ADR-0039)
            used = st.attempts(unit, capability)
            if used >= limit_n:
                d.reasons.append(f"Attempt limit reached: {used} of {limit_n} paid attempts used for {unit}. "
                                 "Further attempts need a changed upstream specification and owner authority, or a "
                                 "different correction route.")
                d.stage = "shot repair / escalation"
                return d
            d.details["attempt"] = used + 1
        d.gate = "ALL"
        d.allowed = True
        d.reasons.append(f"Authority {authority.id}; inputs locked; "
                         + (f"budget {d.details['budget']['reserved_before'] + (estimate or 0):g}/"
                            f"{d.details['budget']['limit']:g}; " if "budget" in d.details else "")
                         + (f"attempt {d.details['attempt']}." if "attempt" in d.details else ""))
        if reserve and not cap.get("instrument_enforced"):
            ledger.append(lpath, st, {"event": "reserve", "at": iso(now), "unit": unit, "operation": capability,
                                      "resource": (d.details.get("budget") or {}).get("unit"),
                                      "estimate": estimate or 0.0, "authority": authority.id,
                                      "inputs": locked_hashes})
        return d
    finally:
        fcntl.flock(lockf, fcntl.LOCK_UN)
        lockf.close()


def _review_entry(project: Project, unit: str, hashes: list[dict[str, Any]]) -> dict[str, Any] | None:
    """The newest captured review of the unit whose record is intact and whose artifacts cover the locked hashes."""
    want = sorted((a["path"], a["sha256"]) for a in hashes)
    rl = ledger.read(project.ledger_dir / "reviews.jsonl")
    if not rl.ok:
        return {"verdict": "BROKEN", "problem": rl.problem}
    for e in reversed(rl.entries):
        if e.get("unit") != unit:
            continue
        rec = project.root / e.get("record", "")
        if not rec.is_file() or sha256_file(rec) != e.get("record_sha256"):
            continue
        got = sorted((a["path"], a["sha256"]) for a in e.get("artifacts", []))
        if not set(want) <= set(got):
            continue
        return e
    return None


def _review_pass(project: Project, unit: str, hashes: list[dict[str, Any]]) -> tuple[bool, str]:
    e = _review_entry(project, unit, hashes)
    if e is None:
        return False, f"No captured independent review PASS for the current locked inputs of {unit}."
    if e.get("verdict") == "BROKEN":
        return False, f"Review ledger failed its integrity check ({e.get('problem')})."
    if e.get("verdict") == "PASS" and int(e.get("blocking", 1)) == 0:
        return True, "review PASS"
    return False, f"Latest independent review for {unit} is {e.get('verdict')} with {e.get('blocking')} blocking findings."


# --------------------------------------------------------------------------- call extraction

def _parse_args(argv: list[str], value_flags: set[str]) -> tuple[list[str], dict[str, str], set[str]]:
    """Positionals, flag values and boolean flags. Everything after `--` is positional (audit A-09)."""
    pos: list[str] = []
    flags: dict[str, str] = {}
    bools: set[str] = set()
    i = 0
    while i < len(argv):
        t = argv[i]
        if t == "--":
            pos += argv[i + 1:]
            break
        if t.startswith("--") and "=" in t:
            k, v = t.split("=", 1)
            flags[k] = v
        elif t in value_flags and i + 1 < len(argv):
            flags[t] = argv[i + 1]
            i += 1
        elif t.startswith("-") and len(t) > 1:
            bools.add(t)
        else:
            pos.append(t)
        i += 1
    return pos, flags, bools


def _render_unit(template: str, pos: list[str], flags: dict[str, str], inp: dict[str, Any] | None = None) -> str:
    missing = False

    def rep(m: re.Match[str]) -> str:
        nonlocal missing
        key = m.group(1)
        if key.isdigit():
            idx = int(key)
            if idx < len(pos):
                return pos[idx]
        elif key.startswith("-"):
            if key in flags:
                return flags[key]
        elif inp is not None and key in inp:
            return str(inp[key])
        missing = True
        return ""

    out = re.sub(r"\{([^{}]+)\}", rep, template)
    return "" if missing or not out.strip() else out.strip()


def _finite(x: Any) -> float | None:
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) and v >= 0 else None


def _estimate(cost: dict[str, Any] | None, flags: dict[str, str], inp: dict[str, Any] | None = None) -> float | None:
    """Cost estimate; None (→ deny) for anything missing, non-finite or negative (audit A-03)."""
    if not cost:
        return None
    if "fixed" in cost:
        return _finite(cost["fixed"])
    if "rate" in cost and "per" in cost:
        key = cost["per"]
        raw = flags.get(key) if key.startswith("-") else (inp or {}).get(key)
        units = _finite(raw if raw is not None else cost.get("default"))
        rate = _finite(cost["rate"])
        if units is None or rate is None:
            return None
        return rate * units
    return None


@dataclass
class Call:
    capability: str
    unit: str
    estimate: float | None
    dry_run: bool
    argv: list[str]


def entries_of(cap: dict[str, Any]) -> list[dict[str, Any]]:
    """A capability may be reachable through several entry points (e.g. a project CLI and the instrument's generic
    runner): `entries: [{entry, unit, args, unit_mode, cost?}, …]`, each merged over the capability's own fields."""
    ents = cap.get("entries")
    if not isinstance(ents, list) or not ents:
        return [cap]
    base = {k: v for k, v in cap.items() if k != "entries"}
    return [{**base, **e} for e in ents if isinstance(e, dict)]


def _entry_words(project: Project) -> tuple[set[str], set[str]]:
    """(program basenames of paid entries, other gated words: subcommands, mentions, forbidden programs)."""
    progs: set[str] = set()
    words: set[str] = set()
    for cap in (ent for c in project.capabilities().values() for ent in entries_of(c)):
        if cap.get("cost_class") != "paid":
            continue
        e = cap.get("entry") or {}
        for p in e.get("program", []):
            progs.add(Path(p).name)
        for x in e.get("subcommand", []):
            words.update(x if isinstance(x, list) else [x])
        words.update(e.get("mentions", []))
    words.update(f["name"] for f in project.bindings.get("forbidden_programs", []))
    progs.discard("")
    words.discard("")
    return progs, words


def _mentions(text: str, words: set[str], programs: set[str] | None = None) -> list[str]:
    """Gated words in opaque code. A program basename counts only where it could be run (`bin/tool …`, `tool …`), not
    as a directory or module prefix (`tool/flat_check.py`, `tool.flat_check`) — a past false positive. Subcommands and
    declared `mentions` keep the strict rule; the instrument enforces paid calls made from code anyway."""
    progs = programs or set()
    out = []
    for w in words:
        tail = r"(?![A-Za-z0-9_/.-])" if w in progs else r"(?![A-Za-z0-9_-])"
        if re.search(r"(?<![A-Za-z0-9_-])" + re.escape(w) + tail, text):
            out.append(w)
    return sorted(out)


def _abbrev_hit(used: set[str], forbidden: dict[str, str]) -> list[str]:
    """argparse accepts unique prefixes: `--appr` means `--approve` (audit A-09)."""
    hits = []
    for u in used:
        if not u.startswith("--"):
            continue
        for f in forbidden:
            if f == u or (len(u) >= 4 and f.startswith(u)):
                hits.append(f)
    return sorted(set(hits))


def match_bash(project: Project, command: str, cwd: Path) -> tuple[list[Call], list[str]]:
    """Return (gated calls, fail-closed problems)."""
    an = analyze(command)
    calls: list[Call] = []
    problems: list[str] = []
    caps = project.capabilities()
    progs, words = _entry_words(project)
    forbidden = {f["name"]: f.get("reason", "") for f in project.bindings.get("forbidden_programs", [])}

    if an.dynamic:
        problems.append("The program to run is not written literally (" + "; ".join(x[:60] for x in an.dynamic[:2])
                        + "): variables, `$'…'`, globs, braces or command substitution in a program name cannot be "
                        "verified by the gate. Write the program path and its subcommand literally.")
    if an.stdin_code:
        problems.append("The command feeds code to a shell or interpreter on stdin (" + an.stdin_code[0][:60]
                        + "); the gate cannot inspect it. Run the commands directly.")

    for sc in an.commands:
        if not sc.argv:
            continue
        base = Path(sc.argv[0]).name
        if base in forbidden:
            problems.append(f"Direct use of `{base}` is not permitted in this project: {forbidden[base]}")
            continue
        # copying or linking a paid entry point creates an ungated alias of it
        if base in ("cp", "ln", "install", "rsync") and any(Path(t).name in progs for t in sc.argv[1:]
                                                             if not t.startswith("-")):
            problems.append(f"`{base}` would copy or link a gated entry point; run the entry point itself.")
            continue
        if any(Path(t).name in progs and not t.endswith("/") for t in sc.argv[1:]) \
                and [x for x in sc.redirects_out if x not in ("/dev/null", "/dev/stderr", "/dev/stdout")] \
                and base in READ_ONLY_PROGRAMS:
            problems.append("Writing a copy of a gated entry point is not permitted.")
            continue
        for name, cap in ((n, ent) for n, c in caps.items() for ent in entries_of(c)):
            if cap.get("cost_class") != "paid":
                continue
            e = cap.get("entry") or {}
            pnames = {Path(p).name for p in e.get("program", [])}
            if base not in pnames:
                continue
            args = cap.get("args", {})
            vflags = set(args.get("value_flags", []))
            rest = list(sc.argv[1:])
            subs = e.get("subcommand", [])
            if subs:
                # skip leading options (and their values) before the subcommand (audit A-01)
                k = 0
                while k < len(rest) and rest[k].startswith("-"):
                    if rest[k] == "--":
                        k += 1
                        break
                    k += 2 if (rest[k] in vflags and "=" not in rest[k]) else 1
                slot = rest[k:]
                if slot and is_dynamic(slot[0]):
                    problems.append(f"The subcommand of `{base}` is not literal (`{slot[0]}`); write it out.")
                    continue
                seqs = [x if isinstance(x, list) else [x] for x in subs]
                hit_seq = next((q for q in seqs if slot[:len(q)] == q), None)
                if hit_seq is None:
                    continue
                rest = rest[:k] + slot[len(hit_seq):]
            pos, flags, bools = _parse_args(rest, vflags)
            used = bools | set(flags)
            bad_flags = _abbrev_hit(used, args.get("forbidden_flags", {}))
            if bad_flags:
                problems.append("; ".join(f"`{f}` is not available to the agent: {args['forbidden_flags'][f]}"
                                          for f in bad_flags))
                continue
            bad_pos = sorted(set(args.get("forbidden_positionals", {})) & set(pos))
            if bad_pos:
                problems.append("; ".join(f"`{x}` is not accepted: {args['forbidden_positionals'][x]}" for x in bad_pos))
                continue
            if any(is_dynamic(x) for x in pos + list(flags.values())):
                problems.append(f"Arguments of the gated call `{base}` contain expansions or globs; write units and "
                                "values literally so they can be authorized and counted.")
                continue
            dry = bool(set(args.get("dry_run_flags", [])) & used)
            free = bool(set(args.get("free_flags", [])) & used)
            if used & {"--help", "-h"} and not pos:
                continue   # usage text only: nothing runs (M18 false positive)
            if cap.get("unit_mode") == "each_positional":
                if not pos:
                    problems.append(f"{name}: no unit given; name each unit explicitly")
                    continue
                for one in pos:
                    unit = _render_unit(cap.get("unit", ""), [one], flags)
                    calls.append(Call(name, unit, _estimate(cap.get("cost"), flags), dry or free, sc.argv))
            else:
                n_needed = len(set(re.findall(r"\{(\d+)\}", cap.get("unit", ""))))
                if len(pos) > n_needed:
                    problems.append(f"{name}: {len(pos)} positional units given but the binding authorizes one per "
                                    "call; run one unit per call (audit A-12).")
                    continue
                unit = _render_unit(cap.get("unit", ""), pos, flags)
                calls.append(Call(name, unit, _estimate(cap.get("cost"), flags), dry or free, sc.argv))
        if base in INTERPRETERS and "-m" in sc.argv:
            i = sc.argv.index("-m")
            mod = sc.argv[i + 1] if i + 1 < len(sc.argv) else ""
            for name, cap in ((n, ent) for n, c in caps.items() for ent in entries_of(c)):
                if cap.get("cost_class") == "paid" and mod and mod in (cap.get("entry") or {}).get("python_module", []):
                    problems.append(f"`python -m {mod}` is a paid entry point without argument mapping; "
                                    f"use the {name} binding's declared program")
    for text in an.opaque:
        hits = _mentions(text, words | progs, progs)
        if hits:
            problems.append("The command runs code the gate cannot inspect (interpreter -c/-e, eval, trap, alias, xargs, "
                            f"here-document or similar) and it mentions gated entry point(s) {', '.join(hits)}. Invoke "
                            "the entry point directly so its authorization can be checked.")
    if an.parse_error and _mentions(command, words | progs, progs):
        problems.append(f"The command could not be parsed ({an.parse_error}) and mentions a gated entry point.")
    return calls, problems


_LIT = r"""(?:'([^'\\]*)'|"([^"\\]*)")"""
_WRITE_CALLS = [
    re.compile(r"open\(\s*" + _LIT + r"\s*,\s*(?:mode\s*=\s*)?['\"][^'\"]*[wax+]"),
    re.compile(r"Path\(\s*" + _LIT + r"\s*\)\s*\.\s*(?:write_text|write_bytes|unlink|rename|replace|touch|rmdir|symlink_to|hardlink_to)"),
    re.compile(r"(?:os\.(?:remove|unlink|rename|replace|rmdir|link|symlink|truncate)|shutil\.(?:rmtree|move))\(\s*" + _LIT),
    re.compile(r"shutil\.(?:copy|copy2|copyfile|copytree|move)\(\s*[^,]+,\s*" + _LIT),
]
_ASSIGN = re.compile(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(?:Path\()?\s*" + _LIT)
_VAR_WRITE = r"(?:open\(\s*{v}\s*,\s*(?:mode\s*=\s*)?['\"][^'\"]*[wax+]|\b{v}\s*\.\s*(?:write_text|write_bytes|unlink|rename|replace|touch)|(?:os\.(?:remove|unlink|rename|replace)|shutil\.(?:rmtree|move))\(\s*{v}\b|shutil\.(?:copy|copy2|copyfile|copytree|move)\([^,]+,\s*{v}\b)"


def _inline_write_targets(code: str) -> list[str]:
    """Literal paths that inline code writes to (open(..,'w'), Path(..).write_text, os/shutil writers, and simple
    `p = '...'` assignments later written). Paths only mentioned in prose or read are ignored (audit A-17)."""
    out: list[str] = []
    for rx in _WRITE_CALLS:
        for m in rx.finditer(code):
            out.append(m.group(1) if m.group(1) is not None else m.group(2))
    for m in _ASSIGN.finditer(code):
        var, lit = m.group(1), m.group(2) if m.group(2) is not None else m.group(3)
        if re.search(_VAR_WRITE.format(v=re.escape(var)), code):
            out.append(lit)
    return out


PROTECTED_BASENAMES = {"bindings.json", "project.json", "settings.json", "settings.local.json", "install.json"}


def bash_protected_writes(project: Project, command: str, cwd: Path, agent_type: str | None) -> list[str]:
    an = analyze(command)
    hits: list[str] = []
    cur = cwd

    def prot(tok: str) -> str | None:
        if not tok or (tok.startswith("-") and "=" not in tok):
            return None
        tok = tok.split("=", 1)[1] if tok.startswith("--") and "=" in tok else tok
        if tok.startswith("~/"):
            tok = str(Path.home() / tok[2:])
        rel = project.rel(tok, cur)
        if rel is not None and _is_write_protected(project, rel, agent_type):
            return rel
        # unresolvable relative paths into control files (e.g. after `cd .fcc`, audit A-04)
        p = Path(tok)
        if p.name in PROTECTED_BASENAMES and (".fcc" in p.parts or ".claude" in p.parts or rel is None
                                              or cur != cwd):
            return tok
        return None

    for sc in an.commands:
        if not sc.argv:
            continue
        base = Path(sc.argv[0]).name
        args = sc.argv[1:]
        if base == "cd":
            target = next((a for a in args if not a.startswith("-")), str(Path.home()))
            nxt = Path(target) if Path(target).is_absolute() else cur / target
            cur = nxt.resolve() if not is_dynamic(target) else cur
            continue
        for t in sc.redirects_out:
            r = prot(t)
            if r:
                hits.append(f"redirect into protected {r}")
        if base == "git" and not (args and args[0] in GIT_WRITE):
            continue
        destructive = base in DESTRUCTIVE_COMMANDS or (base == "find" and any(
            a == "-delete" or (a in ("-exec", "-execdir", "-ok") and i + 1 < len(args) and Path(args[i + 1]).name in
                               DESTRUCTIVE_COMMANDS) for i, a in enumerate(args)))
        if destructive:
            # deleting or moving a directory destroys the protected files inside it (`rm -rf .fcc/owner`)
            ops = [a for a in args if not a.startswith("-")]
            if base == "find":
                ops = []
                for a in args:
                    if a.startswith("-") or a in ("(", "!"):
                        break
                    ops.append(a)
            for t in ops:
                rel = project.rel(t, cur) if t and not is_dynamic(t) else None
                if rel is not None and _contains_protected(project, rel):
                    hits.append(f"`{base}` removes or moves {rel}, which contains protected files")
        if base in WRITE_COMMANDS and not (base in ("sed", "perl") and not any(a.startswith("-i") for a in args)):
            targets = [a for a in args if not a.startswith("-")]
            if base in ("sed", "perl"):
                has_script_flag = any(a in ("-e", "-f", "--expression", "--file") or a.startswith("--expression=")
                                      for a in args)
                targets = targets if has_script_flag else targets[1:]  # first operand is the script, not a file
            if base in ("cp", "install", "rsync") and len(targets) >= 2:
                targets = targets[-1:]  # destination only (copying FROM a protected file is a read)
            if base == "dd":
                targets = [a[3:] for a in args if a.startswith("of=")]
            # ln: both the link and its target matter (a hard link to a protected file is a write path, audit A-04)
            for t in targets:
                r = prot(t)
                if r:
                    hits.append(f"`{base}` writes protected {r}")
    for text in an.opaque:
        for path in _inline_write_targets(text):
            r = prot(path)
            if r:
                hits.append(f"inline code writes protected {r}")
    return hits


DESTRUCTIVE_COMMANDS = {"rm", "rmdir", "mv", "unlink", "shred"}


def _contains_protected(project: Project, rel: str) -> bool:
    """`rel` is a protected path, or a directory that holds protected paths (its removal destroys them)."""
    rel = rel.strip("/")
    if rel in ("", "."):
        return True
    reviews = project.reviews_dir.relative_to(project.root).as_posix()
    for g in project.protected + [reviews + "/**"]:
        if glob_match(g, rel) or glob_match(g, rel + "/x"):
            return True
        fixed = g.split("*", 1)[0].split("?", 1)[0].rstrip("/")
        if fixed and (fixed == rel or fixed.startswith(rel + "/")):
            return True
    return False


def _is_write_protected(project: Project, rel: str, agent_type: str | None) -> bool:
    if project.is_protected(rel):
        return True
    reviews = project.reviews_dir.relative_to(project.root).as_posix()
    if rel == reviews or rel.startswith(reviews + "/"):
        return True  # review records are written by the capture hook only, never by a tool call
    return False


# --------------------------------------------------------------------------- hook entry

def _deny(reason: str) -> dict[str, Any]:
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                   "permissionDecisionReason": reason}}


def _context(text: str) -> dict[str, Any]:
    return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext": text}}


def log_decision(project: Project, payload: dict[str, Any], d: Decision) -> None:
    try:
        entry = {"at": iso(now_utc()), "gate": d.gate, "allowed": d.allowed, "capability": d.capability,
                 "unit": d.unit, "authority": d.authority, "estimate": d.estimate, "reasons": d.reasons,
                 "stage": d.stage, "session": payload.get("session_id"), "agent_type": payload.get("agent_type"),
                 "tool": payload.get("tool_name"),
                 "input_sha256": sha256_bytes(canonical_json(payload.get("tool_input", {})))}
        project.gate_log.parent.mkdir(parents=True, exist_ok=True)
        with open(project.gate_log, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, sort_keys=True) + "\n")
    except OSError:
        pass


SHELL_TOOLS = {"Bash", "Monitor", "PowerShell"}


def _read_only_shell(command: str) -> bool:
    an = analyze(command)
    progs = {Path(c.argv[0]).name for c in an.commands if c.argv}
    return (bool(progs) and progs <= READ_ONLY_PROGRAMS and not an.opaque and not an.dynamic and not an.stdin_code
            and not any(c.redirects_out for c in an.commands))


def config_status(project: Project, anchor: Path, policy: str, now: _dt.datetime | None = None) -> tuple[str, str]:
    """('approved'|'unapproved'|'changed'|'unknown', detail). The owner approves the exact bytes of the binding and
    project configuration with a signed approval of kind `config` (audit A-04)."""
    if not sign.check_anchor(anchor, policy).ok:
        return "unknown", "trust anchor not usable"
    from .project import CONFIG_FILES
    recs = [r for r in records.load_kind(project.owner_store, "approval", project.id, anchor, now or now_utc())
            if r.data.get("subject", {}).get("kind") == "config"]
    valid = [r for r in recs if r.valid]
    if not valid:
        return "unapproved", "no valid owner approval of kind `config` covers .fcc/bindings.json and .fcc/project.json"
    newest = max(valid, key=lambda r: parse_time(r.data["issued_at"]))
    want = {a["path"]: a["sha256"] for a in newest.data["artifacts"]}
    for f in CONFIG_FILES:
        p = project.root / f
        if f not in want:
            return "changed", f"{newest.id} does not cover {f}"
        if not p.is_file() or sha256_file(p) != want[f]:
            return "changed", f"{f} differs from the version the owner approved in {newest.id}"
    return "approved", newest.id


def credential_hits(project: Project, text: str) -> list[str]:
    """Literal mentions of provider credential locations (`credential_paths` in project.json + defaults) in a
    command or a Read/Grep/Glob path. Early control only: the credential boundary itself is the broker."""
    from .init import DEFAULT_CREDENTIAL_PATHS
    home = str(Path.home())
    pats = list(dict.fromkeys(DEFAULT_CREDENTIAL_PATHS + list(project.data.get("credential_paths", []) or [])))
    hits = []
    for pat in pats:
        base = re.sub(r"/\*\*?$|/\*$", "", str(pat))
        if base.startswith("//"):
            base = base[1:]
        forms = {base}
        if base.startswith("~/"):
            forms |= {home + base[1:], "$HOME" + base[1:], "${HOME}" + base[1:]}
        if any(f and f in text for f in forms):
            hits.append(str(pat))
    return hits


def _fcc_admin_call(command: str) -> str | None:
    """Agent attempts to run installer/uninstaller or human-only owner commands (audit A-05)."""
    for c in analyze(command).commands:
        argv = c.argv
        for i, t in enumerate(argv):
            if t.endswith("fcc.py"):
                rest = argv[i + 1:]
                rest = [x for x in rest if not x.startswith("--anchor")]
                if rest[:1] == ["init"] and Path(argv[0]).name in INTERPRETERS:
                    return "`fcc init` (install, re-install or --uninstall) changes the project's controls"
                if rest[:1] == ["owner"] and len(rest) > 1 and rest[1] in ("setup", "sign"):
                    return f"`fcc owner {rest[1]}` is a human-only command"
    return None


def handle_pretooluse(payload: dict[str, Any], anchor: Path, anchor_policy: str,
                      project_root: Path | None = None, now: _dt.datetime | None = None) -> dict[str, Any] | None:
    tool = payload.get("tool_name", "")
    tin = payload.get("tool_input", {}) or {}
    agent_type = payload.get("agent_type")
    cwd = Path(payload.get("cwd") or os.getcwd())
    root = project_root or find_root(cwd)
    if root is None:
        return None
    is_shell = tool in SHELL_TOOLS or (isinstance(tin, dict) and isinstance(tin.get("command"), str)
                                       and not tool.startswith("mcp__"))
    try:
        project = load(root)
    except ConfigError as e:
        if is_shell and _read_only_shell(str(tin.get("command", ""))):
            return None
        if tool in ("Read", "Glob", "Grep"):
            return None
        return _deny(f"FilmCrewCodex configuration is missing or invalid ({e}); gated work is blocked until the "
                     "owner fixes it (`fcc doctor`).")

    # reviewer isolation (ADR-0008)
    if is_reviewer(agent_type):
        from .review import reviewer_access
        return reviewer_access(project, tool, tin, cwd, payload)

    if tool == "Agent" and str(tin.get("subagent_type", "")).endswith("fcc-reviewer"):
        from .review import check_delegation_prompt
        return check_delegation_prompt(project, tin, payload)

    if tool == "SendMessage":
        from .review import active_reviews
        if active_reviews(project):
            return _deny("FilmCrewCodex: a blind review is in progress; messages to running agents are blocked so no "
                         "author rationale reaches the reviewer. Wait for the review record in reviews/.")
        return None

    if tool == "Read":
        denial = economy.main_image_read_denial(project, tool, tin, payload, cwd)
        if denial:
            return _deny(denial)

    if tool in ("Write", "Edit", "NotebookEdit", "MultiEdit"):
        fp = tin.get("file_path") or tin.get("notebook_path") or ""
        rel = project.rel(fp, cwd)
        if rel is not None and _is_write_protected(project, rel, agent_type):
            return _deny(f"FilmCrewCodex: {rel} is protected (canon, decisions, owner records, review records or "
                         "FilmCrewCodex configuration). Agents never edit these; write a change request under "
                         "changes/ instead (fcc-wf-change-request).")
        return None

    if is_shell or tool.startswith("mcp__"):
        command = str(tin.get("command", "")) if is_shell else ""
        st, detail = config_status(project, anchor, anchor_policy, now)
        if st == "changed" and not (is_shell and _read_only_shell(command)):
            d = Decision("G-CONFIG", False, [f"Binding configuration changed after owner approval: {detail}."],
                         stage="owner (re-approve the configuration or restore it)")
            log_decision(project, payload, d)
            return _deny(d.reason_text() + " Only read-only commands run until then.")

    if is_shell or tool in ("Read", "Grep", "Glob"):
        text = command if is_shell else " ".join(str(tin.get(k, "")) for k in ("file_path", "path", "pattern"))
        hits = credential_hits(project, text)
        if hits:
            return _deny("FilmCrewCodex: provider credentials (" + ", ".join(hits[:3]) + ") are outside the agent's "
                         "reach; paid work goes through the bound capabilities (the instrument holds the keys).")

    if is_shell:
        admin = _fcc_admin_call(command)
        if admin:
            return _deny(f"FilmCrewCodex: {admin}; the owner runs it in a terminal (or with `!` in the session).")
        writes = bash_protected_writes(project, command, cwd, agent_type)
        if writes:
            return _deny("FilmCrewCodex: this command would modify protected files (" + "; ".join(writes[:4]) +
                         "). Protected files change only through the owner or a change request.")
        calls, problems = match_bash(project, command, cwd)
        if problems:
            d = Decision("G-ENTRY", False, problems, stage="use the bound entry point")
            log_decision(project, payload, d)
            return _deny("FilmCrewCodex gate denied: " + " ".join(problems))
        return _run_calls(project, payload, calls, anchor, anchor_policy, now)

    if tool.startswith("mcp__"):
        calls = []
        for f in project.bindings.get("forbidden_mcp_tools", []):
            if re.fullmatch(f["pattern"], tool):
                return _deny(f"FilmCrewCodex: direct use of {tool} is not permitted: {f.get('reason', '')}")
        for name, cap in ((n, ent) for n, c in project.capabilities().items() for ent in entries_of(c)):
            e = cap.get("entry") or {}
            if cap.get("cost_class") == "paid" and tool in e.get("mcp_tool", []):
                dry = bool(tin.get(cap.get("args", {}).get("dry_run_field", "__none__")))
                unit = _render_unit(cap.get("unit", ""), [], {}, tin)
                calls.append(Call(name, unit, _estimate(cap.get("cost"), {}, tin), dry, [tool]))
        return _run_calls(project, payload, calls, anchor, anchor_policy, now)
    return None


def _run_calls(project: Project, payload: dict[str, Any], calls: list[Call], anchor: Path, policy: str,
               now: _dt.datetime | None) -> dict[str, Any] | None:
    notes = []
    for c in calls:
        if c.dry_run:
            notes.append(f"{c.capability} dry run or non-spending mode (no reservation) on {c.unit or '?'}")
            continue
        d = evaluate_operation(project, c.capability, c.unit, c.estimate, anchor, policy, now)
        log_decision(project, payload, d)
        if not d.allowed:
            return _deny(d.reason_text())
        notes.append(d.reason_text())
    if notes:
        return _context(" | ".join(economy.one_line(n, 240) for n in notes[:6]))   # E36: an allowed call adds one short line
    return None
