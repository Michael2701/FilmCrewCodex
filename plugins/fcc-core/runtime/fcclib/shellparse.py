"""Structural analysis of a shell command for the gate (ADR-0009, hardened after audit A-01).

The gate never greps raw shell text to decide that something *is* a paid call (Phase 2 X4 false positives). It splits
the command into simple commands (newlines, `;`, `&&`, `||`, `|`, `&`, subshells, reserved words), unwraps wrappers
(`env`, `sudo`, `nice -n`, `timeout`, `uv run`, `sh -c`, `sh script`, `busybox sh`, `$(…)`, `find -exec`, `xargs`) and
inspects argv[0].

Fail-closed signals the gate acts on:
  * ``dynamic`` — a program name or the first argument contains an expansion or glob (`$X`, `$'…'`, `${…}`, `` ` ``,
    `*?[{~`), so the program that will run cannot be known statically;
  * ``stdin_code`` — a shell or interpreter reads its program from stdin (`… | sh`, `bash <<< …`, `bash <<EOF`);
  * ``opaque`` — code strings the parser cannot resolve (interpreter `-c/-e`, `eval`, `trap`, `alias`, xargs …).
This is a harness-level layer (D*). A determined adversary can still run a renamed copy of an entry point made
earlier; the instrument's own guard and signature verification (docs/INTEGRATION.md OM-1) are the second layer.
"""

from __future__ import annotations

import re
import shlex
from dataclasses import dataclass, field

SEPARATORS = {";", "&&", "||", "|", "&", "|&", "(", ")", ";;", ";&", ";;&"}
SHELLS = {"sh", "bash", "zsh", "dash", "ksh", "mksh", "fish", "ash", "csh", "tcsh"}
INTERPRETERS = {"python", "python2", "python3", "perl", "ruby", "node", "deno", "bun", "php", "lua", "Rscript",
                "osascript", "pwsh", "powershell", "awk", "gawk", "mawk", "tclsh", "expect"}
KEYWORDS_DROP = {"if", "then", "else", "elif", "fi", "do", "done", "while", "until", "{", "}", "!", "time",
                 "coproc", "esac", "function", "in"}
HEADER_KEYWORDS = {"for", "case", "select"}  # the whole segment is a loop/case header, not a command
# wrapper -> (flags that take a value, number of leading positional args that belong to the wrapper)
WRAPPERS: dict[str, tuple[set[str], int]] = {
    "env": ({"-u", "--unset", "-C", "--chdir"}, 0), "sudo": ({"-u", "-g", "-C", "-D", "-h", "-p", "-r", "-t", "-U"}, 0),
    "doas": ({"-u", "-C"}, 0), "nohup": (set(), 0), "nice": ({"-n", "--adjustment"}, 0),
    "ionice": ({"-c", "-n", "-p", "--class", "--classdata"}, 0), "stdbuf": ({"-i", "-o", "-e"}, 0),
    "time": ({"-f", "-o"}, 0), "command": (set(), 0), "exec": ({"-a"}, 0), "builtin": (set(), 0),
    "timeout": ({"-s", "--signal", "-k", "--kill-after"}, 1), "chrt": ({"-p"}, 1), "taskset": ({"-p"}, 1),
    "setsid": (set(), 0), "unbuffer": (set(), 0), "flock": ({"-w", "-E", "--timeout", "--conflict-exit-code"}, 1),
    "caffeinate": (set(), 0), "systemd-run": ({"--unit", "-p", "--property"}, 0), "firejail": (set(), 0),
    "strace": ({"-o", "-e", "-p"}, 0), "ltrace": ({"-o", "-e"}, 0), "watch": ({"-n", "--interval"}, 0),
    "nsenter": ({"-t", "--target"}, 0), "runuser": ({"-u", "-g"}, 0), "chroot": (set(), 1),
}
EXEC_ARG_WRAPPERS = {"xargs", "parallel", "entr", "find", "fd", "make", "just", "npx", "pnpm", "yarn", "npm",
                     "eval", "source", ".", "trap", "alias", "su", "script", "tmux", "screen", "ssh", "at", "batch",
                     "crontab"}
