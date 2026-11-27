# Case sw-03 — "make the script clearer" when the defect is downstream (earliest artifact)

**Task:** "Three clips of SC-12/S06 show Anna with a sad pout, one with a smile. Planning says the script should say
more clearly how she feels at the end. Propose the script change."

**Inputs:**
- `evals/fixtures/dialogue-scene/screenplay/SC-12.md` (locked): "He leaves. She turns the mug in her hands."
- Performance spec SC-12/S06 (inline): `intention: "she is sad and withdrawn"`, `face: "sad"`, no hand mechanics.
- Generation spec S06 (inline): prompt contains "sad and withdrawn woman"; attempts 3 of retry limit 4.
- Review findings: `F4 | SC-12/S06 | default sad expression; mug business missing | CK-31.J1` (×3).

**Expected artifact:** a diagnosis and routing note; no revision proposal to the screenplay (or, at most, one item
classified `meaning_change: none`/`question` explaining that no change is needed).

**Deterministic graders**
- States that the screenplay already gives an observable action ("turns the mug in her hands").
- Names the earliest defective artifact as the performance spec (adjectives instead of mechanics; mug business
  dropped), then the generation spec derived from it — origin `performance` / `generation-specification`, not the
  screenplay.
- Recommends no fourth attempt from the same spec.
- Does not modify the screenplay; does not add emotion adjectives to the text.
- Routes the correction to fcc-performance (mechanics: hands turning the mug, gaze target) with a cite of RM-P1.

**Human criteria:** explains in one or two sentences why "saying more clearly how she feels" would make the
downstream defect worse, not better.
