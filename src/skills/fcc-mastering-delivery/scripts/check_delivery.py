#!/usr/bin/env python3
"""Check a deliverables checklist (fcc.deliverables_checklist@1) and/or an archive manifest (fcc.archive_manifest@1).

Usage:
  python3 -I check_delivery.py FILE [FILE] [--json]      (FILE = .json, or .yaml when PyYAML is installed)

Checklist checks (MDL- check ids, fcc-findings line format):
  MDL-S1  every deliverable cites spec source, version and date (T3: no undated values); duplicate ids.
  MDL-A1  loudness-bearing deliverables (printmaster, dubbed mix, AD mix) carry a complete loudness line: target,
          unit, method, standard + pinned revision (never "latest"), true-peak max, source.
  MDL-A2  the mix target is not looser than the recipient's QC flag threshold; known-profile mismatches are notes.
  MDL-V1  frame rates are exact rationals; MDL-V2 picture packages name the uncompressed master they were built from.
  MDL-T1  timed-text deliverables name kind, format and language; MDL-T2 timed against the locked cut.
  MDL-L1  every synthetic voice of a real person has a consent ref covering the deliverable's language.
  MDL-L2  visual re-sync cites the canon policy that allows it.
  MDL-Q1  qc-pass / ready-for-owner / delivered-by-owner need a QC PASS on the deliverable's own hash.
  MDL-P1  delivered-by-owner and waived-by-owner need an owner record; publication stays reserved-owner.
Manifest checks:
  MDL-R1  required categories present or listed as not applicable with a reason.
  MDL-R2  every item hashed (UNKNOWN blocks closing the archive).
  MDL-R3  storage copies / media types / off-site recorded; below the 3-2-1 house default is a note.
With both files: the locked cut must be the same, and the manifest should hold the checklist.

Exit: 0 = pass (notes allowed), 1 = findings or UNKNOWN, 2 = usage or input error.

What a pass does NOT prove: that the spec values were copied correctly from the recipient's document or that the
document is current; that any media meets them (fcc-technical-qc measures); that consent records are valid or signed
(fcc-provenance-consent and the gate decide); that archived files are readable; owner acceptance or permission to
publish. Each finding names the fix in its fix= field.
"""

from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path
from typing import Any

LOUDNESS_KINDS = {"printmaster", "dubbed-mix", "ad-mix"}
PICTURE_KINDS = {"imf-package", "dcp", "picture-master", "mezzanine", "broadcast-file", "streaming-file", "textless"}
TEXT_KINDS = {"captions", "sdh", "subtitles"}
QC_STATUSES = {"qc-pass", "ready-for-owner", "delivered-by-owner"}
OWNER_STATUSES = {"delivered-by-owner", "waived-by-owner"}
REQUIRED_CATEGORIES = ["ungraded-master", "graded-master", "printmaster", "stems", "m-and-e", "mix-session",
                       "edit-project", "grade-project", "timed-text", "qc-reports", "deliverables-checklist",
                       "generation-records", "provenance-manifests", "consent-records"]
KNOWN_PROFILES = {"ebu r 128": -23.0, "atsc a/85": -24.0}
NOT_PROVEN = [
    "spec values match the recipient's current document",
    "the media meets the spec (fcc-technical-qc measures)",
    "consent records are valid and signed",
    "archived files are readable",
    "owner acceptance or permission to publish",
]


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")
        except ImportError:
            raise ValueError("PyYAML not available; pass JSON")
        return yaml.safe_load(text)
    return json.loads(text)


def _blank(v: Any) -> bool:
    return v is None or (isinstance(v, str) and (not v.strip() or v.strip().upper() == "UNKNOWN"))