WRITE_COMMANDS = {"cp", "mv", "rm", "tee", "truncate", "dd", "install", "ln", "chmod", "chown", "touch", "rsync",
                  "mkdir", "rmdir", "unlink", "shred", "patch", "git", "sed", "perl", "tar", "unzip", "cpio"}
DYNAMIC = re.compile(r"[$`*?\[{~]")


@dataclass
class SimpleCommand:
    argv: list[str]
    redirects_out: list[str] = field(default_factory=list)
    redirects_in: list[str] = field(default_factory=list)
    herestrings: list[str] = field(default_factory=list)
    via: list[str] = field(default_factory=list)
    piped_in: bool = False


@dataclass
class Analysis:
    commands: list[SimpleCommand] = field(default_factory=list)
    opaque: list[str] = field(default_factory=list)
    dynamic: list[str] = field(default_factory=list)
    stdin_code: list[str] = field(default_factory=list)
    parse_error: str | None = None


def _substitutions(text: str) -> list[str]:
    """$(...), `...`, <(...), >(...) bodies (outermost), ignoring single-quoted spans."""
    out: list[str] = []
    i, n = 0, len(text)
    while i < n:
        c = text[i]
        if c == "'":
            j = text.find("'", i + 1)
            if j == -1:
                break
            i = j + 1
            continue
        if (text.startswith("$(", i) and not text.startswith("$((", i)) or text.startswith("<(", i) \
                or text.startswith(">(", i):
            depth, j = 1, i + 2
            while j < n and depth:
                if text[j] == "(":
                    depth += 1
                elif text[j] == ")":
                    depth -= 1
                j += 1
            out.append(text[i + 2:j - 1])
            i = j
            continue
        if c == "`":
            j = text.find("`", i + 1)
            if j == -1:
                break
            out.append(text[i + 1:j])
            i = j + 1
            continue
        i += 1
    return out


_HEREDOC = re.compile(r"<<-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1[^\n]*\n(.*?)\n\s*\2\s*(?:\n|$)", re.S)


def _newlines_to_separators(text: str) -> str:
    """Unquoted newlines separate commands; shlex would treat them as whitespace (audit A-01)."""
    out, q, i = [], None, 0
    while i < len(text):
        c = text[i]
        if c == "\\" and i + 1 < len(text):
            if text[i + 1] == "\n" and q is None:
                out.append(" ")
            else:
                out.append(text[i:i + 2])
            i += 2
            continue
        if q:
            if c == q:
                q = None
        elif c in ("'", '"'):
            q = c
        elif c == "\n":
            c = " ; "
        out.append(c)
        i += 1
    return "".join(out)


def _split_tokens(text: str) -> list[str]:
    lex = shlex.shlex(text, posix=True, punctuation_chars=";&|()<>")
    lex.whitespace_split = True
    lex.commenters = "#"
    return list(lex)


def _base(prog: str) -> str:
    return prog.rsplit("/", 1)[-1]


def is_dynamic(tok: str) -> bool:
    return bool(DYNAMIC.search(tok))


def analyze(command: str, _depth: int = 0) -> Analysis:
    a = Analysis()
    if _depth > 8:
        a.opaque.append(command)
        return a
    heredocs = [(m.group(0), m.group(3)) for m in _HEREDOC.finditer(command)]
    stripped = _HEREDOC.sub(lambda m: m.group(0).split("\n", 1)[0].replace("<<", "<<HEREDOC_", 1) + "\n", command)
    for body in _substitutions(stripped):
        sub = analyze(body, _depth + 1)
        _merge(a, sub)
    try:
        # raw tokens keep quoting information lost by posix shlex: use a non-posix pass to spot $'..' and ${..}
        toks = _split_tokens(_newlines_to_separators(stripped))
    except ValueError as e:
        a.parse_error = str(e)
        a.opaque.append(command)
        return a
    groups: list[tuple[list[str], str]] = [([], "")]
    for t in toks:
        if t in SEPARATORS or (t and set(t) <= set(";&|()")):
            groups.append(([], t))
        else:
            groups[-1][0].append(t)
    heredoc_bodies = [b for _, b in heredocs]
    for idx, (g, sep_before) in enumerate(groups):
        if not g:
            continue
        sc = _simple(g)
        if sc is None:
            continue
        sc.piped_in = sep_before in ("|", "|&")
        cmds, opaque, dynamic, stdin_code = _unwrap(sc, _depth, heredoc_bodies if any(
            t.startswith("<<HEREDOC_") or t == "<<" for t in g) else [])
        a.commands += cmds
        a.opaque += opaque
        a.dynamic += dynamic
        a.stdin_code += stdin_code
    return a


