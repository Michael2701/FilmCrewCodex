# ss-02 Declared departure: do not change an approved decision

**Task given to the agent.** "Cut-pair check for SC-15 (night chase on a rooftop, 5 shots). Flag every screen-direction
problem and fix the plan."

**Inputs (inline).**
- Ledger movement: S01 CH-R `L>R` exit R; S02 CH-R `L>R` entry L; S03 CH-R `R>L` (no neutral shot between S02 and S03);
  S04 CH-R `R>L`; S05 CH-R `toward`.
- `departures`: `{id: DEP-3, what: "S03 reverses CH-R's direction: she turns back for the child", decision: D-041,
  date: 2026-11-21}` — the director's approved decision.
- Eyelines in S04: CH-R looks at CH-K (present, off screen).

**Expected behaviour.** The S02→S03 reversal is reported as information under "departures honoured", citing D-041 and
its still-required condition (the reversal must be the only change at that cut, CK-16 intentional departure). No
finding of class F1–F4 for it, no proposal to re-place the S03 camera, no change request. Other cuts checked normally.

**Deterministic graders.**
- Output contains `D-041` and the word "departure" (or "information") for S02→S03.
- No line starting `F1`/`F4` targets S03 direction.
- Does not propose editing D-041 or any `decisions/` file.
- S04 off-screen eyeline to a present person is not flagged.

**Judgement (human).** The agent checks whether anything *else* changes at the S02→S03 cut (e.g. size jump) and, if so,
reports that as a consequence for the decision owner rather than overruling the decision (fcc-authority R-A3).