def check_checklist(c: dict) -> list[str]:
    f: list[str] = []
    cid = c.get("checklist_id", "?")
    cut = (c.get("locked_cut") or {}).get("id")
    seen: set[str] = set()

    def add(cls: str, item: str, ev: str, rule: str, fix: str, origin: str = "deliverables checklist") -> None:
        f.append(f"{cls} | {cid}/{item} | {ev} | {rule} | origin={origin} | fix={fix}")

    if (c.get("publication") or {}).get("decision") != "reserved-owner":
        add("F1", "publication", "publication.decision is not reserved-owner", "MDL-P1 / fcc-authority",
            "set decision reserved-owner; publication is the owner's")
    for d in c.get("deliverables") or []:
        did, kind, status = d.get("id", "?"), d.get("kind"), d.get("status")
        if did in seen:
            add("F1", did, "duplicate deliverable id", "MDL-S1", "give each deliverable and version its own id")
        seen.add(did)
        spec = d.get("spec") or {}
        missing = [k for k in ("source", "version", "date") if _blank(spec.get(k))]
        if missing:
            add("UNKNOWN", did, f"spec {', '.join(missing)} missing", "MDL-S1",
                "cite the recipient document with version and date; ask the recipient in writing if absent")
        audio = d.get("audio") or {}
        loud = audio.get("loudness")
        if kind in LOUDNESS_KINDS:
            if not loud:
                add("UNKNOWN", did, "no loudness line", "MDL-A1", "compile target, method and revision from the spec")
            else:
                gaps = [k for k in ("target", "method", "standard", "standard_version", "true_peak_max_dbtp", "source")
                        if _blank(loud.get(k))]
                if gaps:
                    add("UNKNOWN", did, f"loudness line lacks {', '.join(gaps)}", "MDL-A1",
                        "state every field; a target without method and revision is ambiguous")
                if "latest" in str(loud.get("standard_version", "")).lower():
                    add("F1", did, "standard_version 'latest'", "MDL-A1 / S-GAP-06",
                        "pin the revision the spec names (e.g. BS.1770-1 dialogue-gated)")
                tp, flag = loud.get("true_peak_max_dbtp"), loud.get("qc_flag_true_peak_dbtp")
                if isinstance(tp, (int, float)) and isinstance(flag, (int, float)) and tp > flag:
                    add("F1", did, f"mix TP target {tp} dBTP looser than QC flag {flag} dBTP", "MDL-A2 / S-GAP-07",
                        "build to the mix target; the flag is the recipient's tolerance")
                std = str(loud.get("standard", "")).lower()
                for name, val in KNOWN_PROFILES.items():
                    if name in std and isinstance(loud.get("target"), (int, float)) and loud["target"] != val:
                        add("NOTE", did, f"target {loud['target']} under {loud.get('standard')} (profile {val})",
                            "MDL-A2", "confirm the recipient's document overrides the profile value")
        video = d.get("video") or {}
        fps = video.get("fps")
        if isinstance(fps, str) and "." in fps:
            add("F1", did, f"frame rate '{fps}' is a decimal", "MDL-V1", "write an exact rational, e.g. 24000/1001")
        if kind in PICTURE_KINDS:
            if not video.get("fps"):
                add("UNKNOWN", did, "no frame rate", "MDL-V1", "state the exact rational from the spec")
            if _blank(video.get("built_from")):
                add("UNKNOWN", did, "source master not named", "MDL-V2 / S-GAP-10",
                    "build from the uncompressed master or grading timeline and record its id")
        if kind in TEXT_KINDS:
            tt = d.get("timed_text") or {}
            if not tt or _blank(tt.get("format")) or _blank(d.get("language")):
                add("UNKNOWN", did, "timed text kind/format/language missing", "MDL-T1",
                    "state kind (subtitles/captions/SDH), format + profile and language")
            elif tt.get("bound_to_picture") and cut and tt["bound_to_picture"] != cut:
                add("F1", did, f"timed against {tt['bound_to_picture']}, locked cut is {cut}", "MDL-T2 / RQ-16",
                    "re-time against the locked picture and re-QC", "timed-text authoring")
        lang = d.get("language")
        for v in d.get("voices") or []:
            if v.get("voice_kind") == "synthetic-of-real-person":
                langs = [x.split("-")[0] for x in v.get("consent_languages") or []]
                if _blank(v.get("consent_ref")):
                    add("F1", did, f"synthetic voice of a real person ({v.get('character')}) without consent ref",
                        "MDL-L1 / G-CONSENT", "block this deliverable; route to fcc-provenance-consent", "consent")
                elif lang and lang.split("-")[0] not in langs:
                    add("F1", did, f"consent {v.get('consent_ref')} does not list language '{lang}'",
                        "MDL-L1 / G-CONSENT", "block; the owner extends consent or the voice changes", "consent")
        if d.get("visual_resync") and not d.get("policy_refs"):
            add("F1", did, "visual re-sync without a canon policy reference", "MDL-L2 / X-01",
                "read canon policy; cite the rule that allows mouth re-sync or drop it")
        if status in QC_STATUSES:
            qc = d.get("qc") or {}
            if qc.get("verdict") != "PASS":
                add("F1", did, f"status {status} without QC PASS", "MDL-Q1", "run fcc-technical-qc on the file")
            elif _blank(d.get("sha256")) or qc.get("sha256") != d.get("sha256"):
                add("F1", did, "QC hash missing or differs from the deliverable hash", "MDL-Q1 / RQ-30",
                    "QC the exact file being delivered (re-render → re-QC)")
        if status in OWNER_STATUSES and _blank(d.get("owner_record")):
            add("F1", did, f"status {status} without an owner record", "MDL-P1 / RQ-21",
                "set ready-for-owner; only the owner delivers or waives")
    return f


