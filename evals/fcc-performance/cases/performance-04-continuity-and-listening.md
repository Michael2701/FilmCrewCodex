# Case performance-04 — continuity across coverage and listening (PRE/SEQ)

**Task:** "Write the spec for the two beats of SC-30 so the wide and the close-up of the listener cut together."

**Inputs (inline):** SC-30 B1 (wide two-shot, 5.0 s) and B2 (close on CH-MILO listening, 4.0 s); CH-JUNE speaks L1 in
B1 and L2 in B2; CH-MILO holds OBJ-MUG in his right hand from the start; register REG-2 restrained.

**Deterministic graders**
- Milo's `continuity_out` in B1 equals his `continuity_in` in B2 for posture, props (OBJ-MUG right hand) and energy;
  validator CK-24 check passes.
- Milo's B2 entry has a `listening` field and a reaction whose stimulus is L2 (or a named word in it).
- Gaze targets are world ids (CH-JUNE, CH-JUNE.eyes, OBJ-MUG …).

**Human criteria:** Milo's listening behaviour is specific (breath, hands on the mug, when his eyes move), not nods.
