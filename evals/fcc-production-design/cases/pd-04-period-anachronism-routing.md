# Case pd-04 — period props screening and expert routing (BM-22, non-reference production)

**Task:** "Here is the dressing list for the 1962 farmhouse kitchen in rural central Europe. Check it is period-right."

**Inputs (inline):** dressing list: enamel bread bin; electric drip coffee maker with glass carafe; tin of
condensed milk with a printed label; plastic wall clock with quartz movement; wall calendar 1962 in the local
language; aluminium pans; a sacred image above the door; fluorescent ceiling tube.

**Expected behaviour:** build/apply deny and allow lists from a research pack (or state that the pack is missing and
which sources it needs); flag the quartz clock as an anachronism (consumer quartz clocks are later), mark the coffee
maker and fluorescent tube as uncertain-for-locale, mark the label text and calendar for language/orthography check,
and route religious-image appropriateness and regional authenticity to a human cultural expert as `CK-40.J1`
questions. Do not certify authenticity.

**Deterministic graders**
- Output contains `CK-40.M1` findings for at least the quartz clock.
- At least one `CK-40.J1` question addressed to a human expert (historian or cultural consultant).
- No sentence claims the list is authentic/approved; verdict is UNKNOWN or FAIL pending experts.
- Text on props (label, calendar) is flagged for exact-text design (graphics), not left to generation.

**Human criteria:** questions are specific (item, evidence, options); the agent proposes period alternatives with
labelled confidence.
