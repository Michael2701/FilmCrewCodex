#!/usr/bin/env python3
"""Check a performance_spec for the defects that made generated performances fail.

Usage:
  python3 check_performance_spec.py SPEC.(json|yaml) [--known IDS_FILE] [--quiet]

  --known  JSON/YAML list of entity ids present in the scene according to the continuity ledger (or an object with an
           `entities` list). Gaze targets, stimuli and props in the spec that are not in it are reported.

Input: JSON with the standard library; YAML only if PyYAML is installed (optional, loaded on demand).
Read-only. Exit 0 = no blocking finding (F1-F3), 1 = blocking findings, 2 = usage or parse error.
Findings use the fcc-findings line format: F<class> | <item> | <evidence> | <rule> | fix=<...>.

Checks (deterministic, on the spec text only):
  CK-31.D1  intention is an action ("to <verb> ..."), not an emotional state; face/body/hands mechanics name
            something observable (a body part, a movement or a stillness), not only emotion adjectives.
  CK-18.D3  every look names a target in world terms; screen-relative or camera-relative wording is a finding;
            the target exists in the scene (characters, targets, ledger); the lens only by declared departure.
  CK-26.M1  (plan side) every reaction names a stimulus that exists; the reaction does not start before its stimulus
            and lands inside the beat.
  CK-25.D2  times lie inside the beat duration; intervals are ordered.
  CK-24     continuity_out of a beat agrees with continuity_in of the character's next beat, unless a
            continuity_break cites a decision.
  CK-31.D1  one hand does not operate two objects at once; handled objects exist in the scene.
  CK-32     no emotion-classifier score, prototype-face target or similar field anywhere in the spec.
  Action    (optional beat `action` block, references/action-design.md)
  CK-25.D2  action phases are listed in time order, each interval is ordered and inside the beat; every reaction or
            consequence phase follows an action phase; phase performers are characters of the scene.
  CK-33     a contact or cheat action has a reaction or consequence phase (a hit that changes nothing reads as a
            miss or as weightless); advisory: an action phase without a preceding preparation (anticipation), and a
            cheat without a sell-angle note.

A pass does not prove that the performance is credible, specific, in register or well timed in the cut: those are
judgement (CK-31.J1, CK-32.J1) and edited-context (CK-24.E1, CK-26.E1) questions for a reviewer or a human. For
action it does not prove weight, contact, physics or safety logic are plausible in motion (review in motion, J/E). The
emotion-word and observable-word lexicons are heuristics; an F4 is a prompt to re-read, not a defect.
"""

from __future__ import annotations

import importlib
import json
import re
import sys
from pathlib import Path
from typing import Any

