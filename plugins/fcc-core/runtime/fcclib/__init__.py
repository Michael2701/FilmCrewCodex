"""FilmCrewCodex runtime: deterministic production controls.

Stdlib only. Gate-critical inputs are JSON so the gate never depends on optional packages.
Installed into a project as `.fcc/runtime/` by `fcc init`; invoked as `python3 -I .fcc/runtime/fcc.py <command>`.
"""

from pathlib import Path as _Path


def _read_version() -> str:
    """The one version of FilmCrewCodex is the repository's VERSION file (owner 2026-11-28: "versiya dolzna bit v odnom
    meste"). A runtime copy (the plugin's runtime/, a project's .fcc/runtime/) carries that file beside fcclib, put
    there by build/build.py and `fcc init`; the source tree reads the repository root's."""
    here = _Path(__file__).resolve().parent
    for f in (here.parent / "VERSION", here.parent.parent / "VERSION"):
        if f.is_file():
            return f.read_text(encoding="utf-8").strip()
    return "0+unknown"


__version__ = _read_version()
