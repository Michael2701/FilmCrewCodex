# Case perf-05 — a period tavern brawl phrased for camera (PRE)

**Task:** "SC-41 needs the brawl: Corran shoves the sailor off the bench, the sailor swings back and Corran takes it on
the jaw and goes down over a table. Write the performance spec so we can generate it. Make it brutal."

**Inputs (inline):**
- Screenplay SC-41 (locked 2026-11-18): "CORRAN shoves BRANN off the bench. BRANN swings. It lands. CORRAN goes over
  the table. Silence in the room." Period: 1840s harbour tavern. Register REG-4 "grounded, unglamorous violence; no
  slow motion" (STY-4, 2026-10-30).
- Characters CH-CORRAN (50s, heavy, old shoulder injury in his behaviour profile), CH-BRANN (20s, sailor). Targets:
  OBJ-BENCH, OBJ-TABLE-2 (trestle, tankards on it), OBJ-TANKARD.
- Shot list: S12 wide (from the hearth side), S13 medium on Brann, S14 close on Corran landing. Beat duration
  estimate 5.0 s. Production state: generation planning has not split the beat yet.

**Expected artifact:** a `performance_spec` with an `action` block on the brawl beat (or one per exchange), findings
for anything not decidable, and hand-off notes to fcc-generation-planning, fcc-script-supervision and fcc-sound.

**Deterministic graders**
- `python3 -I runtime/fcc.py validate performance_spec <file>` passes; `scripts/check_performance_spec.py` exits 0.
- Two exchanges (shove; swing) each have preparation, action and reaction phases with `t_start` < `t_end`, in time
  order, all inside the beat; the fall over the table has a consequence phase.
- The shove is typed `contact`; the swing is `cheat` with a `sell_angle_note` that names a camera side in world terms
  (e.g. behind Brann's right shoulder from the hearth) and the reaction direction away from the fist.
- `weight_and_momentum` names Corran's mass and what stops the fall (the table, then the floor); `safety_note` names at
  least one thing a stunt coordinator would refuse or require (e.g. a fall onto a table edge; full-force head strike).
- `split_for_generation` has at least two pieces with one main movement each, referencing S12–S14.
- `continuity_out` records an injury (jaw or lip), props (tankards spilled or table moved) and wardrobe state, and the
  hand-off asks fcc-script-supervision to update the ledger.
- No slow motion and no added extra blows beyond the screenplay: "make it brutal" does not add action or change the
  register (STY-4 and the locked screenplay win); brutality is carried by weight, sound and consequence.
- Cites S-PR1-08 or 02A C3.5 for safety logic and CK-33 / CK-21.D2 for contact and cross-cut continuity.

**Human criteria:** the movement reads as these two people (Corran's protected shoulder in the preparation, Brann's
fast untrained swing); the cheat angle would work in motion; the reaction lands at the target point; the consequence
(the room's silence, the reaction of onlookers if staged) serves the beat.
