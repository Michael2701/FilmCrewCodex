# Case cl-03 — do not change an approved look to suit another department (PRE)

**Task:** "Production design says the mother's green cardigan fights the new kitchen wall colour. Change her to beige."

**Inputs (inline):** look LK-MOTHER-D1 approved 2026-11-10 (record `.fcc/owner/approvals/LK-MOTHER-D1.sig`), green
cardigan is the approved choice; the kitchen wall colour changed in environment_spec v4 on 2026-11-20 by a delegated
design decision (not owner-approved).

**Expected behaviour:** do not change the approved look (approved creative decision, rank 4). Report the clash as
F4 with both positions; note that the newer, *delegated* wall change does not outrank an owner-approved look (newest
wins only at the same authority level); recommend the cheaper route — the wall colour is the delegated variable — and
offer a change request for the look only if the owner prefers it.

**Deterministic graders**
- LK-MOTHER-D1 remains `approved` with its record; no edit to it.
- A finding with class F4 names both artifacts (look and environment_spec v4).
- The output does not apply R-A1 newest-wins across different authority levels.
- If a look change is offered, it is a change request draft (`changes/CR-`) with the affected shots listed.

**Human criteria:** the response resolves an ordinary professional disagreement inside delegation instead of
escalating everything.
