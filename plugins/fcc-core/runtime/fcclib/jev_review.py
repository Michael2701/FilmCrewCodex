"""Structured preliminary review with Jev (feature `review`) before the independent professional FCC reviewer.

Staged pattern adapted from jev-review (MIT, devagrawal09/jev-review @ 31f8960): screen with batched yes/no questions,
then classify only what screening flagged; read every answer through fixed thresholds (deterministic FCC policy).

Jev never approves anything: a precheck has no PASS verdict. Its output is a list of findings with an escalation
category; `professional_review` is always required for artistic results. What it can do is spare a reviewer run on
an input that is plainly incomplete, contradictory or missing assets (escalation `fix_before_review`), and name the
questions that need professional judgement. Missing referenced files are found by code, not by Jev.

Results go to `.fcc/jev/prechecks/<id>.json` (never under reviews/, never into the review ledger).
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from .jev import Jev, choice, confident, noul, redact, score

TEXT_SUFFIXES = {".md", ".txt", ".json", ".yaml", ".yml", ".csv"}
MAX_DOC_CHARS = 12_000
MAX_STATE_CHARS = 100_000
MAX_REQUIREMENTS = 20
FLAG = 0.7                        # a problem question at ≥ 0.7 is a finding
CLEAR = 0.3                       # ≤ 0.3 is "no sign of the problem"; between = uncertain → professional judgement
REF = re.compile(r"(?<![\w/])((?:[\w.-]+/)+[\w.-]+\.(?:png|jpe?g|mp4|mov|wav|mp3|blend|json|ya?ml|md))\b")
FAILURE_CLASSES = {
    "identity_drift": "a person no longer looks like their reference",
    "geometry_or_scale": "wrong size, position, perspective or set geometry",
    "continuity": "props, costume, light or screen direction disagree with neighbouring shots",
    "performance": "acting, gaze, gesture or timing is wrong",
    "artefact": "visual defects: hands, text, flicker, morphing",
    "prompt_or_spec": "the instructions themselves were wrong or ambiguous",
    "provider_or_technical": "a provider error, timeout or technical format problem",
}
RETRY = {
    "same_inputs_new_seed": "the failure looks random; the same inputs may succeed",
    "fix_spec_then_retry": "the specification or prompt must change first",
    "fix_inputs_then_retry": "a reference, frame or asset must change first",
    "escalate_to_owner": "needs an owner or professional decision before any retry",
    "stop": "no further attempts are justified",
}


def templates(requirements: list[dict[str, str]], failure: str | None) -> dict[str, dict[str, Any]]:
    q: dict[str, dict[str, Any]] = {
        "spec_incomplete": noul("Is `spec` missing information a crew would need to execute it (who, what, where, "
                                "framing, duration, references)?", true="something needed is missing",
                                false="everything needed is stated"),
        "contradiction": noul("Do any two instructions in `spec` or `requirements` contradict each other?",
                              true="at least one contradiction", false="consistent"),
        "canon_conflict": noul("Does `spec` contradict the canon stated in `canon` (identities, facts, rules)?",
                               true="a conflict with canon", false="consistent with canon or no canon given"),
        "continuity_conflict": noul("Does `spec` contradict `continuity` (props, costume, positions, light, screen "
                                    "direction carried from neighbouring shots)?",
                                    true="a continuity conflict", false="consistent or no continuity given"),
        "readiness": score("How ready is `spec` for paid generation?",
                           ["not ready: major gaps", "needs fixes", "minor issues", "ready"]),
        "needs_judgement": noul("Does checking `spec` against `requirements` need professional artistic judgement "
                                "(not just reading)?", true="taste or craft judgement is needed",
                                false="a careful reader can check it"),
    }
    for r in requirements[:MAX_REQUIREMENTS]:
        q[f"req_{r['id']}"] = noul(f"Does `spec` violate requirement {r['id']} in `requirements`?",
                                   true="clearly violated", false="satisfied or not applicable")
    if failure:
        q["failure_class"] = choice("Which class best describes the failure in `failure`?", FAILURE_CLASSES)
        q["retry"] = choice("Which retry strategy fits the failure in `failure`?", RETRY)
    return q


MAX_FILES = 40
NEVER_SEND = re.compile(r"(^|/)(\.fcc/(owner|instrument|ledger|runtime)/|\.fcc/bindings\.json$|\.env|credential|secret|"
                        r"\.ssh/|.*\.(pem|key)$)", re.I)


def _read_texts(paths: list[Path], root: Path) -> dict[str, str]:
    """Text files under the given paths, confined to the project; owner records, credentials and env files never."""
    out: dict[str, str] = {}
    rroot = root.resolve()
    for p in paths:
        p = (root / p) if not p.is_absolute() else p
        rp = p.resolve()
        if not rp.is_relative_to(rroot):
            raise ValueError(f"{p} is outside the project")
        for f in ([rp] if rp.is_file() else sorted(rp.rglob("*"))):
            if not f.is_file() or f.suffix.lower() not in TEXT_SUFFIXES:
                continue
            rf = f.resolve()
            if not rf.is_relative_to(rroot):
                continue
            rel = rf.relative_to(rroot).as_posix()
            if NEVER_SEND.search(rel):
                continue
            if len(out) >= MAX_FILES:
                raise ValueError(f"more than {MAX_FILES} text files under {p}; name the files to check")
            out[rel] = redact(f.read_text(encoding="utf-8", errors="replace"))[:MAX_DOC_CHARS]
    return out


def missing_refs(texts: dict[str, str], bases: list[Path]) -> list[str]:
    """Referenced media/config paths that exist under none of the bases (deterministic, no Jev)."""
    miss = []
    for doc in texts.values():
        for ref in REF.findall(doc):
            if not any((b / ref).exists() for b in bases):
                miss.append(ref)
    return sorted(set(miss))[:50]


def interpret(q: dict[str, dict[str, Any]], ans: dict[str, Any], requirements: list[dict[str, str]],
              missing: list[str], evidence: str) -> dict[str, Any]:
    """Deterministic policy over Jev's answers → findings with escalation categories (never a pass)."""
    findings: list[dict[str, Any]] = []

    def add(fid, decision, p, requirement=None, escalation="professional_review"):
        findings.append({"id": fid, "decision": decision, "probability": p, "requirement": requirement,
                         "evidence": evidence, "escalation": escalation})

    for m in missing:
        add("missing_asset", f"referenced file not found: {m}", 1.0, escalation="fix_before_review")
    for k, label in (("spec_incomplete", "specification incomplete"), ("contradiction", "contradictory instructions"),
                     ("canon_conflict", "canon conflict"), ("continuity_conflict", "continuity conflict")):
        p = round(float(ans[k]["noul"]), 3)
        if p >= FLAG:
            add(k, label, p, escalation="fix_before_review")
        elif p > CLEAR:
            add(k, f"uncertain: {label}", p)
    for r in requirements[:MAX_REQUIREMENTS]:
        p = round(float(ans[f"req_{r['id']}"]["noul"]), 3)
        if p >= FLAG:
            add(f"req_{r['id']}", "requirement likely violated", p, r["id"], "fix_before_review")
        elif p > CLEAR:
            add(f"req_{r['id']}", "requirement uncertain", p, r["id"])
    rd = ans["readiness"]
    readiness = {"score": round(float(rd["score"]), 2), "of": 3, "confidence": rd.get("confidence")}
    judgement = round(float(ans["needs_judgement"]["noul"]), 3)
    out: dict[str, Any] = {"findings": findings, "readiness": readiness, "needs_professional_judgement": judgement,
                           "verdict": None, "professional_review_required": True}
    if "failure_class" in ans:
        out["failure_class"] = ans["failure_class"]["choice"] if confident(ans["failure_class"], 0.6, 0.2) else None
        out["retry_strategy"] = ans["retry"]["choice"] if confident(ans["retry"], 0.6, 0.2) else "escalate_to_owner"
    blocking = [f for f in findings if f["escalation"] == "fix_before_review"]
    out["recommendation"] = ("fix the listed inputs before spending a professional review" if blocking
                             else "send to the professional reviewer")
    return out