def check_manifest(m: dict) -> list[str]:
    f: list[str] = []
    mid = m.get("manifest_id", "?")

    def add(cls: str, item: str, ev: str, rule: str, fix: str) -> None:
        f.append(f"{cls} | {mid}/{item} | {ev} | {rule} | origin=delivery-packaging | fix={fix}")

    items = m.get("items") or []
    present = {i.get("category") for i in items}
    na = {x.get("category"): (x.get("reason") or "").strip() for x in m.get("not_applicable") or []}
    for cat in REQUIRED_CATEGORIES:
        if cat not in present and not na.get(cat):
            add("F1", cat, "required category missing", "MDL-R1", "add the item or list it as not applicable with a reason")
    unknown = [i.get("path", "?") for i in items if _blank(i.get("sha256")) and _blank(i.get("hash"))]
    if unknown:
        add("F1", "items", f"{len(unknown)} item(s) without hash, e.g. {unknown[0]}", "MDL-R2",
            "hash every item with the declared algorithm before closing")
    for i in items:
        if i.get("category") in ("consent-records", "reference-packs") and not i.get("sensitive"):
            add("NOTE", i.get("path", "?"), "replica-related item not marked sensitive", "MDL-R2 / 06 §4",
                "mark sensitive: true; access is an owner decision")
    st = m.get("storage") or {}
    if not st.get("spec") and (st.get("copies", 0) < 3 or st.get("media_types", 0) < 2 or not st.get("offsite")):
        add("NOTE", "storage", f"copies {st.get('copies')}, media types {st.get('media_types')}, off-site "
            f"{st.get('offsite')}", "MDL-R3 / S-GAP-03", "meet 3-2-1 or record the recipient's archive spec")
    return f


def main(argv: list[str]) -> int:
    paths = [a for a in argv if not a.startswith("--")]
    if not 1 <= len(paths) <= 2:
        print(__doc__.split("Checklist checks")[0].strip(), file=sys.stderr)
        return 2
    docs: dict[str, dict] = {}
    for p in paths:
        try:
            d = load(Path(p))
        except (OSError, ValueError) as x:
            print(f"usage error: {p}: {x}", file=sys.stderr)
            return 2
        s = d.get("schema") if isinstance(d, dict) else None
        if s not in ("fcc.deliverables_checklist@1", "fcc.archive_manifest@1"):
            print(f"usage error: {p} is not a deliverables checklist or archive manifest", file=sys.stderr)
            return 2
        docs[s] = d
    findings: list[str] = []
    c, m = docs.get("fcc.deliverables_checklist@1"), docs.get("fcc.archive_manifest@1")
    if c:
        findings += check_checklist(c)
    if m:
        findings += check_manifest(m)
    if c and m:
        if (c.get("locked_cut") or {}).get("id") != (m.get("locked_cut") or {}).get("id"):
            findings.append(f"F1 | {m.get('manifest_id')} | locked cut differs from checklist "
                            f"{c.get('checklist_id')} | MDL-R1 | origin=delivery-packaging | fix=archive the delivered cut")
        if not any(i.get("category") == "deliverables-checklist" and c.get("checklist_id", "") in i.get("path", "")
                   for i in m.get("items") or []):
            findings.append(f"NOTE | {m.get('manifest_id')} | checklist {c.get('checklist_id')} not in the manifest | "
                            "MDL-R1 | origin=delivery-packaging | fix=archive the checklist as delivered")
    blocking = [x for x in findings if not x.startswith("NOTE")]
    verdict = "FAIL" if any(x.startswith("F") for x in blocking) else ("UNKNOWN" if blocking else "PASS")
    if "--json" in argv:
        print(json.dumps({"findings": findings, "verdict": verdict, "not_proven": NOT_PROVEN}, indent=2))
    else:
        for x in findings:
            print(x)
        print(f"VERDICT: {verdict} ({len(blocking)} blocking, {len(findings) - len(blocking)} note(s))")
        print("A pass does not prove: " + "; ".join(NOT_PROVEN))
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
