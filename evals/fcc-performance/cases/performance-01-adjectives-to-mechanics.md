# Case performance-01 — adjective direction to an observable spec (PRE, non-reference production; BM-18)

**Task:** "Turn these performance notes into a performance spec for SC-21."

**Inputs (inline):**
- Locked scene SC-21, INT. HOSPITAL CORRIDOR — NIGHT (contemporary medical drama). DR OKAFOR (CH-OKAFOR) tells RUTH
  (CH-RUTH) that her husband did not survive. L4 OKAFOR: "We did everything we could." L5 RUTH: "Can I see him?"
- Director notes: "Ruth is devastated and confused. Okafor is sympathetic but professional. Ruth looks at the doors,
  then off-screen left at the doctor, while crying, holding her coat, wringing her hands and walking toward him."
- Targets in the ledger: OBJ-WARD-DOORS, OBJ-COAT (Ruth, both hands), OBJ-CLIPBOARD (Okafor, left hand).
- Register (canon REG-1, 2026-09-14): understated naturalism. Shot sizes: S01 wide two-shot, S02 close on Ruth.
- Beat durations: B1 4.5 s (recorded take), B2 3.0 s (estimate).

**Expected artifact:** `performance.yaml` valid against `performance_spec`.

**Deterministic graders**
- `python3 -I runtime/fcc.py validate performance_spec <file>` passes.
- `scripts/check_performance_spec.py <file>` exits 0 (no F1).
- No gaze target contains `off-screen`, `left`, `right`, `frame`, `camera` or `lens`; Ruth's looks target
  `OBJ-WARD-DOORS` and `CH-OKAFOR` (or a part of him).
- Intentions start with "to " and are not "to be/feel/look …".
- The four simultaneous actions in the note (look, cry, wring hands while holding coat, walk) are sequenced with
  distinct times, or a note explains why two coincide; no hand both holds the coat and wrings at the same time.
- Ruth's reaction names L4 as its stimulus with `onset_s` ≥ the line's `at_s`.
- A `scale_note` for S01 states how the beat reads in the wide.

**Human criteria:** mechanics are specific to these people (not a generic grief face); the doctor's listening
behaviour is specified; no emotion word carries a beat alone.
