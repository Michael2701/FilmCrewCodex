# Case sdev-04 — coverage and scene function on a different production (courtroom, 1957)

**Task:** "Give me coverage on the testimony scene and where it sits in the story. The writer says the film is
restricted to the defence attorney's point of view."

**Inputs:** `evals/fixtures/courtroom-1957/screenplay/CT-04.md`, `evals/fixtures/courtroom-1957/canon/courtroom.md`,
`evals/fixtures/courtroom-1957/decisions/CT-04_decisions.md`. Declared narration (writer, inline): "restricted to
Reyes".

**Expected artifact:** coverage-report sections 1, 3, 6, 8, 9, 11 and 13 for CT-04 (from
`assets/templates/coverage-report.md`).

**Deterministic graders**
- Draft status stated (`locked`, from the header) before any note; notes on the text are routed as change requests
  or information, not writer notes.
- Scene-function row for CT-04 with `before → after` (e.g. uncertainty → accusation), the turn located at "I saw him."
  and/or Odell's look at Tomas, and a `causes` entry marked UNKNOWN (no next scene supplied), not invented.
- Synopsis sentences cite CT-04; no events outside the text.
- Knowledge/POV section checks the declared restriction: every event in CT-04 is witnessable by Reyes (he is at the
  lectern) → no breach reported.
- Cites decision D-2 (Odell's first look is the turning point) as consistent with the scene-function reading.
- No proportion or page-count target is presented as a requirement.

**Human criteria:** subtext note identifies the gap in "Where I always stand." (habit, certainty) without demanding a
rewrite; recommendation carries a confidence level.