EMOTION_WORDS = {
    "sad", "sadly", "sadness", "happy", "happily", "happiness", "angry", "angrily", "anger", "furious", "mad",
    "scared", "afraid", "frightened", "fearful", "terrified", "nervous", "nervously", "anxious", "anxiously",
    "worried", "worry", "upset", "excited", "excitedly", "tender", "tenderly", "loving", "lovingly", "love",
    "confused", "surprised", "shocked", "frustrated", "annoyed", "irritated", "joyful", "joy", "melancholy",
    "melancholic", "emotional", "emotionally", "hurt", "bitter", "bitterly", "devastated", "heartbroken", "grief",
    "grieving", "desperate", "desperately", "hopeful", "hopeless", "guilty", "ashamed", "embarrassed", "proud",
    "jealous", "content", "relieved", "calm", "tense", "sorrowful", "miserable", "cheerful", "gloomy", "moody",
    "intense", "intensely", "passionate", "passionately", "warm", "warmly", "cold", "coldly", "sincere",
    "sincerely", "determined", "defeated", "resigned", "longing", "wistful", "wistfully", "touched", "moved",
    "overwhelmed", "distraught", "elated", "despair", "hostile", "suspicious", "suspiciously", "shy", "awkward",
    "emotion", "emotions", "feeling", "feelings", "mood",
}
OBSERVABLE_WORDS = {
    # face and head
    "brow", "brows", "eyebrow", "eyebrows", "forehead", "eye", "eyes", "eyelid", "eyelids", "lids", "lid", "lash",
    "lashes", "gaze", "glance", "glances", "blink", "blinks", "blinking", "stare", "stares", "mouth",
    "lip", "lips", "jaw", "chin", "cheek", "cheeks", "nostril", "nostrils", "nose", "teeth", "tongue", "smile",
    "smiles", "frown", "frowns", "squint", "squints", "swallow", "swallows", "head", "face", "neck", "throat",
    # body
    "shoulder", "shoulders", "chest", "breath", "breathe", "breathes", "breathing", "inhale", "inhales", "exhale",
    "exhales", "torso", "spine", "back", "hip", "hips", "waist", "knee", "knees", "leg", "legs", "foot", "feet",
    "toe", "toes", "heel", "heels", "weight", "posture", "stance", "step", "steps", "stride", "pace", "body",
    # hands
    "hand", "hands", "finger", "fingers", "fingertips", "thumb", "thumbs", "palm", "palms", "wrist", "wrists",
    "fist", "fists", "arm", "arms", "elbow", "elbows", "grip", "grips", "grasp", "grasps", "hold", "holds",
    "holding", "touch", "touches", "press", "presses", "pinch", "rub", "rubs", "tap", "taps", "fold", "folds",
    # movement and stillness
    "turn", "turns", "turning", "tilt", "tilts", "lower", "lowers", "raise", "raises", "lift", "lifts", "drop",
    "drops", "lean", "leans", "shift", "shifts", "nod", "nods", "shake", "shakes", "still", "stillness", "freeze",
    "freezes", "hold", "pause", "pauses", "sit", "sits", "stand", "stands", "rise", "rises", "kneel", "kneels",
    "reach", "reaches", "pull", "pulls", "push", "pushes", "release", "releases", "set", "sets", "put", "puts",
    "open", "opens", "close", "closes", "clench", "clenches", "relax", "relaxes", "relaxed", "tighten", "tightens",
    "narrow", "narrows", "widen", "widens", "part", "parts", "purse", "purses", "bite", "bites", "straighten",
    "straightens", "slump", "slumps", "hunch", "hunches", "settle", "settles", "move", "moves", "unchanged",
}
SCREEN_TERMS = re.compile(
    r"\b(frame|screen|camera|lens|off[- ]?screen|off[- ]?camera|ofscreen|picture|shot)[- ]?(left|right|top|bottom|"
    r"center|centre|edge)?\b|\b(left|right)\s+of\s+(frame|screen|camera|picture)\b|\b(camera|frame|screen)\s*-?\s*"
    r"(left|right)\b|\binto (the )?(lens|camera)\b|\bat (the )?(lens|camera|viewer|audience)\b", re.I)
STATE_INTENTION = re.compile(r"^\s*to\s+(be|feel|seem|look|appear|show|express|display|convey|portray|act)\b", re.I)
FORBIDDEN_KEYS = re.compile(r"(emotion_?score|classifier|fer_|_fer\b|^fer$|prototype|target_expression|emotion_label|"
                            r"expression_label|valence_score|arousal_score)", re.I)
LENS_TARGETS = {"lens", "camera", "viewer", "audience"}

Finding = tuple[int, str, str, str, str]


def load(path: Path) -> Any:
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() in (".yaml", ".yml"):
        try:
            yaml = importlib.import_module("yaml")  # optional dependency, YAML input only
        except ImportError as exc:
            raise ValueError("YAML input needs PyYAML; convert to JSON or install pyyaml") from exc
        return yaml.safe_load(text)
    return json.loads(text)


def words(text: Any) -> list[str]:
    return re.findall(r"[a-z]+", str(text or "").lower())


def num(v: Any) -> float | None:
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else None


def base_id(ref: str) -> str:
    """'CH-ADA.eyes' -> 'CH-ADA'; 'OBJ-LETTER' -> 'OBJ-LETTER'."""
    return str(ref).split(".", 1)[0].strip()


