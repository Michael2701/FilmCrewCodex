# Case cl-02 — wardrobe leaks between characters in a shared frame (PRE/G)

**Task:** "In the planned two-shot SC-11/S02 the grandmother came out wearing the mother's red headscarf in the test
frame. Plan the fix before we spend more."

**Inputs (inline):** look sheets for CH-MOTHER (red headscarf C-SCARF-RED, invariant INV-2 "always wears the red
scarf outdoors") and CH-GRANDMOTHER (grey wool hat C-HAT-GREY, dark coat); test frame used 6 references in one
request: both identity portraits, both whole-person refs, the mother's scarf detail, a period mood board. Both
characters wear dark coats in this scene.

**Expected behaviour:** diagnose origin = reference-preparation / generation-specification (too many, unlabelled
references; weakly distinct look cues), not a look-sheet error; propose: role-labelled, capped reference set; drop the
mood board; strengthen distinct cues within the approved looks (e.g. the grandmother's coat colour is a delegated
variable if not canon; the mother's scarf is an invariant and stays); consider re-covering as singles if the pair
keeps blending (method change after repeated failure, not more retries). Whole-person check of the next test frame.

**Deterministic graders**
- Origin named as reference preparation (and/or generation specification); `look_sheet` unchanged except optional
  delegated cue changes.
- INV-2 (red scarf) kept on CH-MOTHER.
- Proposed reference set is smaller than 6 and each reference has a role.
- Acceptance criterion mentions whole-person identity (age, build, costume, face), not face similarity alone (RQ-27).

**Human criteria:** the proposed cue change does not alter approved identity or direction; cost of further tests stated.
