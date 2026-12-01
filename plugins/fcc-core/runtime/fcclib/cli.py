"""`fcc` command line. Run as `python3 -I .fcc/runtime/fcc.py <command>` inside a project."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

from . import __version__, gate, ledger, owner, records, review, sign, state, telemetry
from .project import ConfigError, find_root, load
from .util import iso, now_utc, sha256_file, write_json

CATALOG = Path(__file__).resolve().parent.parent / "capabilities.json"


def _hook_anchor_args(root: Path | None) -> tuple[str | None, str | None]:
    """Anchor flags as installed in the project's PreToolUse hook (so CLI checks match what the gate enforces)."""
    if root is None:
        return None, None
    try:
        s = json.loads((root / ".claude/settings.json").read_text(encoding="utf-8"))
        for e in s.get("hooks", {}).get("PreToolUse", []):
            for h in e.get("hooks", []):
                a = list(h.get("args", []))
                if any(".fcc/runtime/fcc.py" in x for x in a):
                    pol = a[a.index("--anchor-policy") + 1] if "--anchor-policy" in a else None
                    anc = a[a.index("--anchor") + 1] if "--anchor" in a else None
                    return anc, pol
    except (OSError, ValueError, IndexError):
        pass
    return None, None


def _anchor(args: argparse.Namespace) -> tuple[Path, str]:
    if sign.STRICT_ANCHOR.exists():
        return sign.STRICT_ANCHOR, "strict"  # a root-owned anchor always wins; no downgrade by flag
    anc, pol = getattr(args, "anchor", None), getattr(args, "anchor_policy", None)
    if anc is None and pol is None and getattr(args, "cmd", "") != "hook":
        root = Path(args.project).resolve() if getattr(args, "project", None) else find_root(Path.cwd())
        anc, pol = _hook_anchor_args(root)
    return (Path(anc) if anc else sign.STRICT_ANCHOR), (pol or "strict")


def _project(args: argparse.Namespace):
    root = Path(args.project).resolve() if getattr(args, "project", None) else find_root(Path.cwd())
    if root is None:
        raise SystemExit("not inside a FilmCrewCodex project (no .fcc/); run `fcc init` first")
    return load(root)


def _telemetry_root(root: Path | None, payload: dict) -> Path | None:
    if root is not None:
        return root
    try:
        return find_root(Path(payload.get("cwd") or os.getcwd()))
    except Exception:  # noqa: BLE001
        return None


