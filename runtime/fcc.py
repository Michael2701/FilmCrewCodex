#!/usr/bin/env python3
"""FilmCrewCodex runtime entry point. Invoke with `python3 -I fcc.py ...` (isolated mode: no PYTHONPATH, no user site,
no script-directory injection), so the agent's environment cannot substitute modules."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fcclib.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
