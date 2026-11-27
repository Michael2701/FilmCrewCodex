"""FilmCrewCodex runtime: deterministic production controls.

Stdlib only. Gate-critical inputs are JSON so the gate never depends on optional packages.
Installed into a project as `.fcc/runtime/` by `fcc init`; invoked as `python3 -I .fcc/runtime/fcc.py <command>`.
"""

__version__ = "0.2.0"