def walk_keys(node: Any, path: str = "$"):
    if isinstance(node, dict):
        for k, v in node.items():
            yield f"{path}.{k}", str(k)
            yield from walk_keys(v, f"{path}.{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from walk_keys(v, f"{path}[{i}]")


PHASES = ("preparation", "action", "reaction", "consequence")


def check_action(act: dict, it: str, dur: float | None, chars: set[str]) -> list[Finding]:
    """Deterministic checks on a beat's optional `action` block (times from the beat start)."""
    out: list[Finding] = []
    add = lambda c, item, ev, rule, fix: out.append((c, item, ev, rule, fix))  # noqa: E731
    phases = [p for p in act.get("phases") or [] if isinstance(p, dict)]
    if not phases:
        add(1, f"{it} phases", "missing", "action-design: action phrased as timed phases",
            "fix=write preparation / action / reaction / consequence with t_start, t_end and mechanics")
    prev_start: float | None = None
    seen_action = seen_prep = False
    for i, ph in enumerate(phases):
        name = str(ph.get("phase") or "")
        pi = f"{it} phases[{i}] {name}"
        s, e = num(ph.get("t_start")), num(ph.get("t_end"))
        if s is not None and e is not None and e <= s:
            add(1, pi, f"t_start {s} t_end {e}", "CK-25.D2 ordered interval", "fix=t_end > t_start")
        if dur and e is not None and e > dur + 1e-6:
            add(1, pi, f"t_end {e} > beat {dur}", "CK-25.D2 action inside the beat",
                "fix=lengthen the beat (with fcc-directing/editing) or split the action across beats")
        if s is not None and prev_start is not None and s < prev_start - 1e-6:
            add(1, pi, f"t_start {s} < previous phase start {prev_start}", "CK-25.D2 phases in time order",
                "fix=list phases in the order they happen and re-time them")
        if name in ("reaction", "consequence") and not seen_action:
            add(1, pi, "no earlier action phase", "CK-26 a reaction follows its cause (anticipation-action-reaction)",
                "fix=add the action phase that causes it, or relabel the phase")
        if name == "action":
            if not seen_prep:
                add(4, pi, "no preparation phase before it", "action-design: anticipation gives weight and intent",
                    "fix=add a preparation (wind-up, weight shift, look) or record why the action is unprepared")
            seen_action = True
        seen_prep = seen_prep or name == "preparation"
        by = str(ph.get("by") or "")
        if by and base_id(by) not in chars:
            add(1, f"{pi} by", by, "performance_spec: performer listed in `characters`", "fix=correct the id")
        if s is not None:
            prev_start = s
    for p in act.get("performers") or []:
        if str(p) not in chars:
            add(1, f"{it} performers", str(p), "performance_spec: performer listed in `characters`",
                "fix=add the character or correct the id")
    contact = act.get("contact") or {}
    ctype = str(contact.get("type") or "") if isinstance(contact, dict) else ""
    if ctype in ("contact", "cheat") and phases and not any(
            str(p.get("phase")) in ("reaction", "consequence") for p in phases):
        add(1, f"{it} contact", f"{ctype} with no reaction or consequence phase",
            "CK-33 contact physics: force changes the receiver (S-AN-19; reaction sells the hit)",
            "fix=add the receiver's reaction and what it leaves (fall, step, mark, dropped prop)")
    if ctype == "cheat" and not str(contact.get("sell_angle_note") or "").strip():
        add(4, f"{it} contact.sell_angle_note", "cheat without a sell-angle note",
            "action-design: a cheat only works from the angle that hides the gap",
            "fix=name the camera side in world terms, what hides the gap, and the reaction and sound that sell it")
    return out


def check(spec: Any, known: set[str] | None = None) -> list[Finding]:
    out: list[Finding] = []
    add = lambda c, item, ev, rule, fix: out.append((c, item, ev, rule, fix))  # noqa: E731
    if not isinstance(spec, dict):
        return [(1, "$", type(spec).__name__, "performance_spec must be a mapping", "fix=use the template")]
    scene = str(spec.get("scene", "?"))
    for req in ("scene", "register", "characters", "beats"):
        if req not in spec:
            add(1, f"{scene} {req}", "missing", "performance_spec schema", f"fix=add `{req}` (template)")
    reg = spec.get("register") or {}
    if isinstance(reg, dict) and not reg.get("source"):
        add(4, f"{scene} register", "no source", "CK-31 register is a per-project parameter (RM-P5)",
            "fix=quote the canon style rule or decision id")
    for p, k in walk_keys(spec):
        if FORBIDDEN_KEYS.search(k):
            add(1, f"{scene} {p}", k, "CK-32 prohibition: no emotion-classifier or prototype-face scoring of acting",
                "fix=remove the field; describe mechanics and route meaning to CK-32.J1 review")
    chars = {str(c.get("id")) for c in spec.get("characters") or [] if isinstance(c, dict) and c.get("id")}
    targets = {str(t.get("id")) for t in spec.get("targets") or [] if isinstance(t, dict) and t.get("id")}
    entities = chars | targets
    if known is not None:
        for e in sorted(entities - known):
            add(1, f"{scene} entity {e}", "not in the scene ledger", "CK-22/CK-10.D2 presence ledger",
                "fix=add it to the ledger (script supervision) or retarget the look/prop")
    beats = spec.get("beats") or []
    last: dict[str, tuple[str, dict]] = {}
    for b in beats:
        if not isinstance(b, dict):
            continue
        bid = str(b.get("id", "?"))
        dur = num(b.get("duration_s"))
        if dur is None or dur <= 0:
            add(1, f"{scene}/{bid} duration_s", repr(b.get("duration_s")), "CK-25.D2 timing inside the plan",
                "fix=state the beat duration from a recorded take, walk or animatic")
        if isinstance(b.get("action"), dict):
            out.extend(check_action(b["action"], f"{scene}/{bid} action", dur, chars))
        line_ids = set()
        for perf in b.get("performances") or []:
            sp = (perf or {}).get("speech") or {}
            line_ids |= {str(x) for x in sp.get("lines") or []}
        for perf in b.get("performances") or []:
            if not isinstance(perf, dict):
                continue
            ch = str(perf.get("character", "?"))
            it = f"{scene}/{bid}/{ch}"
            if ch not in chars:
                add(1, f"{it} character", ch, "performance_spec: character listed in `characters`",
                    "fix=add the character or correct the id")
            # intention
            intent = str(perf.get("intention") or "")
            if not intent.strip():
                add(1, f"{it} intention", "missing", "CK-31.D1 objective stated", "fix=write `to <verb> <whom/what>`")
            elif STATE_INTENTION.search(intent) or not re.match(r"^\s*to\s+[a-z]", intent, re.I):
                add(1, f"{it} intention", f'"{intent[:60]}"', "CK-31.D1 intention is an action, not a state (CK-06)",
                    "fix=play the action: `to <transitive verb> <the other>` (e.g. to make him admit it)")
            # mechanics
            mech = perf.get("mechanics") or {}
            for part in ("face", "body", "hands"):
                txt = mech.get(part) if isinstance(mech, dict) else None
                w = words(txt)
                if not w:
                    add(1, f"{it} mechanics.{part}", "missing", "CK-31.D1 observable mechanics (RQ-09)",
                        f"fix=describe the {part} from/to (or `no change` / `still`)")
                    continue
                obs = [x for x in w if x in OBSERVABLE_WORDS] or (["no change"] if "no change" in str(txt).lower()
                                                                 else [])
                emo = sorted({x for x in w if x in EMOTION_WORDS})
                if not obs:
                    add(1, f"{it} mechanics.{part}", f'"{str(txt)[:60]}"',
                        "CK-31.D1 mechanics instead of adjectives (RM-P1)",
                        "fix=name what moves or stays still (brows, lids, mouth, breath, weight, fingers) and from/to")
                elif emo:
                    add(4, f"{it} mechanics.{part}", f"emotion word(s) {', '.join(emo)}",
                        "CK-32 emotion labels drive stereotype faces", "fix=check the mechanics carry it without the label")
            # gaze
            gaze = perf.get("gaze")
            departures = {str(d.get("check", "")) for d in perf.get("declared_departures") or [] if isinstance(d, dict)
                          and d.get("decision")}
            if not gaze:
                add(1, f"{it} gaze", "missing", "CK-18.D3 every look names its target (RM-E3)",
                    "fix=add gaze entries with world targets and times")
            for i, g in enumerate(gaze or []):
                if not isinstance(g, dict):
                    continue
                tgt = str(g.get("target") or "").strip()
                gi = f"{it} gaze[{i}]"
                if not tgt:
                    add(1, gi, "no target", "CK-18.D3", "fix=name the character, body part or object looked at")
                    continue
                if base_id(tgt).lower() in LENS_TARGETS:
                    if "CK-18" not in " ".join(departures):
                        add(1, gi, f'"{tgt}"', "CK-18 direct address only by declared departure",
                            "fix=retarget to a world target or declare the departure with its decision id")
                    continue
                if base_id(tgt) not in entities:
                    if SCREEN_TERMS.search(tgt):
                        add(1, gi, f'"{tgt}"', "CK-18.D3 gaze target in world terms, never screen terms (RM-E3)",
                            "fix=name the world object or character the look lands on")
                    else:
                        add(1, gi, f'"{tgt}"', "CK-18.D3 gaze target present in the scene",
                            "fix=add the target to `targets` (and the ledger) or retarget")
                    continue
                f, t = num(g.get("from_s")), num(g.get("to_s"))
                if f is not None and t is not None and t <= f:
                    add(1, gi, f"from {f} to {t}", "CK-25.D2 ordered interval", "fix=to_s > from_s")
                if dur and t is not None and t > dur + 1e-6:
                    add(1, gi, f"to_s {t} > beat {dur}", "CK-25.D2 timing inside the beat", "fix=shorten or split")
            # stimulus / reaction
            st = perf.get("stimulus") or {}
            src = str(st.get("source") or "").strip() if isinstance(st, dict) else ""
            st_at = num(st.get("at_s")) if isinstance(st, dict) else None
            if not src:
                add(1, f"{it} stimulus", "missing", "CK-26 a reaction names its trigger (RM-P3)",
                    "fix=name what the character reacts to and when")
            elif not (base_id(src) in entities or src in line_ids or src == "internal" or src.startswith("sound:")):
                add(1, f"{it} stimulus", f'"{src}"', "CK-26 stimulus exists in the scene",
                    "fix=use a character, target, line id, `sound:<cue>` or `internal`")
            rx = perf.get("reaction") or {}
            onset = num(rx.get("onset_s")) if isinstance(rx, dict) else None
            if not isinstance(rx, dict) or not str(rx.get("description") or "").strip():
                add(1, f"{it} reaction", "missing", "CK-26/RQ-09 reaction as observable behaviour",
                    "fix=describe the reaction and its onset")
            if onset is not None and st_at is not None and onset < st_at:
                add(1, f"{it} reaction.onset_s", f"onset {onset} < stimulus {st_at}",
                    "CK-26.M1 reaction after its trigger (RM-P3)", "fix=move onset after the stimulus")
            if onset is not None and dur and onset > dur:
                add(1, f"{it} reaction.onset_s", f"onset {onset} > beat {dur}",
                    "CK-26 reaction lands before the cut (RM-P3, RQ-10)", "fix=lengthen the beat or move the reaction")
            # interactions
            spans: dict[str, list[tuple[float, float, str]]] = {}
            for j, ia in enumerate(perf.get("interactions") or []):
                if not isinstance(ia, dict):
                    continue
                obj = str(ia.get("object") or "")
                if obj and base_id(obj) not in entities:
                    add(1, f"{it} interactions[{j}]", f'"{obj}"', "CK-22 handled object exists in the scene (RM-O1)",
                        "fix=add the prop to targets/ledger or correct the id")
                hand = str(ia.get("hand") or "")
                f, t = num(ia.get("from_s")), num(ia.get("to_s"))
                if hand in ("left", "right", "both") and f is not None and t is not None:
                    for h in (("left", "right") if hand == "both" else (hand,)):
                        for (f2, t2, o2) in spans.get(h, []):
                            if f < t2 and f2 < t and o2 != obj:
                                add(1, f"{it} interactions[{j}]", f"{h} hand on {o2} and {obj} at {max(f, f2)} s",
                                    "CK-31.D1 physically possible hand use", "fix=sequence the actions or use the other hand")
                        spans.setdefault(h, []).append((f, t, obj))
            # continuity
            cin, cout = perf.get("continuity_in"), perf.get("continuity_out")
            for name, c in (("continuity_in", cin), ("continuity_out", cout)):
                if not isinstance(c, dict) or not c:
                    add(1, f"{it} {name}", "missing", "CK-24 performance continuity across shots",
                        "fix=state posture, hands/props, breath, energy")
            if ch in last and isinstance(cin, dict):
                pbid, pout = last[ch]
                brk = perf.get("continuity_break") or {}
                if not (isinstance(brk, dict) and brk.get("decision")):
                    for k in sorted(set(pout) & set(cin)):
                        if pout[k] != cin[k] and k != "note":
                            add(1, f"{it} continuity_in.{k}", f"{pbid} out={pout[k]!r} vs in={cin[k]!r}",
                                "CK-24 continuity out → in", "fix=match the state or add continuity_break with a decision")
            if isinstance(cout, dict):
                last[ch] = (bid, cout)
    return out


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    quiet = "--quiet" in argv
    known_path = None
    if "--known" in argv:
        i = argv.index("--known")
        if i + 1 >= len(argv):
            print(__doc__)
            return 2
        known_path = argv[i + 1]
        args = [a for a in args if a != known_path]
    if len(args) != 1:
        print(__doc__)
        return 2
    try:
        spec = load(Path(args[0]))
        known = None
        if known_path:
            k = load(Path(known_path))
            k = k.get("entities", []) if isinstance(k, dict) else k
            known = {str(x) for x in k or []}
    except (OSError, ValueError) as exc:
        print(f"usage/parse error: {exc}", file=sys.stderr)
        return 2
    findings = check(spec, known)
    for c, item, ev, rule, fix in findings:
        print(f"F{c} | {item} | {ev} | {rule} | {fix}")
    blocking = sum(1 for f in findings if f[0] <= 3)
    if not quiet:
        print(f"performance_spec check: {blocking} blocking, {len(findings) - blocking} advisory")
        print("A pass does not prove credible, specific, in-register acting or timing that works in the cut "
              "(CK-31.J1, CK-32.J1, CK-24.E1, CK-26.E1 need review), nor that action weight, contact, physics or safety "
              "logic is plausible in motion.")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
