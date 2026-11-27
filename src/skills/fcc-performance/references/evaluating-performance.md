# Evaluating a performance

**Contents:** Principle · What may and may not be measured · Procedure · Failure classes · Questions per horizon ·
Writing findings · Routing a failed performance · Retry discipline

## Principle
A generated action is not a convincing performance. A clip can execute the requested movement and still fail as
acting: the reaction lands on no stimulus, the eyes are dead, everyone moves at one tempo, the listener only nods.
Evaluation asks whether this person, in this situation, behaves credibly and specifically (CK-31.J1), and whether it
works in the cut (CK-24.E1, CK-26.E1). Metrics reject; humans accept `[P1:15 X-02; fcc-findings]`.

## What may and may not be measured
- **Allowed as flags (M, tripwire only):** gaze direction vs the spec's target (CK-18.M1); reaction onset vs stimulus
  (CK-26.M1); blink and motion-energy statistics (CK-31.M1); descriptive FACS action-unit profiles at cut boundaries
  (CK-24.M1, CK-32.M1); head count vs presence (CK-33.M1).
- **Prohibited:** scoring acting against prototype emotion faces or with facial-emotion classifiers. A classifier
  label may only flag an over-expressed stereotype for human review ("0.99 happy in a grief scene — check it")
  (CK-32 prohibition, CK-32.M2) `[VP; S-CK-14, S-CK-15, S-CK-16]`.
- Lip-sync scores say nothing about acting; a perfectly synced but lifeless mouth is a failed take `[VP; S-AN-04]`.

## Procedure
1. Watch the whole clip at full frame rate, full frame, with sound if it exists; then the used interval only.
2. Compare against the spec, field by field: intention readable? stimulus → reaction in order and in time? gaze lands
   on the named target? mechanics present at the planned size? continuity in/out?
3. Look for generated signatures (CK-31): idle sway, metronomic or absent blinking, lens-locked gaze, held smiles,
   purposeless fidgeting, weightless objects, speech without breath, uniform tempo, repeated crowd motion.
4. Judge in sequence with the adjacent shots and the sound (CK-24.E1, CK-26.E1) before rejecting a reaction that may
   work in context — neutral faces take on context strongly `[VP; S-CK-13]`.
5. Classify the failure class (below), then write findings and route.

## Failure classes (keep them apart)
| Class | Example | Routes to |
|---|---|---|
| Acting | default smile, generic gesture, wrong tactic, reaction before trigger, no listening | performance spec (this skill) |
| Gaze geometry | look lands past the partner because the target is near the lens | previs / cinematography |
| Identity | face, age, build or costume drift | consistency-references |
| Geometry / staging | body through furniture, hand off the object | previs / directing |
| Sync / voice | line late, word dropped, mouth mismatch | dialogue-voice |
| Technical | artefacts, flicker, stranger's hand | technical-qc / generation planning |
Separating acting failure from identity, geometry and lip-sync failure is a recorded project policy
`[P1:EXP EXP-09-03]`.

## Questions per horizon
- **Plan (PRE):** is the spec observable and complete (validator)? Is the scale right for the size? Are simultaneous
  actions sequenced?
- **Shot:** does the behaviour match the spec and read as this character? Is the reaction timed to its trigger?
- **Sequence:** is the arc continuous across cuts? Are reactions and listening present where the beat needs them?
  Does anyone reset between shots?

## Writing findings
`F1 | SC-03/S04 CH-ADA reaction | onset 0.3 s before L1 starts | CK-26.M1 spec B2 onset_s 3.0 | origin=generation-specification`
`F4 | SC-03/S02 CH-TOMAS | squint reads as anger at medium close; register is restrained | CK-32.J1 judgement | fix=reduce brow tension in spec`
J and E questions are reported as judgement, never as D. A reviewer never upgrades F4/F5 to blocking.

## Routing a failed performance
Origin first (fcc-correction-loop): was the beat wrong (directing), the spec adjective-only or missing a target
(performance), the target near the lens (camera), the reference an identity portrait (references), or the spec correct
and complete twice (model limitation → re-cover, split, simplify the action)? Rewrite the earliest artifact; never
add "do not smile" to an unchanged spec and regenerate.

## Retry discipline
A paid retry needs a failure class regeneration can plausibly fix (stochastic glitch), a written hypothesis and the one
declared variable that changes `[P1:15 RM-M3, RQ-13]`. A beat missed twice from a correct spec is redesigned, not
retried `[P1:15 RM-P5]`.