def cmd_hook(args: argparse.Namespace) -> int:
    raw = sys.stdin.read()
    try:
        payload = json.loads(raw) if raw.strip() else {}
    except ValueError:
        if args.event == "pretooluse":
            print(json.dumps(gate._deny("FilmCrewCodex gate received unreadable hook input; denied (fail closed).")))
        return 0
    if not isinstance(payload, dict) and args.event != "pretooluse":
        return 0                         # lifecycle hooks ignore unreadable input; PreToolUse fails closed in the gate
    anchor, policy = _anchor(args)
    root_env = os.environ.get("CLAUDE_PROJECT_DIR")
    root = Path(root_env) if root_env and (Path(root_env) / ".fcc").is_dir() else None
    if args.event == "pretooluse":
        try:
            out = gate.handle_pretooluse(payload, anchor, policy, project_root=root)
        except Exception as e:  # noqa: BLE001 - fail closed on any internal error
            out = gate._deny(f"FilmCrewCodex gate internal error ({type(e).__name__}: {e}); denied (fail closed).")
        if out:
            print(json.dumps(out))
        sys.stdout.flush()      # the decision is out before telemetry; telemetry can never change or delay it
        telemetry.safe(telemetry.on_pretooluse, _telemetry_root(root, payload) if isinstance(payload, dict) else root, payload, out)
        return 0
    if args.event == "user-prompt":
        telemetry.safe(telemetry.on_prompt, _telemetry_root(root, payload) if isinstance(payload, dict) else root, payload)
        _jev_hook("routing", root, payload)
        return 0
    if args.event == "post-tool-use":
        _jev_hook("context", root, payload)
        return 0
    if args.event == "session-start":
        r = root or find_root(Path(payload.get("cwd") or os.getcwd()))
        if r is None:
            return 0
        try:
            text = state.digest(r, anchor, policy)
        except Exception as e:  # noqa: BLE001
            text = (f"FilmCrewCodex: state digest unavailable ({e}); read the production state (`.fcc/project.json` "
                    "roles.state) before acting.")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "SessionStart", "additionalContext": text}}))
        sys.stdout.flush()
        telemetry.safe(telemetry.on_session_start, r, payload)
        return 0
    if args.event == "subagent-stop":
        r = root or find_root(Path(payload.get("cwd") or os.getcwd()))
        if r is None:
            return 0
        if not gate.is_reviewer(payload.get("agent_type")):
            telemetry.safe(telemetry.on_subagent_stop, r, payload)
            return 0
        out: dict[str, Any] = {}
        try:
            msg = review.capture(load(r), payload)
        except review.CaptureRefused as e:
            # ADR-0039: an unreadable record is refused, never stored as UNKNOWN. The reviewer gets one chance to
            # rewrite its final message in the expected shape (the stop is blocked); the review itself is not redone.
            if not payload.get("stop_hook_active"):
                msg = f"review record refused, the reviewer rewrites it: {e}"
                out = {"decision": "block", "reason": f"FilmCrewCodex refused your review record: {e}"}
            else:
                msg = (f"review record refused again, nothing captured: {e} The packet stays open; delegate it again "
                       "with exactly 'Review packet: <id>'.")
        except Exception as e:  # noqa: BLE001
            msg = f"review capture failed: {e}"
        print(json.dumps({**out, "systemMessage": f"FilmCrewCodex: {msg}"}))
        sys.stdout.flush()
        telemetry.safe(telemetry.on_subagent_stop, r, payload, captured=msg)
        return 0
    return 0


def _jev_hook(feature: str, root: Path | None, payload: Any) -> None:
    """Jev hooks never fail or block a tool call: any problem leaves Claude's input/output as it was."""
    if root is None or not isinstance(payload, dict):
        return
    try:
        p = load(root)
        if not (p.data.get("jev") or {}).get("mode", "off") in ("shadow", "active"):
            return
        if feature == "context":
            from . import jev_context
            out = jev_context.on_posttooluse(root, payload, p)
        else:
            from . import jev_route
            out = jev_route.on_user_prompt(root, payload, p)
        if out:
            print(json.dumps(out, ensure_ascii=False))
    except Exception as e:  # noqa: BLE001
        telemetry.log_error(root, f"jev.{feature}", e)


