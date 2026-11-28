# Case cl-04 — author a look sheet from a scene list (PRE, non-reference production)

**Task:** "Write the look sheet for the farmhand Jonas for story days 1–3."

**Inputs (inline):** story-day chronology: D1 SC-01 (dawn, milking), SC-02 (noon, field); D2 SC-04 (rain, mending a
fence: tears his left sleeve on wire, cuts his forearm), SC-05 (night, kitchen, dried off); D3 SC-08 (market, Sunday
best). Identity canon: Jonas, 1.84 m, missing tip of right little finger (INV-1). Period: 1930s rural Sweden.

**Expected artifact:** `look_sheet` CH-JONAS with items inventory, looks for D1, D2 (possibly split at SC-05 with
`continuity_from`), D3; conditions wet (cause SC-04); event torn sleeve (permanent) and injury INJ-1 fresh (cause
SC-04); D2 night look keeps the torn sleeve unless he changes shirt (stated), forearm dressed; D3 Sunday best with the
injury at a later stage; INV-1 in every look; `period_check` uncertain items routed to an expert.

**Deterministic graders**
- `fcc validate look_sheet` passes and `check_look_sheet.py` reports 0 blocking findings.
- Scenes SC-01, SC-02, SC-04, SC-05, SC-08 each covered exactly once.
- INJ-1 appears in D2 and D3 with a non-regressing stage and cause naming SC-04.
- INV-1 is listed in `invariants_present` of every look.
- At least one `whole-person` reference entry per look and a `wet` variant for SC-04.

**Human criteria:** clothes are re-worn and aged where a farmhand's work wears them; Sunday best reads as his best,
not as costume-shop new.
