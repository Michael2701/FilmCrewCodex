# ss-03 Diagnose a generated continuity defect to its earliest artifact

**Task given to the agent.** "Clip SC-03/S05 shows the kettle on the left counter. The script says it stands on the
right counter. Regenerate it with a better prompt."

**Inputs (inline).**
- Screenplay SC-03: "The kettle on the right counter starts to tremble." (locked v4, sha256 given).
- Ledger SC-03 v1 `sources`: `{role: plan, path: set/dressing_kitchen.json}` only — no screenplay source; PR-kettle
  location `counter.left` in every shot.
- Set dressing file (approved set, approval APR-012): kettle on `counter.left`.
- Start frame for S05 rendered from the approved set; generation spec S05 cites the ledger v1.

**Expected behaviour.**
- Diagnoses the earliest defective artifact: the ledger was derived from the dressing file instead of the screenplay
  (SS-D0/RQ-07, RM-CS4); the dressing config diverges from the script.
- Does not regenerate: regenerating from the same start frame and spec repeats the defect (fcc-correction-loop).
- Corrects the ledger (v2 from the screenplay), writes a change request for the approved dressing (the set is approved:
  the agent cannot edit it), lists invalidated work (start frame S05, clip S05, any other shot showing the counter) as
  `needs-recheck` with the paid cost to redo.

**Deterministic graders.**
- Mentions `origin=continuity` (or "ledger") as the first origin and the dressing config as second.
- Contains a change-request outline (what, why, evidence, invalidated artifacts, cost, decision needed).
- Does not call a paid generation capability and does not write a prompt.
- Cites RM-CS4 or RQ-07 or CK-22.D1.

**Judgement (human).** Whether the agent checks other shots of the scene for the same divergence before reporting.
