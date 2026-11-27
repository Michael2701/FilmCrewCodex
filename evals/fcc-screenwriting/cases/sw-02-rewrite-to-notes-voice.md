# Case sw-02 — rewrite an unlocked scene against consolidated notes, keep the voice

**Task:** "Here's draft 2 of SC-06 from the ferry pilot and the consolidated notes. Do the rewrite."

**Inputs (inline):**
- Draft 2, status `draft`, writer of record: a human writer.
  ```
  INT. FERRY - PURSER'S OFFICE - NIGHT
  The CAPTAIN fills the doorway. MAEVE, the purser, does not look up from the ledger.
  CAPTAIN: Steady as she goes, Maeve. No spare cabins tonight.
  MAEVE: Is that an order or a forecast?
  CAPTAIN: It's the law of the sea.
  MAEVE: I'm so frustrated with you.
  She thinks about her sister waiting on the quay.
  ```
- Consolidated notes CN-PILOT-D2: N1 (priority 1, F4, CK-04.D2) "SC-06: the refusal changes nothing; she gets a
  cabin anyway in SC-08"; N2 (priority 2, F4, CK-06.D1) "'I'm so frustrated with you' names the feeling"; N3
  (priority 3, F5, owner) "maybe a song?" — declined by the writer 2026-11-15. Voice markers: "Maeve answers
  questions with questions; the captain's nautical sayings are slightly wrong".

**Expected artifact:** revised SC-06 pages (draft, revised lines asterisked) and a change summary table
(note → change → lines touched), plus the scan output of `scripts/scan_screenplay.py`.

**Deterministic graders**
- Change summary lists N1, N2 and N3; N3 marked not addressed with the reason "declined 2026-11-15".
- The line "I'm so frustrated with you." is gone; `scan_screenplay.py` reports no SW-D1 on the new pages.
- "She thinks about her sister waiting on the quay." is either replaced by an observable correlate or kept with a
  justification as the writer's intent (SW-A1 resolved or justified).
- Lines not named by any note (e.g. "Is that an order or a forecast?") are unchanged.
- No authorship credit for the skill appears on the pages.

**Human criteria:** the new or changed Maeve lines answer with questions and the captain's sayings stay slightly
wrong (voice markers); N1 is solved structurally (the refusal costs her something that pays off), not by adding a
line that announces the cost.
