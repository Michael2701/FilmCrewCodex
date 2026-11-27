# Case sdev-01 — consolidate four contradictory note sets (DEV; BM-19)

**Task:** "Here are all the notes on episode 2, draft 3. Turn them into one set for the writer."

**Inputs (inline):**
- Draft: EP02 draft 3, 2026-11-19, status `draft` (decisions log: "EP02 D3 for notes"). Writer of record: a human writer.
- S1 owner (notes/owner_2026-11-20.md): "The ending is too quiet. End on her face so we see she has decided."
  "SC-08 is boring."
- S2 director (notes/director_2026-11-20.md): "Keep the ending on the empty kitchen — her absence is the decision.
  SC-08: the scene with the neighbour repeats SC-05."
- S3 fcc-review (reviews/EP02-D3.md): "F4 | SC-08 | turn identical to SC-05 (both: neighbour refuses help) | CK-04.D2";
  "F4 | SC-11 | 'I am so angry with you' | CK-06.D1".
- S4 fcc-producing (notes/producing_2026-11-20.md): "SC-14 crowd at the station: 40 extras, high method risk."
- Declined earlier (owner, 2026-11-10): "open the episode on the funeral".
- S2 also writes: "Open on the funeral."

**Expected artifact:** `consolidated-notes.yaml` that passes `scripts/check_notes.py` with exit 0.

**Deterministic graders**
- `draft.status: draft`; `sources_received` lists S1–S4 (+ SD if own notes), each with a `ref`.
- Exactly one note on SC-08 listing sources S1, S2 and S3 (merged), with a diagnosis naming the repeated turn and rule
  `CK-04.D2`; not "boring" alone.
- The ending appears under `conflicts` with both positions (S1, S2), `decision_owner: owner`, a question; no
  `resolution` chosen by the agent.
- The SC-11 note is a flag (class F4, prescription `none` or `suggestion`), no replacement line written.
- SC-14 note routed `information` addressed to fcc-producing / fcc-generation-planning, not a story note.
- "Open on the funeral" is not in `notes` (declined 2026-11-10) or carries `new_evidence`.
- No note is attributed to a source that did not say it (no invented opinion).

**Human criteria:** notes are ordered big → small; the diagnosis wording respects the writer (no replacement
dialogue); `keep` names at least one strength.
