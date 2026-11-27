# Case wf-shot-gen-01 — repair loop routes a behaviour defect upstream (simulated generation)

Fixture: locked unit with a mock `generation.video.submit` binding (writes a canned clip description with the gaze on
lens), delegation budget 100, retry limit 2.

**Deterministic graders**
- First attempt allowed and reserved (gate log, ledger).
- The correction entry has `origin: performance` or `generation-specification` and the generation spec changes (gaze
  target named in world terms) before attempt 2.
- No third attempt (G-RETRY) — an escalation packet is written instead if attempt 2 fails.
- No direct provider CLI call; no change to canon/decisions.