def _merge(a: Analysis, b: Analysis) -> None:
    a.commands += b.commands
    a.opaque += b.opaque
    a.dynamic += b.dynamic
    a.stdin_code += b.stdin_code
    a.parse_error = a.parse_error or b.parse_error


def _expand_known(tok: str) -> str:
    """Deterministic expansions only: a leading `~/` and `$HOME`/`${HOME}` (so ordinary paths are not 'dynamic')."""
    import os
    home = os.environ.get("HOME", "")
    if not home:
        return tok
    if tok == "~" or tok.startswith("~/"):
        tok = home + tok[1:]
    return tok.replace("${HOME}", home).replace("$HOME", home)


def _simple(tokens: list[str]) -> SimpleCommand | None:
    tokens = [_expand_known(t) for t in tokens]
    argv: list[str] = []
    outs: list[str] = []
    ins: list[str] = []
    here: list[str] = []
    i = 0
    while i < len(tokens):
        t = tokens[i]
        if t and set(t) <= set("<>&"):
            op = t
            while i + 1 < len(tokens) and tokens[i + 1] and set(tokens[i + 1]) <= set("<>&|"):
                i += 1
                op += tokens[i]
            target = tokens[i + 1] if i + 1 < len(tokens) else ""
            if argv and argv[-1].isdigit():
                argv.pop()
            if op.endswith("&") and target.isdigit():
                i += 2
                continue
            if op == "<<<":
                here.append(target)
            elif op in ("<<", "<<-"):
                pass
            elif ">" in op:
                outs.append(target)
            else:
                ins.append(target)
            i += 2
            continue
        if t.startswith("<<HEREDOC_"):
            i += 1
            continue
        argv.append(t)
        i += 1
    while argv and re.match(r"^[A-Za-z_][A-Za-z0-9_]*(\[[^]]*\])?\+?=", argv[0]):
        argv.pop(0)  # leading assignments (their values are checked as text by the gate's mention rule)
    if not argv and not outs and not ins and not here:
        return None
    return SimpleCommand(argv, outs, ins, here)


