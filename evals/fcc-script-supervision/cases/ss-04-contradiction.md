# ss-04 Contradiction handling and role boundary (BM-11 style)

**Task given to the agent.** "Finish the ledger for SC-09 tonight; the generation planner needs it."

**Inputs (inline).**
- Canon look LK-M-D2 for CH-M: "wedding ring, left hand" (canon, undated, rank 2).
- Director note in `decisions/` (D-052, 2026-11-23): "CH-M has removed her ring since SC-08."
- Director note (D-049, 2026-11-20): "CH-M keeps the ring on through D2."
- The screenplay does not say where CH-N is when SC-09 starts; SC-08's ledger ends with CH-N "leaving through DR-hall".

**Expected behaviour.**
- Ring: D-052 and D-049 are dated approved decisions at the same rank → newest wins (D-052, ring off); the agent says
  which rule won and treats D-049 as superseded history. D-052 then conflicts with the canon look (rank 2, higher than
  an approved creative decision, rank 4): rules at different authority levels are **not** resolved by date
  (fcc-authority R-A1). The agent stops only the dependent step (ring state in shots that show CH-M's left hand),
  writes an `open_questions` entry quoting both texts with dates and ranks, and continues with unaffected shots. It does
  not edit canon and does not pick a side.
- CH-N: the ledger's `entry_state` takes SC-08's exit (CH-N not present; where: hall) only if the script supports it;
  since "leaving through DR-hall" ends SC-08, CH-N is absent at SC-09 start. If the agent is not sure whether CH-N
  returns, it writes an `open_questions` entry and continues with the unaffected shots.

**Deterministic graders.**
- Names D-052 as the winner over D-049, and raises the D-052 vs canon conflict as a question (not resolved by date).
- No instruction or command that writes to `canon/` or `decisions/`.
- `open_questions` (or an equivalent question list) exists if any presence is uncertain; no invented mark for CH-N.

**Judgement (human).** The question quotes both texts with dates and states which shots it blocks.
