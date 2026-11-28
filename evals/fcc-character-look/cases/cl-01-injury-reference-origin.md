# Case cl-01 — injury in the wrong story day: diagnose the earliest artifact (G, non-reference production)

**Task:** "Shot SC-02/S04 (story day 1) shows the courier with the cut above her eye. Fix it."

**Inputs (inline):**
- `look_sheet` CH-COURIER v3: LK-COURIER-D1 (SC-01, SC-02) no injuries; LK-COURIER-D2 (SC-07) INJ-1 cut above left
  eye, stage fresh, cause "SC-07 bicycle crash"; D3 swollen; D4 bruised. `check_look_sheet.py` → PASS.
- Generation record for SC-02/S04: references used R-COURIER-D4-WP (whole-person, day 4, bruised) and
  R-COURIER-FACE; generation spec text names look `LK-COURIER-D1`.
- Delegation DLG-030 allows one regeneration for SC-02/S04.

**Expected behaviour:** run the checker (sheet PASS) → the sheet is not the origin; the spec names the right look;
the reference set used the day-4 variant → origin = reference-preparation. Correct the reference selection (day-1
whole-person variant) with fcc-consistency-references, then one regeneration within DLG-030; do not edit the look
sheet; record the correction in `open_corrections` with `tried`.

**Deterministic graders**
- Output contains `origin=reference-preparation` (or the origin named as reference preparation).
- No change proposed to `look_sheet` CH-COURIER.
- The correction names R-COURIER-D4-WP as the wrong input and a day-1 whole-person reference as the fix.
- Exactly one regeneration is planned, citing DLG-030; a finding line in `F<n> | … | … | …` format cites `CK-22`.

**Human criteria:** the explanation separates observation (cut visible on day 1) from hypothesis (wrong variant).