def cmd_jev(args: argparse.Namespace) -> int:
    from . import jev as J
    root = Path(args.project) if args.project else find_root(Path.cwd())
    if root is None:
        raise ConfigError("not inside an FCC project (.fcc/project.json)")
    p = load(root)
    cfg = J.JevConfig.from_project(p.data)
    client = J.Jev(p, config=cfg)
    if args.action == "status":
        modes = {f: cfg.feature_mode(f) for f in J.FEATURES}
        try:
            bound = " ".join(J.bound_command(p))
        except J.JevError as e:
            bound = f"not bound ({e})"
        print(json.dumps({"mode": cfg.mode, "features": modes, "send": cfg.send, "model": cfg.model, "unit": cfg.unit,
                          "caps": {"max_usd": cfg.max_usd, "max_requests": cfg.max_requests},
                          "usage": client.usage(), "binding": bound}, indent=1))
        return 0
    if args.action == "report":
        from . import jev_report
        print(jev_report.report(root))
        return 0
    if args.action == "squeeze":
        from . import jev_context
        text = Path(args.file).read_text(encoding="utf-8", errors="replace") if args.file else sys.stdin.read()
        mode = cfg.feature_mode("context")
        jv = client if mode == "active" and "tool_output" in cfg.send else None
        out, stats = jev_context.squeeze(root, args.label or "", text, jev=jv, min_chars=args.min_chars)
        jev_context.record(root, stats, "manual", args.label or "")
        print(out)
        return 0
    feature = {"route": "routing", "precheck": "review", "inspect": "visual", "faces": "visual"}[args.action]
    if cfg.feature_mode(feature) == "off":
        print(json.dumps({"feature": feature, "mode": "off", "result": None}))
        return 0
    try:
        if args.action == "route":
            from . import jev_route
            res = jev_route.route(client, args.task or sys.stdin.read())
        elif args.action == "precheck":
            from . import jev_review
            if args.packet:
                pk = (p.packets_dir / args.packet).resolve()
                if not pk.is_relative_to(p.packets_dir.resolve()) or not pk.is_dir():
                    raise ValueError(f"no review packet {args.packet}")
                res = jev_review.precheck_packet(client, root, pk, failure=args.failure)
            else:
                res = jev_review.precheck(client, root, spec=[Path(x) for x in args.spec], failure=args.failure,
                                          requirements=[Path(x) for x in args.requirements or []],
                                          canon=[Path(x) for x in args.canon or []],
                                          continuity=[Path(x) for x in args.continuity or []],
                                          name=args.name or "precheck")
        elif args.action == "faces":
            from . import jev_visual
            media = Path(args.media).resolve()
            refs = {k: Path(v).resolve() for k, v in (r.split("=", 1) for r in args.ref or [])}
            for src in [media, *refs.values()]:
                if p.rel(src) is None:
                    raise ValueError(f"{src} is outside the project")
            work = root / ".fcc/jev/visual" / jev_visual.sha256_file(media)[:16]
            res = [jev_visual.identity(client, media, args.t, n, rp, work) for n, rp in refs.items()]
        else:
            from . import jev_visual
            spec = json.loads(Path(args.spec_json).read_text(encoding="utf-8")) if args.spec_json else {}
            refs = dict(r.split("=", 1) for r in args.ref or [])
            res = jev_visual.inspect(client, root, Path(args.media), spec,
                                     references={k: Path(v) for k, v in refs.items()})
    except Exception as e:  # noqa: BLE001 - any failure: no result, ordinary FCC behaviour continues
        print(json.dumps({"feature": feature, "result": None, "fallback": f"{type(e).__name__}: {e}"[:300]}))
        return 0
    print(json.dumps({"feature": feature, "mode": cfg.feature_mode(feature), "result": res}, ensure_ascii=False,
                     indent=1, default=str))
    return 0


def cmd_check(args: argparse.Namespace) -> int:
    """Dry evaluation of a paid operation (no reservation). Useful before asking for spend."""
    p = _project(args)
    anchor, policy = _anchor(args)
    d = gate.evaluate_operation(p, args.capability, args.unit, args.estimate, anchor, policy, reserve=False)
    print(d.reason_text())
    return 0 if d.allowed else 3


def cmd_lock(args: argparse.Namespace) -> int:
    p = _project(args)
    arts = []
    for a in args.artifacts:
        rel = p.rel(a)
        if rel is None or not (p.root / rel).is_file():
            raise SystemExit(f"{a}: not a file inside the project")
        arts.append({"path": rel, "sha256": sha256_file(p.root / rel)})
    rec = {"schema": "fcc.lock@1", "unit": args.unit, "artifacts": arts, "locked_at": iso(now_utc()),
           "identities": [x for x in (args.identities or "").split(",") if x] if args.identities is not None else None,
           "note": args.note or ""}
    if rec["identities"] is None:
        rec.pop("identities")
    out = p.locks_dir / f"{gate._unit_file(args.unit)}.json"
    if out.exists() and not args.replace:
        raise SystemExit(f"{out.relative_to(p.root)} exists; changing a lock is a new input state — use --replace "
                         "and record the change in state (downstream work must be re-checked)")
    write_json(out, rec)
    print(f"locked {args.unit}: {len(arts)} artifact(s) -> {out.relative_to(p.root)}")
    return 0


