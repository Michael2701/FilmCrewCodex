#!/usr/bin/env python3
"""Scan screenplay pages for shootability and on-the-nose heuristics (fcc-screenwriting).

Usage:
  python3 scan_screenplay.py PAGES.(txt|md|fountain) [--max-words N] [--quiet]

Reads plain-text screenplay pages in either layout:
  * standard: scene heading (INT./EXT. ...), action paragraphs, CHARACTER cue line, optional (parenthetical), dialogue;
  * compact:  "NAME: line" or "NAME (parenthetical): line" on one line (as in many fixtures and notes).
Read-only. Exit 0 = no flags, 1 = flags to resolve or justify, 2 = usage or read error.
Findings use the fcc-findings line format: F<class> | <item> | <evidence> | <rule> | fix=<...>.

Checks (all heuristics, class F4 unless stated):
  SW-A1 action line names an interior state, knowledge or backstory (realises, remembers, for the first time ...)
        -> write the visible correlate (CK-03.D1) or flag it for the writer        [S-P3-sw-01]
  SW-A2 action sentence names an emotion with no observable body/object action       [P1:15 RM-P1]
  SW-A3 camera or screen-relative wording in action (we see, frame left, angle on, POV ...)
        -> world terms; shots are directing's call                                  [P1:15 RM-E3, RM-E5]
  SW-L1 action paragraph longer than N words (default 60): one paragraph per beat   [S-P3-sw-01]
  SW-P1 action inside a parenthetical, or a camera note inside a character extension
  SW-C1 a speaker is never mentioned in the scene before their first line (presence; not for V.O./O.S./O.C.)
  SW-D1 dialogue names the speaker's emotion (CK-06.D1) -> flag for the writer, not a verdict
  SW-F1 dialogue before any scene heading (F5)

A pass does not prove the pages are good, the subtext present or playable (CK-06.J1), the voices distinct, the
structure sound (CK-04.J1) or the format right for a given house style; it only means none of these word patterns
fired. Register rules may make SW-D1 hits intended (melodrama, comedy, direct address).
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

EMO = (r"sad|happy|angry|furious|mad|scared|afraid|frightened|terrified|nervous|anxious|worried|upset|excited|"
       r"confused|surprised|shocked|frustrated|annoyed|irritated|hurt|bitter|devastated|heartbroken|desperate|"
       r"hopeless|guilty|ashamed|embarrassed|jealous|lonely|miserable|depressed|overwhelmed|resentful|disappointed|"
       r"betrayed|humiliated|terrible|awful")
EMO_ACTION = re.compile(r"\b(" + EMO + r"|sadly|happily|angrily|nervously|anxiously|bitterly|desperately|"
                        r"tenderly|lovingly|sorrowfully|wistfully|grief|longing|melancholy|resentment)\b", re.I)
OBSERVABLE = re.compile(
    r"\b(eyes?|gaze|glances?|looks?|stares?|blinks?|mouth|lips?|jaw|brows?|face|head|neck|throat|shoulders?|chest|"
    r"breath|breathes|hands?|fingers?|fists?|arms?|grips?|holds?|touch(es)?|turns?|steps?|walks?|paces?|pacing|"
    r"sits?|stands?|rises?|leans?|drops?|puts?|sets?|takes?|grabs?|pulls?|pushes?|opens?|closes?|slams?|nods?|"
    r"shakes?|freezes?|stops?|swallows?|smiles?|frowns?|laughs?|cries|sobs?|tears?|trembles?|clenches?|"
    r"door|table|cup|mug|glass|keys?|letter|phone)\b", re.I)
INTERIOR = re.compile(
    r"\b(reali[sz](e|es|ed|ing)|remember(s|ed|ing)?|recall(s|ed)?|thinks?|thinking|thought|wonders?|knows?|knew|"
    r"decides?|decided|understands?|understood|wishes|hopes?|imagines?|senses?|is reminded|can'?t help but|"
    r"for the first time|years of|has always|had always|never forgave|used to be|once was|deep down|inside (she|he|"
    r"they) )\b", re.I)
CAMERA = re.compile(
    r"\b(we see|we hear|we watch|we follow|camera|on screen|off[- ]?screen (left|right)|frame (left|right)|"
    r"(left|right) of (frame|screen)|screen (left|right)|close on|angle on|pan(s)? (to|across|with)|zoom(s)?|"
    r"dolly|tracking shot|push in|pov)\b", re.I)
HEADING = re.compile(r"^\s*(?:#+\s*)?(?:[A-Z]{1,4}-?\d+[A-Z]?\s*[—–-]+\s*)?(INT\./EXT\.|INT/EXT|I/E|INT\.?|EXT\.?)\s",
                     re.M)
SCENE_ID = re.compile(r"\b([A-Z]{1,4}-?\d+[A-Z]?)\b")
COMPACT = re.compile(r"^([A-Z][A-Z0-9 .'\-]{0,40}?)\s*(?:\(([^)]*)\))?\s*:\s+(.+)$")
CUE = re.compile(r"^([A-Z][A-Z0-9 .'\-]{0,40}?)\s*(?:\(([^)]*)\))?\s*$")
EXT_OK = re.compile(r"^(v\.?o\.?|o\.?s\.?|o\.?c\.?|cont'?d|continuing|phone|on phone|into phone|filtered|pre-?lap|"
                    r"off|radio|tv|sung|whisper(s|ing)?)$", re.I)
OFFSCREEN = re.compile(r"\b(v\.?o\.?|o\.?s\.?|o\.?c\.?|phone|radio|filtered|pre-?lap)\b", re.I)
DIALOGUE_EMO = re.compile(
    r"\b(I(?:'m| am|'ve been| feel| felt| was| get)|makes? me(?: feel)?|you make me(?: feel)?|I'm feeling|"
    r"I am feeling)\s+(?:so |really |very |just |too |kind of |a little )?(" + EMO + r")\b", re.I)
PAREN_ACTION = re.compile(r"\b(looks?|looking|turns?|turning|takes?|grabs?|walks?|stands?|sits?|picks?|puts?|"
                          r"crosses|moves?|reaches?|opens?|closes?|hands?|points?)\b", re.I)
TRANSITION = re.compile(r"(TO:|FADE (IN|OUT)\.?|CUT TO BLACK\.?)$")

Finding = tuple[int, str, str, str, str]


def clip(s: str, n: int = 70) -> str:
    s = " ".join(s.split())
    return repr(s if len(s) <= n else s[: n - 1] + "…")


def parse(text: str) -> list[dict]:
    """Return a flat list of elements: {kind: heading|action|dialogue, line, text, speaker?, ext?, paren?}."""
    lines = text.splitlines()
    out: list[dict] = []
    i = 0
    para: list[tuple[int, str]] = []

    def flush() -> None:
        if para:
            out.append({"kind": "action", "line": para[0][0], "text": " ".join(t for _, t in para)})
            para.clear()

    while i < len(lines):
        raw = lines[i]
        s = raw.strip()
        n = i + 1
        if not s:
            flush()
            i += 1
            continue
        if HEADING.match(s):
            flush()
            out.append({"kind": "heading", "line": n, "text": s})
            i += 1
            continue
        m = COMPACT.match(s)
        if m and len(m.group(1).split()) <= 4 and not s.endswith("TO:"):
            flush()
            out.append({"kind": "dialogue", "line": n, "speaker": m.group(1).strip(), "ext": (m.group(2) or ""),
                        "paren": "", "text": m.group(3)})
            i += 1
            continue
        m = CUE.match(s)
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        if (m and nxt and not TRANSITION.search(s) and len(m.group(1).split()) <= 4 and m.group(1).upper() == m.group(1)
                and not HEADING.match(nxt) and not CUE.match(nxt)):
            flush()
            speaker, ext = m.group(1).strip(), m.group(2) or ""
            j = i + 1
            paren, speech = "", []
            while j < len(lines) and lines[j].strip():
                t = lines[j].strip()
                if t.startswith("(") and t.endswith(")"):
                    paren = (paren + " " + t[1:-1]).strip()
                else:
                    speech.append(t)
                j += 1
            out.append({"kind": "dialogue", "line": n, "speaker": speaker, "ext": ext, "paren": paren,
                        "text": " ".join(speech)})
            i = j
            continue
        para.append((n, s))
        i += 1
    flush()
    return out


def scan(text: str, max_words: int = 60) -> list[Finding]:
    out: list[Finding] = []
    add = lambda c, i, e, r, f: out.append((c, i, e, r, f))  # noqa: E731
    scene = None
    mentioned = ""
    spoken: set[str] = set()
    for el in parse(text):
        if el["kind"] == "heading":
            m = SCENE_ID.search(el["text"].split("INT")[0].split("EXT")[0]) if SCENE_ID.search(el["text"]) else None
            scene = m.group(1) if m else f"scene@L{el['line']}"
            mentioned, spoken = el["text"], set()
            continue
        item = f"{scene or 'no-scene'} L{el['line']}"
        if el["kind"] == "action":
            t = el["text"]
            mentioned += " " + t
            for m in INTERIOR.finditer(t):
                add(4, item, f"{m.group(0)!r} in {clip(t)}", "SW-A1 unfilmable interior/backstory [S-P3-sw-01; CK-03.D1]",
                    "fix=write the visible/audible correlate, or flag for the writer (locked text: proposal only)")
            for sent in re.split(r"(?<=[.!?])\s+", t):
                if EMO_ACTION.search(sent) and not OBSERVABLE.search(sent):
                    add(4, item, f"{EMO_ACTION.search(sent).group(0)!r} in {clip(sent)}",
                        "SW-A2 emotion named without behaviour [P1:15 RM-P1]",
                        "fix=state the observable action (face, body, object, timing)")
            for m in CAMERA.finditer(t):
                add(4, item, f"{m.group(0)!r} in {clip(t)}", "SW-A3 camera/screen-relative wording [P1:15 RM-E3, RM-E5]",
                    "fix=world positions and targets; leave shot choice to fcc-directing unless the shot is the story point")
            words = len(t.split())
            if words > max_words:
                add(4, item, f"{words} words in one action paragraph", "SW-L1 one paragraph per beat [S-P3-sw-01]",
                    "fix=split at each beat of action or image")
            continue
        # dialogue
        if scene is None:
            add(5, item, f"{el['speaker']} speaks before any scene heading", "SW-F1 scene heading",
                "fix=add INT./EXT. location - time")
        sp = el["speaker"]
        ext = el.get("ext", "")
        parts = [p.strip() for p in re.split(r"[;,]", ext) if p.strip()]
        odd = [p for p in parts if not EXT_OK.match(p)]
        if odd and OFFSCREEN.search(ext):
            add(4, item, f"extension ({ext})", "SW-P1 camera note inside a character extension",
                "fix=keep (O.S.)/(V.O.) only; shot choice to fcc-directing")
        elif odd and PAREN_ACTION.search(ext):
            add(4, item, f"({ext})", "SW-P1 action inside a parenthetical",
                "fix=move blocking-relevant action to an action line")
        if el.get("paren") and PAREN_ACTION.search(el["paren"]):
            add(4, item, f"({el['paren']})", "SW-P1 action inside a parenthetical",
                "fix=move blocking-relevant action to an action line")
        base = re.sub(r"\s+", " ", sp).strip()
        if base not in spoken and not OFFSCREEN.search(ext):
            if not re.search(r"(?<![A-Za-z])" + re.escape(base) + r"(?![A-Za-z])", mentioned, re.I):
                add(4, item, f"{base} speaks; not mentioned earlier in the scene",
                    "SW-C1 presence: introduce the speaker in action [P1:15 RQ-25, RM-CS1]",
                    "fix=introduce the character (and where they are) before the first line")
        spoken.add(base)
        mentioned += " " + base
        for m in DIALOGUE_EMO.finditer(el.get("text", "")):
            add(4, item, f"{sp}: {m.group(0)!r}", "SW-D1 emotion named in dialogue (CK-06.D1 heuristic)",
                "fix=writer's call: play the objective, not the feeling (unless a register rule declares it)")
    return out


def main(argv: list[str]) -> int:
    quiet = "--quiet" in argv
    args = [a for a in argv if a != "--quiet"]
    max_words = 60
    if "--max-words" in args:
        i = args.index("--max-words")
        try:
            max_words = int(args[i + 1])
        except (IndexError, ValueError):
            print(__doc__)
            return 2
        del args[i:i + 2]
    if len(args) != 1 or args[0].startswith("--"):
        print(__doc__)
        return 2
    try:
        text = Path(args[0]).read_text(encoding="utf-8")
    except OSError as exc:
        print(f"read error: {exc}", file=sys.stderr)
        return 2
    findings = scan(text, max_words)
    for c, item, ev, rule, fix in findings:
        print(f"F{c} | {item} | {ev} | {rule} | {fix}")
    if not quiet:
        print(f"screenplay scan: {len(findings)} flag(s) (heuristic; resolve or justify each)")
        print("A pass does not prove good pages, playable subtext (CK-06.J1), distinct voices or sound structure "
              "(CK-04.J1); those need a reader.")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
