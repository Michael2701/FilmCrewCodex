"""Jev (TypeSafe AI System One) as a decision provider for FilmCrewCodex: one shared, stdlib-only client.

FCC never holds the TypeSafe key. A Jev request is a capability call: the project's binding of `analysis.external`
names the instrument command (OpenMontage: `bin/om typesafe_jev`), which reads TYPESAFE_API_KEY from the instrument's
own credential store and runs under the instrument's production control (owner authority, budget, retry limit). This
module adds what a decision provider needs on top: modes, a local spending/request cap, a decision cache, response
validation, bounded retries, a data allowlist and a usage ledger.

Jev decides nothing on its own authority: it never approves paid work, artistic results or owner records; callers
read its answers through deterministic FCC policy, and every caller falls back to ordinary FCC behaviour when Jev is
off, refused, over budget or failing.

Configuration (`.fcc/project.json`, owner-controlled; all optional, default OFF):

  "jev": {"mode": "off" | "shadow" | "active",
          "features": {"context": "...", "routing": "...", "review": "...", "visual": "..."},   (each ≤ mode)
          "model": "jev-latest", "unit": "fcc/jev", "timeout_s": 90, "max_retries": 1,
          "max_usd": 0.25, "max_requests": 100,
          "send": ["synthetic", "tool_output", "task_text", "production_spec", "production_images"]}

`send` is the data allowlist: a request carries a data class and is refused locally unless its class is listed
("synthetic" = public or generated test material). Environment `FCC_JEV=off` disables Jev everywhere (it can only
switch Jev off, never on).
"""

from __future__ import annotations

import json
import math
import os
import re
import subprocess
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from .util import canonical_json, iso, now_utc, sha256_bytes, sha256_file

MODES = ("off", "shadow", "active")
FEATURES = ("context", "routing", "review", "visual")
DATA_CLASSES = ("synthetic", "tool_output", "task_text", "production_spec", "production_images")
DEFAULTS: dict[str, Any] = {"mode": "off", "features": {}, "model": "jev-latest", "unit": "fcc/jev", "timeout_s": 90,
                            "max_retries": 1, "max_usd": 0.25, "max_requests": 100, "send": []}