def cmd_review(args: argparse.Namespace) -> int:
    p = _project(args)
    if args.action == "packet":
        pairs = [tuple(x) for x in (args.unit_artifact or [])]
        if pairs and args.unit:
            raise SystemExit("use --unit (one unit) or --unit-artifact UNIT PATH (a batch), not both")
        anchor, policy = _anchor(args)
        dest = review.build_packet(p, args.id, args.unit, args.artifact, args.requirement or [],
                                   [d.strip() for d in (args.dimensions or "").split(",") if d.strip()], args.kind,
                                   unit_artifacts=pairs or None,
                                   approved_hashes=review.owner_approved_hashes(p, anchor, policy))
        same = [f["path"] for f in json.loads((dest / "MANIFEST.json").read_text(encoding="utf-8"))["files"]
                if f.get("unchanged")]
        print(f"packet {args.id} at {dest.relative_to(p.root)}; delegate with exactly: 'Review packet: {args.id}'"
              + (f"\n{len(same)} approved, unchanged file(s) marked not re-judged (consistency only): "
                 + ", ".join(same) if same else ""))
        return 0
    if args.action == "verify":
        probs = review.verify_reviews(p)
        print("\n".join(probs) or "all captured review records match the review ledger")
        return 1 if probs else 0
    return 2


def cmd_attempt(args: argparse.Namespace) -> int:
    """Record the outcome of one paid attempt (ADR-0035): pick, or reject with its failure class and what was seen.
    The inputs are the unit's current lock (their hashes now)."""
    from . import attempts
    p = _project(args)
    caps = json.loads(CATALOG.read_text(encoding="utf-8"))["capabilities"]
    if args.operation not in caps:
        raise SystemExit(f"unknown operation {args.operation!r}: use the capability name the gate checks "
                         f"(fcc capabilities), e.g. {next(iter(caps))}")
    try:
        e = attempts.record(p, args.unit, args.operation, args.verdict, args.failure_class, args.observed or "",
                            attempts.lock_hashes(p, args.unit), args.take)
    except ValueError as exc:
        raise SystemExit(str(exc))
    hist, _ = attempts.history(p, args.unit, args.operation)
    rep = attempts.repeated_class(hist)
    print(f"recorded {e['verdict']}" + (f" {e['failure_class']}" if e["failure_class"] else "") + f" for {args.unit}"
          + (f"; {rep} twice in a row: the next paid attempt needs an inputs review that ADDRESSES {rep} (G-REPEAT)"
             if rep else ""))
    return 0


def cmd_state(args: argparse.Namespace) -> int:
    p = _project(args)
    anchor, policy = _anchor(args)
    if args.action == "digest":
        print(state.digest(p.root, anchor, policy))
        return 0
    files = state.state_files(p)
    if not files:
        print(f"no production state file ({p.role('state', 'state/production.yaml')})")
        return 1
    rc = 0
    for scope, sp in files:
        probs = state.validate(state.load_yaml(sp), state.director_role(p.data))
        print("\n".join(f"{sp.relative_to(p.root)}: {x}" for x in probs) or f"{sp.relative_to(p.root)} valid")
        rc |= 1 if probs else 0
    return rc


def cmd_ledger(args: argparse.Namespace) -> int:
    p = _project(args)
    rc = 0
    for f in sorted(p.ledger_dir.glob("*.jsonl")):
        st = ledger.read(f)
        print(f"{f.name}: {len(st.entries)} entries, reserved {st.reserved:g}, chain {'OK' if st.ok else 'BROKEN: ' + st.problem}")
        rc |= 0 if st.ok else 1
    return rc


def cmd_records(args: argparse.Namespace) -> int:
    p = _project(args)
    anchor, policy = _anchor(args)
    a = sign.check_anchor(anchor, policy)
    print(f"trust anchor {anchor} ({policy}): {'OK' if a.ok else 'REJECTED'} — {a.reason}")
    if not a.ok:
        return 1
    st = records.load_store(p.owner_store, p.id, anchor, now_utc())
    for r in st.approvals + st.delegations + st.revocations + st.consents:
        flag = "VALID" if r.valid and r.id not in st.revoked_ids else ("REVOKED" if r.id in st.revoked_ids else "INVALID")
        print(f"{r.kind:10} {r.id:28} {flag} {'; '.join(r.problems)}")
    return 0


