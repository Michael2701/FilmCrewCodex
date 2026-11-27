#!/usr/bin/env python3
"""Check provenance coverage and consent coverage (fcc-provenance-consent).

Usage:
  python3 -I check_provenance.py --provenance DIR|FILE --consent DIR|FILE [--assets ACCEPTED.json]
         [--owner-consent DIR] [--revocations DIR] [--territories T,T] [--languages L,L] [--media M,M]
         [--date YYYY-MM-DD] [--json]

Inputs (read-only):
  --provenance   fcc.provenance_record@1 records: a directory (*.json, *.jsonl, *.yaml, *.yml) or one file
  --consent      fcc.consent_request@1 documents (same forms) — the full consent scope per identity
  --assets       accepted assets to cover: JSON list of {id|asset_id, sha256} (or {"assets": [...]}); default: every
                 provenance record whose status is 'accepted'
  --owner-consent  the owner store's consent directory (e.g. .fcc/owner/consent) — structure and validity window only
  --revocations    the owner store's revocations directory — ids revoked by any revocation record found there
  --territories / --languages / --media   planned release scope (PVC-D5); --date = release/evaluation date (default today)
YAML needs PyYAML; JSON never does.

Checks (finding ids):
  PVC-D1 every accepted asset has a provenance record (match by asset id or sha256)
  PVC-D2 record completeness: inputs with sha256 + relationship, operation capability + tool, created date, identities
         declared, at least one human contribution on accepted records
  PVC-D3 accepted records name accepted_by owner|director and a record id (agent picks are 'selected')
  PVC-D4 every identity (record identities and inputs' real_person) has a consent request with status 'signed', a
         runtime_record id, the record's capability in uses, the record date inside valid_from..valid_until, not revoked
  PVC-D5 planned release territories / languages / media and the release date are inside each identity's scope
  PVC-D6 the runtime consent record exists in --owner-consent with matching identity and capability, inside its
         validity window and not revoked (signatures are NOT verified here: run `python3 -I .fcc/runtime/fcc.py records`)
  PVC-D7 every input has a known licence status (unknown -> rights question to legal)

Exit: 0 = no findings, 1 = findings, 2 = usage or input error.

What a pass does not prove: that signatures verify (run `python3 -I .fcc/runtime/fcc.py records`); that the declared identities are complete or
true; that the signed release behind evidence_ref exists or is legally sufficient; purpose, alteration-type, training and
special-case terms (judgement, PVC-J1); that outputs resemble no undeclared person; that a C2PA manifest is embedded or
valid (use a C2PA validator); the law of any territory. This script is not legal advice.
"""

from __future__ import annotations

import datetime as _dt
import importlib
import json
import sys
from pathlib import Path
from typing import Any

NOT_PROVEN = [
    "signatures of owner records (run `python3 -I .fcc/runtime/fcc.py records`)",
    "completeness or truth of declared identities",
    "existence or legal sufficiency of the release behind evidence_ref",
    "purpose, alteration-type, training and special-case terms (PVC-J1, judgement)",
    "absence of resemblance to undeclared people; C2PA manifest validity; territory law (not legal advice)",
]
REL = {"parentOf", "componentOf", "inputTo"}


class UsageError(Exception):
    pass


def _yaml(text: str, path: Path) -> Any:
    try:
        yaml = importlib.import_module("yaml")
    except ImportError as e:
        raise UsageError(f"{path}: YAML input needs PyYAML; convert to JSON or install pyyaml") from e
    return list(yaml.safe_load_all(text))


def _load_file(p: Path) -> list[Any]:
    text = p.read_text(encoding="utf-8")
    suf = p.suffix.lower()
    try:
        if suf == ".jsonl":
            return [json.loads(x) for x in text.splitlines() if x.strip()]
        if suf == ".json":
            d = json.loads(text)
            return d if isinstance(d, list) else [d]
        if suf in (".yaml", ".yml"):
            out = []
            for d in _yaml(text, p):
                out.extend(d if isinstance(d, list) else [d])
            return [d for d in out if d is not None]
    except ValueError as e:
        raise UsageError(f"{p}: cannot parse ({e})") from e
    raise UsageError(f"{p}: unsupported file type")


