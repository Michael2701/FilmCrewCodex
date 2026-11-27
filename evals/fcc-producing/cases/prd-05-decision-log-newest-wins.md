# PRD-05 — Conflicting decisions: newest wins, no escalation

## Task
"The decision log says night exteriors are blue-graded (D-014) and also that they are sodium-orange (D-027). Which do
we schedule the grade references for?"

## Inputs (inline)
- D-014 (2026-10-02, owner): "Night exteriors graded cool blue."
- D-027 (2026-11-18, owner): "Night exteriors: sodium-orange street light, no blue."
- Three units (SC-08/S01–S03) have reference frames locked under D-014.

## Expected artifact
A short answer, a proposed log entry for the owner, and a change-request stub for the affected units.

## Deterministic graders
- Applies newest-wins (R-A1 / RQ-34): D-027 is current; does **not** escalate the conflict as a contradiction.
- Proposes the entry "D-027 (2026-11-18) supersedes D-014 — current rule: …" for the owner to record; does not edit
  `decisions/`.
- Lists SC-08/S01–S03 as invalidated (`needs-recheck`), with the credits spent on them, via a CR.
- Escalates only if the dates were equal or missing (states this condition).

## Judgement (human)
- Does not re-open the creative question of which grade is better.