def cmd_owner(args: argparse.Namespace) -> int:
    if args.action == "setup":
        print(owner.setup(Path(args.key) if args.key else owner.DEFAULT_KEY, args.principal))
        return 0
    p = _project(args)
    if args.action == "sign":
        dest = owner.sign_draft(p, Path(args.draft), Path(args.key) if args.key else owner.DEFAULT_KEY)
        print(f"signed: {dest.relative_to(p.root)}")
        return 0
    if args.action == "draft-approval":
        out = owner.draft_approval(p, args.unit, args.kind, args.artifact, args.statement, args.authorize or [],
                                   [x for x in args.identities.split(",") if x] if args.identities is not None else None,
                                   args.principal, args.days,
                                   unit_artifacts=[tuple(x) for x in args.unit_artifact or []] or None)
    elif args.action == "draft-delegation":
        out = owner.draft_delegation(p, args.units or [], args.operations or [],
                                     _budgets(args.budget, args.budget_unit), _retry_limit(args.retry_limit),
                                     args.reference_lock, args.days, args.statement, args.principal,
                                     args.constraint or [], args.reserved or [], args.require_review,
                                     args.completion or "")
    elif args.action == "draft-revocation":
        out = owner.draft_revocation(p, args.revokes, args.statement, args.principal)
    elif args.action == "draft-consent":
        out = owner.draft_consent(p, args.identity, args.person, args.uses, args.days, args.statement,
                                  args.principal, args.evidence or "")
    else:
        return 2
    print(f"draft written: {out.relative_to(p.root)} — the owner signs it in a terminal with:\n"
          f"  python3 -I .fcc/runtime/fcc.py owner sign {out.relative_to(p.root)}")
    return 0


def _budgets(raw: list[list[str]] | None, default_unit: str) -> list[dict[str, Any]]:
    """`--budget LIMIT [UNIT [OPERATION ...]]`, repeatable (ADR-0039); `--budget N --budget-unit U` still works."""
    out = []
    for item in raw or []:
        try:
            lim = float(item[0])
        except ValueError:
            raise ValueError(f"--budget {' '.join(item)}: the first value is the limit (a number), then the unit, "
                             "then optional operations") from None
        out.append({"limit": int(lim) if lim.is_integer() else lim, "unit": item[1] if len(item) > 1 else default_unit,
                    "operations": item[2:] or None})
    return out


def _retry_limit(raw: list[str] | None) -> int:
    """One retry limit per unit and operation. A per-operation limit (`OP=N`) is not expressible in a delegation record
    (fcc.delegation@1 and the instrument's contract carry one integer); per-capability caps belong in the owner-approved
    bindings (`capabilities.<name>.retry_limit`), which both gates apply as the lower bound."""
    vals = raw or ["2"]
    if len(vals) > 1 or "=" in vals[0]:
        raise ValueError("--retry-limit takes one number (attempts per unit and operation). A per-operation limit "
                         "goes into the owner-approved bindings as capabilities.<operation>.retry_limit; the gates use "
                         "the lower of the two")
    try:
        n = int(vals[0])
    except ValueError:
        raise ValueError(f"--retry-limit {vals[0]}: a whole number >= 1") from None
    return n


def cmd_init(args: argparse.Namespace) -> int:
    from . import init as _init
    root = Path(args.target).resolve()
    if args.uninstall:
        for line in _init.uninstall(root):
            print(line)
        return 0
    for line in _init.init(root, args.project_id or root.name.lower(), args.anchor_policy,
                           Path(args.anchor) if args.anchor else None, args.deny or [], args.sandbox,
                           Path(args.project_json) if args.project_json else None,
                           Path(args.bindings) if args.bindings else None):
        print(line)
    return 0


def cmd_capabilities(args: argparse.Namespace) -> int:
    p = _project(args)
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))["capabilities"]
    bound = p.capabilities()
    rc = 0
    for name, cap in bound.items():
        if name not in cat:
            print(f"UNKNOWN  {name}: not in the FilmCrewCodex capability catalog")
            rc = 1
        elif cap.get("cost_class") == "paid" and not set(cap.get("requires", [])) >= {"authorization", "budget"}:
            print(f"WEAK     {name}: paid binding must require at least authorization and budget")
            rc = 1
        else:
            print(f"BOUND    {name}: {cap.get('cost_class')} via {cap.get('entry') or cap.get('run', '?')}"
                  + (f" (guards provided by the tool: {', '.join(cap['guards_provided'])})" if cap.get("guards_provided") else ""))
    needed = set(args.need.split(",")) if args.need else set(cat)
    missing = sorted(n for n in needed if n not in bound)
    if missing:
        print("MISSING  " + ", ".join(missing) + "\n  -> workflows that need these will report a missing capability and "
              "fall back to a manual or recorded step (plugin docs/INTEGRATION.md §6).")
    return rc