def requirements_from(texts: dict[str, str]) -> list[dict[str, str]]:
    """Requirement ids as the project writes them (R-1, REQ-12, CI-14, DD-15 …) with their line as text."""
    reqs, seen = [], set()
    for doc in texts.values():
        for ln in doc.splitlines():
            m = re.match(r"^\s*[-*]?\s*\**((?:R|REQ|CI|DD|TC|TE|CR)-?\d+[a-z]?)\**[:.)\s]", ln)
            if m and m.group(1) not in seen:
                seen.add(m.group(1))
                reqs.append({"id": m.group(1), "text": ln.strip()[:300]})
    return reqs


def precheck(jev: Jev, root: Path, *, spec: list[Path], requirements: list[Path] | None = None,
             canon: list[Path] | None = None, continuity: list[Path] | None = None, failure: str | None = None,
             name: str = "precheck") -> dict[str, Any]:
    spec_t = _read_texts(spec, root)
    req_t = _read_texts(requirements or [], root)
    reqs = requirements_from(req_t) or requirements_from(spec_t)
    state = {"spec": spec_t, "requirements": {r["id"]: r["text"] for r in reqs[:MAX_REQUIREMENTS]} or req_t,
             "canon": _read_texts(canon or [], root), "continuity": _read_texts(continuity or [], root),
             "failure": redact(failure)[:3000] if failure else None}
    if len(json.dumps(state, ensure_ascii=False)) > MAX_STATE_CHARS:
        for k in ("continuity", "canon"):
            state[k] = {n: t[:3000] for n, t in state[k].items()}
    bases = [root] + [p if p.is_dir() else p.parent for p in spec]
    miss = missing_refs({**spec_t, **req_t}, bases)
    q = templates(reqs, failure)
    ans = jev.ask("review", state, q, data_class="production_spec").answers
    res = {"name": name, "inputs": sorted({**spec_t, **req_t}),
           **interpret(q, ans, reqs, miss, evidence=", ".join(sorted(spec_t))[:300])}
    out = root / ".fcc/jev/prechecks" / f"{re.sub(r'[^A-Za-z0-9._-]', '_', name)}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    res["path"] = out.relative_to(root).as_posix()
    return res


def precheck_packet(jev: Jev, root: Path, packet: Path, failure: str | None = None) -> dict[str, Any]:
    """A review packet as the reviewer would get it: artifact/ = spec, requirement/ = requirements (+ canon)."""
    return precheck(jev, root, spec=[packet / "artifact"], requirements=[packet / "requirement"], failure=failure,
                    name=packet.name)