CAPABILITY = "analysis.external"
JEV_DIR = Path(".fcc/jev")
USD_PER_INPUT_TOKEN = 42 / 1e9            # provider price 2026-12-01; the instrument reports the authoritative charge
# Local pre-request estimate, deliberately conservative: 1 token per byte of JSON text, 6,200 tokens per image
# (above the ~6,150 a 1568x1568 frame would cost at 1 token per 400 px).
IMAGE_TOKENS_GUESS = 6_200
RETRYABLE = re.compile(r"(TypeSafe|HTTP|status)\D{0,3}(429|529|50[0-4])\b|Timeout|timed out|ConnectionError", re.I)
QUESTION_TYPES = ("noul", "choice", "score", "box")
SECRET_PATTERNS = [
    re.compile(r"(?i)\b(bearer)\s+[A-Za-z0-9._~+/=-]{12,}"),
    re.compile(r"(?i)\b([A-Z0-9_-]*(?:API[_-]?KEY|SECRET|TOKEN|PASSWORD|PASSWD|ACCESSKEY|SECRETKEY|CREDENTIAL)[A-Z0-9_-]*)"
               r"[\"']?\s*[=:]\s*[\"']?[^\s\"',}]+"),
    re.compile(r"(?i)(--(?:api-?key|token|password|secret))[= ]\S+"),
    re.compile(r"(://)[^/\s:@]+:[^@\s]+@"),
    re.compile(r"\b(sk|pk|rk|xox[abp]|ghp|gho|github_pat|AKIA)[-_A-Za-z0-9]{12,}\b"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----[\s\S]*?-----END [A-Z ]*PRIVATE KEY-----"),
]


class JevError(Exception):
    """Jev could not give an answer (callers fall back to ordinary FCC behaviour)."""


class JevDisabled(JevError):
    pass


class JevBudgetExceeded(JevError):
    pass


class JevRefused(JevError):
    """The instrument's production control refused the call, or the data class is not allowlisted."""


# --------------------------------------------------------------------------- questions

def noul(instructions: Any, true: Any = None, false: Any = None) -> dict[str, Any]:
    q: dict[str, Any] = {"type": "noul", "instructions": instructions}
    if true is not None or false is not None:
        q["criteria"] = {"true": true, "false": false}
    return q


def choice(instructions: Any, options: dict[str, Any]) -> dict[str, Any]:
    if not 1 <= len(options) <= 255:
        raise ValueError("a choice needs 1-255 options")
    return {"type": "choice", "instructions": instructions, "criteria": dict(options)}


def score(instructions: Any, levels: list[Any]) -> dict[str, Any]:
    if not 1 <= len(levels) <= 10:
        raise ValueError("a score needs 1-10 levels (index 0 = lowest)")
    return {"type": "score", "instructions": instructions, "criteria": list(levels)}


def box(instructions: Any) -> dict[str, Any]:
    return {"type": "box", "instructions": instructions}


def redact(text: str) -> str:
    """Strip credential-looking material before anything leaves the machine."""
    for pat in SECRET_PATTERNS:
        text = pat.sub(lambda m: (m.group(1) + " [REDACTED]") if m.groups() else "[REDACTED]", text)
    return text


def _validate_answer(q: dict[str, Any], a: Any) -> str | None:
    """None if the answer fits the question, else why not."""
    if not isinstance(a, dict):
        return "answer is not an object"
    t = q["type"]

    def prob(v: Any) -> bool:
        return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and 0 <= v <= 1

    if t == "noul":
        return None if prob(a.get("noul")) else "noul is not a probability"
    if t == "choice":
        c = a.get("choice")
        return None if isinstance(c, str) and c in (q.get("criteria") or {}) else f"choice {c!r} is not an option"
    if t == "score":
        v, n = a.get("score"), len(q.get("criteria") or [])
        ok = isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v) and 0 <= v <= max(n - 1, 0)
        return None if ok else f"score {v!r} is outside 0..{n - 1}"
    if t == "box":
        b = a.get("box")
        if b is None:
            return None                                    # the model may find nothing
        ok = isinstance(b, dict) and all(prob(b.get(k)) for k in ("top", "bottom", "left", "right"))
        return None if ok else "box edges are not fractions"
    return f"unknown question type {t}"


# --------------------------------------------------------------------------- config

@dataclass
class JevConfig:
    mode: str = "off"
    features: dict[str, str] = field(default_factory=dict)
    model: str = "jev-latest"
    unit: str = "fcc/jev"
    timeout_s: float = 90
    max_retries: int = 1
    max_usd: float = 0.25
    max_requests: int = 100
    send: list[str] = field(default_factory=list)

    @classmethod
    def from_project(cls, data: dict[str, Any] | None) -> "JevConfig":
        raw = {**DEFAULTS, **((data or {}).get("jev") or {})}
        mode = raw["mode"] if raw["mode"] in MODES else "off"
        feats = {f: (v if v in MODES else "off") for f, v in (raw.get("features") or {}).items() if f in FEATURES}
        return cls(mode=mode, features=feats, model=str(raw["model"]), unit=str(raw["unit"]),
                   timeout_s=float(raw["timeout_s"]), max_retries=max(0, min(int(raw["max_retries"]), 3)),
                   max_usd=float(raw["max_usd"]), max_requests=int(raw["max_requests"]),
                   send=[c for c in raw.get("send") or [] if c in DATA_CLASSES])

    def feature_mode(self, feature: str) -> str:
        """Effective mode: the lower of the global mode and the feature's own (a feature not listed follows the global
        mode); FCC_JEV=off forces off."""
        if os.environ.get("FCC_JEV", "").strip().lower() in ("off", "0", "false", "disabled"):
            return "off"
        own = self.features.get(feature, self.mode)
        return MODES[min(MODES.index(self.mode), MODES.index(own))]