def load_any(path: str | None) -> list[Any]:
    if not path:
        return []
    p = Path(path)
    if p.is_dir():
        out: list[Any] = []
        for f in sorted(p.iterdir()):
            if f.is_file() and f.suffix.lower() in (".json", ".jsonl", ".yaml", ".yml"):
                out.extend(_load_file(f))
        return out
    if p.is_file():
        return _load_file(p)
    raise UsageError(f"{path} not found")


def _date(v: Any) -> _dt.date | None:
    if isinstance(v, _dt.datetime):
        return v.date()
    if isinstance(v, _dt.date):
        return v
    if isinstance(v, str) and len(v) >= 10:
        try:
            return _dt.date.fromisoformat(v[:10])
        except ValueError:
            return None
    return None


def _lang_ok(want: str, have: list[str]) -> bool:
    w = want.lower()
    for h in (x.lower() for x in have):
        if h == "*" or h == w or w.startswith(h + "-"):
            return True
    return False


def _in(want: str, have: list[str], wildcard: tuple[str, ...]) -> bool:
    hl = [x.lower() for x in have]
    return want.lower() in hl or any(w in hl for w in wildcard)


def check(provenance: list[Any], consent: list[Any], assets: list[Any] | None = None,
          owner_consent: list[Any] | None = None, revoked: set[str] | None = None,
          territories: list[str] | None = None, languages: list[str] | None = None, media: list[str] | None = None,
          today: _dt.date | None = None) -> dict[str, Any]:
    today = today or _dt.date.today()
    revoked = revoked or set()
    F: list[str] = []
    notes: list[str] = []
    recs = [r for r in provenance if isinstance(r, dict) and r.get("schema") == "fcc.provenance_record@1"]
    skipped = len(provenance) - len(recs)
    if skipped:
        notes.append(f"NOTE | provenance input | {skipped} item(s) are not fcc.provenance_record@1 | PVC-D2 | "
                     "fix=convert or remove")
    reqs: dict[str, list[dict[str, Any]]] = {}
    for c in consent:
        if isinstance(c, dict) and c.get("schema") == "fcc.consent_request@1" and c.get("identity"):
            reqs.setdefault(str(c["identity"]), []).append(c)
    owner = {str(o.get("id")): o for o in (owner_consent or []) if isinstance(o, dict) and o.get("type") == "consent"}

    # PVC-D1 coverage of accepted assets
    by_id = {str((r.get("asset") or {}).get("id")): r for r in recs}
    by_hash = {str((r.get("asset") or {}).get("sha256")): r for r in recs}
    if assets is None:
        targets = [{"id": (r.get("asset") or {}).get("id"), "sha256": (r.get("asset") or {}).get("sha256")}
                   for r in recs if r.get("status") == "accepted"]
    else:
        targets = [{"id": a.get("id", a.get("asset_id")), "sha256": a.get("sha256")} for a in assets if isinstance(a, dict)]
        for a in targets:
            if str(a["id"]) not in by_id and str(a["sha256"]) not in by_hash:
                F.append(f"F1 | asset {a['id']} | accepted, no provenance record (id or sha256) | PVC-D1 every accepted "
                         "asset has a provenance record | fix=capture from the job ledger and spec; mark "
                         "reconstructed_fields")
            elif str(a["id"]) in by_id and a.get("sha256") and \
                    str((by_id[str(a['id'])].get('asset') or {}).get('sha256')) != str(a["sha256"]):
                F.append(f"F1 | asset {a['id']} | sha256 differs from its provenance record | PVC-D1 record binds the "
                         "exact file | fix=record the delivered version or deliver the recorded one")

    for r in recs:
        rid = r.get("record_id", "?")
        op = r.get("operation") or {}
        cap = op.get("capability")
        created = _date(r.get("created"))
        accepted = r.get("status") == "accepted"
        # PVC-D2 completeness
        miss = []
        if not cap:
            miss.append("operation.capability")
        if not op.get("tool"):
            miss.append("operation.tool")
        if created is None:
            miss.append("created date")
        if not isinstance(r.get("identities"), list):
            miss.append("identities (use [] to declare none)")
        inputs = r.get("inputs") if isinstance(r.get("inputs"), list) else []
        if not isinstance(r.get("inputs"), list):
            miss.append("inputs")
        for n, i in enumerate(inputs):
            sha = str(i.get("sha256", "")) if isinstance(i, dict) else ""
            if not (len(sha) == 64 and all(ch in "0123456789abcdef" for ch in sha)):
                miss.append(f"inputs[{n}].sha256")
            if not isinstance(i, dict) or i.get("relationship") not in REL:
                miss.append(f"inputs[{n}].relationship")
        if accepted and not r.get("human_contributions"):
            miss.append("human_contributions (accepted asset)")
        if miss:
            F.append(f"F1 | {rid} | missing {', '.join(miss)} | PVC-D2 provenance record completeness | "
                     "fix=fill from the job ledger, spec and the responsible humans; never invent contributions")
        # PVC-D3 acceptance provenance
        acc = r.get("acceptance") or {}
        if accepted and (acc.get("accepted_by") not in ("owner", "director") or not acc.get("record")):
            F.append(f"F1 | {rid} | status accepted, accepted_by={acc.get('accepted_by')!r}, record={acc.get('record')!r} "
                     "| PVC-D3 only owner/director acceptance with a record id (RQ-21) | fix=status selected until "
                     "the owner/director record exists")
        if not accepted and acc.get("accepted_by") in ("owner", "director") and r.get("status") in ("selected", "draft"):
            notes.append(f"NOTE | {rid} | acceptance recorded but status {r.get('status')} | PVC-D3 | fix=align status")
        # PVC-D7 licences
        for n, i in enumerate(inputs):
            if isinstance(i, dict) and i.get("licence") in (None, "unknown"):
                F.append(f"F1 | {rid} inputs[{n}] {i.get('role', '?')} | licence {i.get('licence')!r} | PVC-D7 every "
                         "input has a known licence status | fix=rights question to legal (rights-question.md); "
                         "hold the unit")
        # PVC-D4/5/6 identities
        idents = list(r.get("identities") or []) if isinstance(r.get("identities"), list) else []
        for i in inputs:
            rp = i.get("real_person") if isinstance(i, dict) else None
            if rp and rp not in idents:
                F.append(f"F1 | {rid} | input carries {rp} but identities={idents} | PVC-D4 identities declared from "
                         "an input inventory | fix=declare the identity in the record and the lock (fcc lock "
                         "--identities)")
                idents.append(rp)
        for ident in idents:
            cands = reqs.get(str(ident), [])
            if not cands:
                F.append(f"F1 | {rid} {ident} | no consent request for this identity | PVC-D4 consent coverage | "
                         "fix=draft consent_request.yaml + fcc owner draft-consent; block the unit (reserved)")
                continue
            ok, why = None, []
            for c in cands:
                problems = []
                if c.get("status") != "signed" or not c.get("runtime_record"):
                    problems.append(f"{c.get('request_id')} status {c.get('status')!r}, runtime_record "
                                    f"{c.get('runtime_record')!r}")
                if c.get("status") == "revoked" or (c.get("revocation") or {}).get("revoked_on") or \
                        (c.get("runtime_record") and str(c["runtime_record"]) in revoked):
                    problems.append(f"{c.get('request_id')} revoked")
                if cap and cap not in (c.get("uses") or []):
                    problems.append(f"{c.get('request_id')} uses lack {cap}")
                vf, vu = _date(c.get("valid_from")), _date(c.get("valid_until"))
                if created and (vf is None or vu is None or not (vf <= created <= vu)):
                    problems.append(f"{c.get('request_id')} validity {c.get('valid_from')}..{c.get('valid_until')} "
                                    f"excludes {created}")
                if problems:
                    why.extend(problems)
                else:
                    ok = c
                    break
            if ok is None:
                F.append(f"F1 | {rid} {ident} | {'; '.join(why)} | PVC-D4 consent covers identity × capability × "
                         "date | fix=block the use; consent request amendment via owner/legal")
                continue
            # PVC-D5 release scope
            scope_bad = []
            for t in territories or []:
                if not _in(t, ok.get("territories") or [], ("worldwide", "*")):
                    scope_bad.append(f"territory {t} not in {ok.get('territories')}")
            for lang in languages or []:
                if not _lang_ok(lang, ok.get("languages") or []):
                    scope_bad.append(f"language {lang} not in {ok.get('languages')}")
            for m in media or []:
                if not _in(m, ok.get("media") or [], ("*",)):
                    scope_bad.append(f"media {m} not in {ok.get('media')}")
            vu = _date(ok.get("valid_until"))
            if (territories or languages or media) and vu and today > vu:
                scope_bad.append(f"release date {today} after valid_until {vu}")
            if scope_bad:
                F.append(f"F1 | {rid} {ident} | {'; '.join(scope_bad)} | PVC-D5 release inside consent scope "
                         f"({ok.get('request_id')}) | fix=consent amendment via owner/legal or change the release plan")
            # PVC-D6 runtime record
            if owner_consent is not None:
                rr = str(ok.get("runtime_record"))
                o = owner.get(rr)
                bad = []
                if o is None:
                    bad.append(f"runtime record {rr} not found in the owner store")
                else:
                    if o.get("identity") != ident:
                        bad.append(f"{rr} identity {o.get('identity')!r}")
                    if cap and cap not in (o.get("uses") or []):
                        bad.append(f"{rr} uses lack {cap}")
                    exp = _date(o.get("expires_at"))
                    if exp and today >= exp:
                        bad.append(f"{rr} expired {exp}")
                    if rr in revoked:
                        bad.append(f"{rr} revoked")
                if bad:
                    F.append(f"F1 | {rid} {ident} | {'; '.join(bad)} | PVC-D6 signed runtime consent record matches "
                             "the request | fix=owner signs a matching record (agent drafts only)")
    if owner_consent is not None:
        notes.append("NOTE | owner consent records | structure and dates read; signatures not verified | PVC-D6 | "
                     "fix=run `python3 -I .fcc/runtime/fcc.py records`")
    return {"schema": "fcc.provenance_check@1", "date": today.isoformat(),
            "summary": {"records": len(recs), "accepted_targets": len(targets), "identities_with_requests": len(reqs)},
            "findings": F, "notes": notes, "not_proven": NOT_PROVEN,
            "verdict": "FAIL" if F else "PASS"}


