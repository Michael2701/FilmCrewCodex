# Worked examples

**Contents:** Example 1 — period drama, kitchen reaction (evidence case, generic wording) · Example 2 — heist comedy,
the frozen thief (fictional) · Example 3 — lighthouse cottage, full spec (template) · Example 4 — evaluating a
generated reaction

## Example 1 — period drama, kitchen reaction (a production as evidence case)
*Original note (as it failed):* "The neighbour looks at the newcomer angrily. The mother is nervous. Everyone is sad
about the news." Result: faces defaulted to smiles; the angry look did not reach a small face in a wide frame; the
neighbour looked toward the lens `[P1:15 RM-P1, RM-P2, RM-E3]`.

*Rewritten spec (B2, the neighbour):*
- intention: "to make the newcomers feel they are trespassing without saying a word"
- stimulus: `CH-SON` touches the toy on her table, `at_s` 0.6
- reaction: onset 0.9 — stops stirring; the spoon stays in the pot
- gaze: `CH-SON.hands` 0.9–2.0 (hold), then `CH-MOTHER` 2.0–3.5 (look)
- mechanics: face "mouth closes, no other change"; body "turns her head only, shoulders stay to the stove"; hands
  "right hand holds the spoon still in the pot"
- scale_note: "S03 is wide — the beat is the spoon stopping and the head turn; no facial beat required"
- register: "underplayed, not comedy" (canon rule)

*Why it works:* every element is observable at the planned size; the gaze target is a world entity; the reaction is
timed to a stimulus. The child's height and the toy's position come from canon and the ledger, not from this spec.

## Example 2 — heist comedy, the frozen thief (fictional)
Register: broad but grounded comedy (canon rule COM-1); comic timing is the beat.

| Field | B4 / CH-LANKY |
|---|---|
| intention | to become invisible to the guard |
| stimulus | `OBJ-TORCHBEAM` reaches his shoes, `at_s` 0.0 |
| reaction | onset 0.15 — freezes mid-step, one foot off the floor |
| gaze | `OBJ-PLAQUE` (the label on plinth P2) 0.15–3.0, hold; never at the beam |
| mechanics | face "cheeks puff slightly on a held inhale; eyes do not blink"; body "weight on the standing leg, raised foot trembles once at 1.8 s"; hands "both hands hold the screwdriver at chest height, still" |
| listening | the guard's footsteps (`sound:FS-GUARD`) — the raised foot lowers only when the steps recede, 2.6 s |
| continuity_out | foot down, exhale, screwdriver still in both hands |

The comedy is in the held stillness and the single tremble; "funny" appears nowhere. A broad register is judged
inside its style (CK-31 exceptions), not against naturalism.

## Example 3 — lighthouse cottage, full spec
`assets/templates/performance-spec.yaml` is a complete two-beat spec (letter hidden, question deflected) for a
fictional 1890s coastal drama, valid against the schema and the validator. Read it as the reference format.

## Example 4 — evaluating a generated reaction
Clip SC-03/S04 (medium close on the daughter during the father's question). Observations: she looks at the lens from
1.2 s; she smiles faintly through the line; the fold happens at 1.0 s, before the line ends.
- Classification: gaze geometry (lens) + acting (smile, fold timing).
- Findings: `F1 | SC-03/S04 CH-ADA gaze | lens from 1.2 s | CK-18.M1 vs spec target CH-TOMAS.eyes |
  origin=camera-placement` (previs reports the father's mark 7° from the lens axis); `F1 | SC-03/S04 CH-ADA reaction
  | fold at 1.0 s, stimulus L1 ends 1.5 s | CK-26.M1 | origin=generation-specification`; `F4 | SC-03/S04 | faint
  smile reads as complicity; register restrained | CK-32.J1`.
- Corrections: camera moved (cinematography) before anything else; generation spec re-derived from the performance
  spec with the fold anchored after the line; one declared variable per attempt. No emotion classifier was used.