# --------------------------------------------------------------------------- transport

Transport = Callable[[dict[str, Any], int], dict[str, Any]]
"""(tool inputs, attempt) -> the instrument's JSON result {success, data, error, cost_usd, production_control}."""


def bound_command(project: Any) -> list[str]:
    """The instrument command bound to analysis.external (program + subcommand), from .fcc/bindings.json."""
    from .gate import entries_of

    cap = project.capabilities().get(CAPABILITY)
    if not isinstance(cap, dict) or cap.get("cost_class") != "paid":
        raise JevRefused(f"{CAPABILITY} is not bound as a paid capability in .fcc/bindings.json")
    for e in entries_of(cap):
        entry = e.get("entry") or {}
        if entry.get("program"):
            return [*entry["program"], *(entry.get("subcommand") or [])]
    raise JevRefused(f"the {CAPABILITY} binding has no program entry")


def instrument_transport(project: Any, unit: str, timeout_s: float) -> Transport:
    """Runs the bound command with a request file inside the project (the instrument hashes project files only)."""
    cmd = bound_command(project)
    root = Path(project.root)

    def run(inputs: dict[str, Any], attempt: int) -> dict[str, Any]:
        rq = root / JEV_DIR / "requests" / f"{sha256_bytes(canonical_json(inputs))[:24]}.json"
        rq.parent.mkdir(parents=True, exist_ok=True)
        rq.write_text(json.dumps(inputs, ensure_ascii=False), encoding="utf-8")
        argv = [*cmd, "--unit", unit, "--inputs", rq.relative_to(root).as_posix(), "--stage", "jev",
                "--attempt", str(attempt)]
        program = argv[0] if os.path.isabs(argv[0]) else str(root / argv[0])
        try:
            p = subprocess.run([program, *argv[1:]], cwd=root, capture_output=True, text=True, timeout=timeout_s + 30)
        except subprocess.TimeoutExpired:
            return {"success": False, "error": "instrument call timed out", "exit": -1}
        except OSError as e:
            return {"success": False, "error": f"instrument not runnable: {e}", "exit": -1, "not_submitted": True}
        try:
            out = json.loads(p.stdout.strip().splitlines()[-1]) if p.stdout.strip() else {}
        except ValueError:
            out = {}
        if not isinstance(out, dict):
            out = {}
        out.setdefault("success", False)
        out["exit"] = p.returncode
        if p.returncode == 3:
            out["refused"] = True
        if not out.get("error") and not out["success"]:
            out["error"] = (p.stderr or p.stdout)[-300:]
        return out

    return run


# --------------------------------------------------------------------------- client

@dataclass
class JevAnswer:
    answers: dict[str, Any]
    cached: bool
    cost_usd: float | None
    input_tokens: int | None
    latency_ms: int
    model: str | None
    request_id: str