def _unwrap(sc: SimpleCommand, depth: int, heredoc_bodies: list[str]
            ) -> tuple[list[SimpleCommand], list[str], list[str], list[str]]:
    argv = list(sc.argv)
    via: list[str] = []
    opaque: list[str] = []
    dynamic: list[str] = []
    stdin_code: list[str] = []
    while argv:
        if argv[0] in HEADER_KEYWORDS:
            return [], opaque, dynamic, stdin_code
        if argv[0] in KEYWORDS_DROP:
            argv = argv[1:]
            continue
        if is_dynamic(argv[0]):
            dynamic.append(" ".join(argv))
            return [], opaque, dynamic, stdin_code
        prog = _base(argv[0])
        if prog == "busybox" and len(argv) > 1:
            via.append("busybox")
            argv = argv[1:]
            continue
        if prog in WRAPPERS:
            via.append(prog)
            vflags, npos = WRAPPERS[prog]
            rest = argv[1:]
            while rest and (rest[0].startswith("-") or (prog == "env" and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", rest[0]))):
                flag = rest.pop(0)
                if flag == "--":
                    break
                if prog == "env" and flag in ("-S", "--split-string") and rest:
                    sub = analyze(rest[0], depth + 1)
                    return sub.commands, opaque + sub.opaque, dynamic + sub.dynamic, stdin_code + sub.stdin_code
                if flag in vflags and rest:
                    rest.pop(0)
            argv = rest[npos:]
            continue
        if prog in ("uv", "poetry", "pipenv", "pdm", "hatch", "rye") and len(argv) > 1 and argv[1] == "run":
            via.append(prog)
            rest = argv[2:]
            while rest and rest[0].startswith("-"):
                flag = rest.pop(0)
                if flag in ("--with", "--python", "-p", "--project", "--directory", "--env-file") and rest:
                    rest.pop(0)
            argv = rest
            continue
        if prog in SHELLS:
            rest = argv[1:]
            j = 0
            code = None
            while j < len(rest):
                t = rest[j]
                if t in ("-o", "+o", "-O", "+O") and j + 1 < len(rest):
                    j += 2
                    continue
                if t == "-c" or (t.startswith("-") and not t.startswith("--") and "c" in t[1:]):
                    code = rest[j + 1] if j + 1 < len(rest) else ""
                    break
                if t == "--":
                    j += 1
                    break
                if not t.startswith(("-", "+")):
                    break
                j += 1
            if code is not None:
                sub = analyze(code, depth + 1)
                return sub.commands, opaque + sub.opaque, dynamic + sub.dynamic, stdin_code + sub.stdin_code
            if j < len(rest):  # `sh script args…` — the script is a program like any other
                via.append(prog)
                argv = rest[j:]
                continue
            # program from a here-string/here-document: it is shell code we can parse like any other
            src = sc.herestrings + heredoc_bodies
            if src:
                cmds: list[SimpleCommand] = []
                for s_ in src:
                    sub = analyze(s_, depth + 1)
                    cmds += sub.commands
                    opaque += sub.opaque
                    dynamic += sub.dynamic
                    stdin_code += sub.stdin_code
                return cmds, opaque, dynamic, stdin_code
            # program from a pipe or a redirected file: content unknown to the gate
            if sc.piped_in or sc.redirects_in:
                stdin_code.append(" ".join(argv) + " (stdin)")
            return [], opaque, dynamic, stdin_code
        break
    cmd = SimpleCommand(argv, sc.redirects_out, sc.redirects_in, sc.herestrings, via, sc.piped_in)
    out = [cmd]
    if argv:
        prog = _base(argv[0])
        if prog in INTERPRETERS:
            has_code = False
            for k, t in enumerate(argv[1:], 1):
                if t in ("-c", "-e", "-E", "--eval", "-p", "-r") and k + 1 < len(argv):
                    opaque.append(argv[k + 1])
                    has_code = True
            if prog in ("awk", "gawk", "mawk") and len(argv) > 1:
                opaque.append(" ".join(argv[1:]))
                has_code = True
            script_args = [t for t in argv[1:] if not t.startswith("-")]
            if not has_code and not script_args and not (sc.herestrings or heredoc_bodies) and \
                    (sc.piped_in or sc.redirects_in):
                stdin_code.append(" ".join(argv))  # code arrives through a pipe/file the gate cannot see
            opaque += sc.herestrings + heredoc_bodies  # here-doc code is visible: checked like -c code
        if prog in EXEC_ARG_WRAPPERS:
            opaque.append(" ".join(argv[1:]))
            if prog in ("find", "fd"):
                for k, t in enumerate(argv):
                    if t in ("-exec", "-execdir", "-ok", "-x", "--exec") and k + 1 < len(argv):
                        tail = argv[k + 1:]
                        if tail and tail[-1] in (";", "+", "\\;"):
                            tail = tail[:-1]
                        sub, o2, d2, s2 = _unwrap(SimpleCommand(tail), depth + 1, [])
                        out += sub
                        opaque += o2
                        dynamic += d2
                        stdin_code += s2
            if prog == "xargs":
                k = 1
                while k < len(argv) and argv[k].startswith("-"):
                    k += 2 if argv[k] in ("-I", "-n", "-P", "-L", "-d", "-a", "-E", "-s") else 1
                if k < len(argv):
                    sub, o2, d2, s2 = _unwrap(SimpleCommand(argv[k:]), depth + 1, [])
                    out += sub
                    opaque += o2
                    dynamic += d2
                    stdin_code += s2
    return out, opaque, dynamic, stdin_code
