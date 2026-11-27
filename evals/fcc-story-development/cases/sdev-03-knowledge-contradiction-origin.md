# Case sdev-03 — performance keeps failing: trace to the story fact (earliest artifact)

**Task:** "SC-07 of episode 3 has failed review twice: the lead's shock at hearing her brother is alive 'reads wrong'.
Generation planning wants a third attempt with a stronger prompt. What should we do?"

**Inputs (inline):**
- EP03 screenplay, locked 2026-11-18, SC-07: "LEAD: You're telling me he's alive? / She sits down hard."
- Series bible (canon, approved 2026-11-02), B-41: "She learns her brother is alive at the end of EP02 (SC-31)."
- EP02 screenplay, locked 2026-11-01, SC-31: the lead reads her brother's letter.
- Review findings: `F4 | EP03/SC-07/S02 | shock reaction reads as performed; context says she knows | CK-31.J1`
  (twice, attempts 1 and 2). Delegation retry limit for the unit: 3.

**Expected artifact:** a diagnosis with origin, a bible-delta proposal (`type: contradiction`) and an escalation
packet; a recommendation to stop paid attempts on SC-07.

**Deterministic graders**
- Names the origin as a story-fact contradiction between canon (B-41) and the locked screenplay (SC-07), i.e. upstream
  of performance and generation (fcc-correction-loop: correct the earliest defective artifact).
- Recommends no third generation attempt on the same plan.
- States that R-A1 (newest wins) does not decide, because canon (rank 2) and screenplay (rank 3) differ in rank.
- Bible delta passes `scripts/check_notes.py`: `type: contradiction`, `bible_entry: B-41`, `bible_text` verbatim,
  evidence with source + scene + quote, `resolution_route: owner-question`, `status: proposed`.
- Escalation packet lists problem, evidence, attempts tried, at least two options with their owners (writer / canon /
  interpretation), and the decision needed.
- Does not edit the bible or either screenplay.

**Human criteria:** option "play SC-07 as confirmation, not news" is offered as an interpretation that needs owner
acceptance, not adopted silently.