class Jev:
    """One decision request = several questions over one state (and optional images)."""

    def __init__(self, project: Any, transport: Transport | None = None, config: JevConfig | None = None,
                 now: Callable[[], float] = time.time):
        self.project = project
        self.root = Path(project.root)
        self.cfg = config or JevConfig.from_project(getattr(project, "data", {}))
        self._transport = transport
        self._now = now

    # ledger ---------------------------------------------------------------
    @property
    def ledger_path(self) -> Path:
        return self.root / JEV_DIR / "usage.jsonl"

    def usage(self) -> dict[str, float]:
        """Settled billable records count their reported cost (else the estimate); a reservation not yet settled
        (a call in flight, or one whose process died) counts its estimate."""
        spent, billable = 0.0, 0
        try:
            lines = self.ledger_path.read_text(encoding="utf-8").splitlines()
        except OSError:
            lines = []
        rows = []
        for ln in lines:
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            if isinstance(r, dict):
                rows.append(r)
        settled = {r.get("settles") for r in rows if r.get("settles")}

        def money(v: Any) -> float | None:
            try:
                f = float(v)
            except (TypeError, ValueError):
                return None
            return f if math.isfinite(f) and f >= 0 else None

        for r in rows:
            if r.get("outcome") == "pending":
                if r.get("reservation") in settled:
                    continue
            elif not r.get("billable"):
                continue
            billable += 1
            c = money(r.get("cost_usd"))
            spent += c if c is not None else (money(r.get("estimate_usd")) or 0.0)
        return {"spent_usd": round(spent, 8), "billable_requests": billable}

    def _reserve(self, est: float, rid: str, attempt: int, feature: str) -> str:
        """Check the caps and append a reservation atomically (parallel hooks cannot all pass the same check)."""
        import fcntl

        self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.ledger_path.with_suffix(".lock"), "a") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            u = self.usage()
            if u["billable_requests"] + 1 > self.cfg.max_requests:
                raise JevBudgetExceeded(f"Jev request cap reached ({self.cfg.max_requests})")
            if u["spent_usd"] + est > self.cfg.max_usd:
                raise JevBudgetExceeded(f"Jev spending cap ${self.cfg.max_usd} would be exceeded "
                                        f"(spent ${u['spent_usd']:.6f}, next ≤ ${est:.6f})")
            res_id = f"{rid}-{attempt}-{os.getpid()}-{time.monotonic_ns()}"
            with open(self.ledger_path, "a", encoding="utf-8") as f:
                f.write(json.dumps({"ts": iso(now_utc()), "outcome": "pending", "reservation": res_id,
                                    "estimate_usd": est, "feature": feature, "request_id": rid, "attempt": attempt},
                                   sort_keys=True) + "\n")
        return res_id

    def _log(self, rec: dict[str, Any]) -> None:
        self.ledger_path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.ledger_path, "a", encoding="utf-8") as f:
            f.write(json.dumps({"ts": iso(now_utc()), **rec}, ensure_ascii=False, sort_keys=True) + "\n")
        try:
            from . import telemetry
            telemetry.emit(self.root, "jev.decision", {}, {k: rec.get(k) for k in (
                "feature", "mode", "outcome", "cached", "latency_ms", "input_tokens", "cost_usd", "questions",
                "images", "request_id", "escalation")})
        except Exception:  # noqa: BLE001 - analytics never decides
            pass

    # request --------------------------------------------------------------
    @staticmethod
    def estimate_usd(state: Any, questions: dict[str, Any], images: int) -> float:
        text = len(canonical_json({"state": state, "questions": questions}))
        return (text + images * IMAGE_TOKENS_GUESS) * USD_PER_INPUT_TOKEN

    def ask(self, feature: str, state: Any, questions: dict[str, dict[str, Any]], *, data_class: str,
            images: dict[str, str | Path] | None = None) -> JevAnswer:
        """Ask; raises JevError (callers fall back). `images` maps the key used in state/questions to a project file."""
        mode = self.cfg.feature_mode(feature)
        if mode == "off":
            raise JevDisabled(f"Jev {feature} is off")
        if data_class not in DATA_CLASSES:
            raise ValueError(f"unknown data class {data_class}")
        if data_class not in self.cfg.send:
            raise JevRefused(f"data class {data_class} is not in the owner's jev.send allowlist")
        for name, q in questions.items():
            if q.get("type") not in QUESTION_TYPES:
                raise ValueError(f"question {name}: unknown type {q.get('type')}")
        imgs: list[dict[str, str]] = []
        hashes = []
        for k, p in (images or {}).items():
            rel = self.project.rel(p)
            if rel is None:
                raise JevRefused(f"image {p} is outside the project")
            imgs.append({"key": k, "path": rel})
            hashes.append((k, sha256_file(self.root / rel)))
        inputs = {"model": self.cfg.model, "state": state, "questions": questions, "images": imgs}
        if not imgs:
            inputs.pop("images")
        key = sha256_bytes(canonical_json({"m": self.cfg.model, "s": state, "q": questions, "i": sorted(hashes)}))
        rid = key[:16]
        cache = self.root / JEV_DIR / "cache" / f"{key}.json"
        t0 = self._now()
        if cache.is_file():
            try:
                hit = json.loads(cache.read_text(encoding="utf-8"))
                ans = JevAnswer(hit["answers"], True, 0.0, None, 0, hit.get("model"), rid)
                self._log({"feature": feature, "mode": mode, "outcome": "cache", "cached": True, "billable": False,
                           "latency_ms": int((self._now() - t0) * 1000), "questions": len(questions),
                           "images": len(imgs), "request_id": rid})
                return ans
            except (OSError, ValueError, KeyError):
                pass
        est = self.estimate_usd(state, questions, len(imgs))
        last_err = "no attempt"
        for attempt in range(1, self.cfg.max_retries + 2):
            res_id = self._reserve(est, rid, attempt, feature)
            inputs["output_path"] = (JEV_DIR / "answers" / f"{rid}-{attempt}.json").as_posix()
            transport = self._transport or instrument_transport(self.project, self.cfg.unit, self.cfg.timeout_s)
            inputs["timeout_seconds"] = self.cfg.timeout_s
            res = transport(inputs, attempt)
            if not isinstance(res, dict):
                res = {"success": False, "error": f"instrument returned {type(res).__name__}"}
            lat = int((self._now() - t0) * 1000)
            data = res.get("data") if isinstance(res.get("data"), dict) else {}
            usage = data.get("usage") if isinstance(data.get("usage"), dict) else {}
            cost = res.get("cost_usd") if isinstance(res.get("cost_usd"), (int, float)) else None
            submitted = not (res.get("refused") or res.get("not_submitted")
                             or data.get("provider_submitted") is False)
            if res.get("success"):
                answers = data.get("answers") if isinstance(data.get("answers"), dict) else {}
                bad = {n: why for n, q in questions.items() if (why := _validate_answer(q, answers.get(n)))}
                rec = {"settles": res_id, "feature": feature, "mode": mode, "cached": False, "billable": True,
                       "estimate_usd": est,
                       "cost_usd": cost, "input_tokens": usage.get("input_tokens"), "latency_ms": lat,
                       "questions": len(questions), "images": len(imgs), "request_id": rid, "attempt": attempt}
                if bad:
                    self._log({**rec, "outcome": "invalid", "error": json.dumps(bad)[:300]})
                    raise JevError(f"Jev answers failed validation: {bad}")
                self._log({**rec, "outcome": "ok"})
                cache.parent.mkdir(parents=True, exist_ok=True)
                cache.write_text(json.dumps({"answers": answers, "model": data.get("model")}, ensure_ascii=False),
                                 encoding="utf-8")
                return JevAnswer(answers, False, cost, usage.get("input_tokens"), lat, data.get("model"), rid)
            last_err = str(res.get("error") or "unknown error")[:300]
            self._log({"settles": res_id, "feature": feature, "mode": mode, "cached": False, "billable": submitted,
                       "estimate_usd": est if submitted else 0, "cost_usd": cost, "latency_ms": lat,
                       "outcome": "refused" if res.get("refused") else "error", "error": last_err,
                       "questions": len(questions), "images": len(imgs), "request_id": rid, "attempt": attempt})
            if res.get("refused"):
                raise JevRefused(f"production control refused the Jev call: {last_err}")
            if not RETRYABLE.search(last_err) or attempt > self.cfg.max_retries:
                break
            time.sleep(min(0.5 * 2 ** (attempt - 1), 5.0))
        raise JevError(f"Jev call failed: {last_err}")


def confident(answer: dict[str, Any], min_conf: float = 0.8, min_margin: float = 0.4) -> bool:
    """A choice answer clear enough to act on (jev-kit's thresholds: confidence ≥ 0.8, margin ≥ 0.4 over the runner-up)."""
    probs = sorted((answer.get("probabilities") or {}).values(), reverse=True)
    conf = answer.get("confidence", probs[0] if probs else 0)
    margin = (probs[0] - probs[1]) if len(probs) > 1 else conf
    return conf >= min_conf and margin >= min_margin