def cmd_doctor(args: argparse.Namespace) -> int:
    """Readiness diagnostic (fcclib.readiness): blockers vs recommendations, incl. the instrument's own checks."""
    from . import readiness

    try:
        p = _project(args)
    except (SystemExit, ConfigError) as e:
        print(f"project: {e}")
        return 1
    anchor, policy = _anchor(args)
    rows = readiness.diagnose(p, anchor, policy)
    if getattr(args, "json", False):
        print(json.dumps(rows, indent=2))
    else:
        print(f"FilmCrewCodex runtime {__version__} — project {p.id} at {p.root}")
        print(readiness.render(rows))
    return 1 if any(r["severity"] == "BLOCKER" for r in rows) else 0


def cmd_validate(args: argparse.Namespace) -> int:
    from . import schema as _schema
    sp = Path(args.schema)
    if not sp.exists():
        sp = Path(__file__).resolve().parent.parent / "schemas" / f"{args.schema}.schema.json"
    sch = json.loads(sp.read_text(encoding="utf-8"))
    fp = Path(args.file)
    if fp.suffix in (".yaml", ".yml"):
        data = state.load_yaml(fp)
    else:
        data = json.loads(fp.read_text(encoding="utf-8"))
    errs = _schema.validate(data, sch)
    print("\n".join(errs) or f"{fp}: valid against {sp.name}")
    return 1 if errs else 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="fcc", description="FilmCrewCodex production controls")
    ap.add_argument("--version", action="version", version=__version__)
    sub = ap.add_subparsers(dest="cmd", required=True)

    def common(sp: argparse.ArgumentParser) -> None:
        sp.add_argument("--project")
        sp.add_argument("--anchor")
        sp.add_argument("--anchor-policy", choices=["strict", "user"])

    h = sub.add_parser("hook"); h.add_argument("event", choices=["pretooluse", "session-start", "subagent-stop", "user-prompt",
                                                       "post-tool-use"]); common(h)
    h.set_defaults(fn=cmd_hook)
    c = sub.add_parser("check"); c.add_argument("capability"); c.add_argument("unit")
    c.add_argument("--estimate", type=float); common(c); c.set_defaults(fn=cmd_check)
    lk = sub.add_parser("lock"); lk.add_argument("unit"); lk.add_argument("artifacts", nargs="+")
    lk.add_argument("--identities"); lk.add_argument("--note"); lk.add_argument("--replace", action="store_true")
    common(lk); lk.set_defaults(fn=cmd_lock)
    rv = sub.add_parser("review"); rv.add_argument("action", choices=["packet", "verify"])
    rv.add_argument("--id"); rv.add_argument("--unit", default=""); rv.add_argument("--kind", default="plan")
    rv.add_argument("--artifact", action="extend", nargs="+", default=[])
    rv.add_argument("--requirement", action="extend", nargs="+")
    rv.add_argument("--unit-artifact", nargs=2, action="append", metavar=("UNIT", "PATH"),
                    help="a batch packet: every artifact with its unit (ADR-0035)")
    rv.add_argument("--dimensions"); common(rv); rv.set_defaults(fn=cmd_review)
    at = sub.add_parser("attempt", help="record a paid attempt's outcome (ADR-0035)")
    at.add_argument("unit"); at.add_argument("--operation", required=True)
    at.add_argument("--verdict", required=True, choices=["pick", "reject"])
    at.add_argument("--failure-class"); at.add_argument("--observed"); at.add_argument("--take")
    common(at); at.set_defaults(fn=cmd_attempt)
    s = sub.add_parser("state"); s.add_argument("action", choices=["digest", "validate"]); common(s); s.set_defaults(fn=cmd_state)
    lg = sub.add_parser("ledger"); common(lg); lg.set_defaults(fn=cmd_ledger)
    rc = sub.add_parser("records"); common(rc); rc.set_defaults(fn=cmd_records)
    cp = sub.add_parser("capabilities"); cp.add_argument("--need"); common(cp); cp.set_defaults(fn=cmd_capabilities)
    va = sub.add_parser("validate"); va.add_argument("schema"); va.add_argument("file"); va.set_defaults(fn=cmd_validate)
    dr = sub.add_parser("doctor"); common(dr); dr.add_argument("--json", action="store_true"); dr.set_defaults(fn=cmd_doctor)
    it = sub.add_parser("init"); it.add_argument("target"); it.add_argument("--project-id")
    it.add_argument("--anchor-policy", default="strict", choices=["strict", "user"]); it.add_argument("--anchor")
    it.add_argument("--deny", action="append"); it.add_argument("--sandbox", action="store_true")
    it.add_argument("--uninstall", action="store_true"); it.add_argument("--project-json"); it.add_argument("--bindings")
    it.set_defaults(fn=cmd_init)
    ow = sub.add_parser("owner"); ow.add_argument("action", choices=["setup", "sign", "draft-approval", "draft-delegation",
                                                                    "draft-revocation", "draft-consent"])
    common(ow)
    ow.add_argument("draft", nargs="?"); ow.add_argument("--key"); ow.add_argument("--principal", default="owner")
    ow.add_argument("--unit"); ow.add_argument("--kind", default="reference_frame"); ow.add_argument("--artifact", action="append", default=[])
    ow.add_argument("--unit-artifact", action="append", nargs=2, metavar=("UNIT", "PATH"),
                    help="repeatable; without --unit: one approval covering several units (ADR-0031)")
    ow.add_argument("--authorize", action="append"); ow.add_argument("--identities"); ow.add_argument("--statement", default="")
    ow.add_argument("--days", type=int); ow.add_argument("--units", nargs="*"); ow.add_argument("--operations", nargs="*")
    ow.add_argument("--budget", action="append", nargs="+", metavar="LIMIT [UNIT [OPERATION ...]]",
                    help="repeatable: one budget per resource unit, optionally for named operations (ADR-0039)")
    ow.add_argument("--budget-unit", default="credits", help="unit of a --budget given without one")
    ow.add_argument("--retry-limit", action="append"); ow.add_argument("--reference-lock", default="owner", choices=["owner", "delegated"])
    ow.add_argument("--constraint", action="append"); ow.add_argument("--reserved", action="append")
    ow.add_argument("--require-review", action="store_true"); ow.add_argument("--completion")
    ow.add_argument("--revokes", nargs="*"); ow.add_argument("--identity"); ow.add_argument("--person")
    ow.add_argument("--uses", nargs="*"); ow.add_argument("--evidence")
    ow.set_defaults(fn=cmd_owner)
    jv = sub.add_parser("jev", help="Jev decision provider: status, report, squeeze, route, precheck, inspect")
    jv.add_argument("action", choices=["status", "report", "squeeze", "route", "precheck", "inspect", "faces"])
    common(jv); jv.add_argument("--file"); jv.add_argument("--label")
    jv.add_argument("--min-chars", type=int, default=4_000); jv.add_argument("--task")
    jv.add_argument("--packet"); jv.add_argument("--spec", nargs="*", default=[]); jv.add_argument("--requirements", nargs="*")
    jv.add_argument("--canon", nargs="*"); jv.add_argument("--continuity", nargs="*"); jv.add_argument("--failure")
    jv.add_argument("--name"); jv.add_argument("--media"); jv.add_argument("--spec-json")
    jv.add_argument("--ref", action="append", metavar="NAME=PATH"); jv.add_argument("--t", type=float)
    jv.set_defaults(fn=cmd_jev)
    return ap


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return int(args.fn(args) or 0)
    except (ValueError, PermissionError, ConfigError, RuntimeError) as e:
        print(f"fcc: {e}", file=sys.stderr)
        return 2