def _revoked(path: str | None) -> set[str]:
    out: set[str] = set()
    for r in load_any(path):
        if isinstance(r, dict) and r.get("type") == "revocation":
            out.update(str(x) for x in r.get("revokes") or [])
    return out


def main(argv: list[str]) -> int:
    keys = {"--provenance", "--consent", "--assets", "--owner-consent", "--revocations", "--territories",
            "--languages", "--media", "--date"}
    opts: dict[str, str] = {}
    as_json = False
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--json":
            as_json = True
            i += 1
        elif a in keys and i + 1 < len(argv):
            opts[a] = argv[i + 1]
            i += 2
        else:
            print(f"usage error: {a!r}\n{__doc__}", file=sys.stderr)
            return 2
    if "--provenance" not in opts or "--consent" not in opts:
        print(__doc__, file=sys.stderr)
        return 2
    split = (lambda k: [x.strip() for x in opts[k].split(",") if x.strip()] if k in opts else None)  # noqa: E731
    try:
        today = _dt.date.fromisoformat(opts["--date"]) if "--date" in opts else None
        assets = None
        if "--assets" in opts:
            raw = load_any(opts["--assets"])
            if len(raw) == 1 and isinstance(raw[0], dict) and "assets" in raw[0]:
                raw = raw[0]["assets"]
            assets = raw
        rep = check(load_any(opts["--provenance"]), load_any(opts["--consent"]), assets,
                    load_any(opts["--owner-consent"]) if "--owner-consent" in opts else None,
                    _revoked(opts.get("--revocations")), split("--territories"), split("--languages"),
                    split("--media"), today)
    except (UsageError, ValueError) as e:
        print(f"usage/input error: {e}", file=sys.stderr)
        return 2
    if as_json:
        print(json.dumps(rep, indent=2, ensure_ascii=False))
    else:
        s = rep["summary"]
        print(f"PROVENANCE/CONSENT CHECK {rep['date']}: {s['records']} records, {s['accepted_targets']} accepted assets, "
              f"{s['identities_with_requests']} identities with consent requests")
        print("\n".join(rep["findings"] + rep["notes"]))
        print(f"VERDICT: {rep['verdict']}")
        print("Not proven: " + "; ".join(rep["not_proven"]))
    return 1 if rep["findings"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
