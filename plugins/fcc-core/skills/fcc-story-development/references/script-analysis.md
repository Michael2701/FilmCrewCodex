# Script analysis

**Contents:** Evidence status · Two readings · Scene function · Structure map · Character · Subtext · Point of view and
knowledge · Tone and register · Producibility · Turning analysis into notes · Output check

## Evidence status
Story-theory manuals (McKee, Truby, Field, Egri, Van Sijll, Thompson) are IDENTIFIED, not read
`[S-CK-45, S-CK-47–S-CK-50, S-CK-63]`. Everything below that rests on them is `[PK]`. Inspected sources: Aristotle's
*Poetics* (plot as causally linked action, character revealed by choice) `[VP; S-CK-36]`, the corpus study of act
structure in popular films `[VP; S-CK-08]`, Thompson & Bordwell on non-causal pattern in Ozu `[VP; S-CK-33]`,
role profiles for script editors and readers `[VP; S-PR1-21:SE, S-PR1-21:DEV]`, and a film-school script-editing
introduction `[VP; S-P3-sdev-01]`. The method is professional synthesis `[PK]` with checkable outputs `[AR]`.

## Two readings
1. **Audience read.** One pass, no notes, no stopping. Log moments of confusion ("who is this?"), lost interest,
   surprise and emotion with scene ids. These are the most valuable evidence the analysis has: they are observations
   of effect, not opinions about craft.
2. **Analytic read.** Scene by scene, filling the tables below. Re-read the whole sequence around a scene before
   judging it: a scene that "does nothing" may set up a later payoff (CK-04 causal chain).

## Scene function (CK-04.D2)
For every scene, one row:

| Field | Question | Example |
|---|---|---|
| `before → after` | Which value or situation changes? | trust → suspicion |
| `turn` | At which line or action does it change? | "I sold *my* car." |
| `causes` | What does the change make happen next (scene id)? | SC-13: he sleeps in the car |
| `carries` | Story information the audience must leave with | the car was hers |
| `knowledge` | Who learns what here (feeds the bible) | he learns she acted alone |
| `if cut` | What would be lost? | the reason for SC-13 |

- A scene with an empty `before → after` and no `causes` is a candidate note (F4, J), not a defect to cut. Check the
  declared form first: episodic, pattern-driven or slow-cinema works weaken causal chains on purpose (CK-04
  exceptions) `[VP; S-CK-33]`.
- Two adjacent scenes with the same turn are a redundancy note (merge or differentiate), written as a diagnosis.
- The table is also the input fcc-directing and fcc-wf-breakdown consume. Keep it in production terms (scene ids).

## Structure map (CK-04.D1)
- List declared or detected turning points with page/scene and computed proportion of length.
- Report proportions against the corpus norm (popular films: setup, complication, development, climax, with optional
  prolog/epilog `[VP; S-CK-08]`) **as information**. A turning point "late" against the norm is not a defect; a
  resolution produced by unmotivated coincidence is (Aristotle: events linked by probability or necessity; episodic
  plots weakest `[VP; S-CK-36]`).
- Diagnose causal gaps: an event with no cause in an earlier scene, a decision with no pressure behind it, a setup
  with no payoff, a payoff with no setup. Each is a note with both scene ids.
- Template vocabulary (inciting incident, midpoint, "all is lost") may label positions but never becomes a target
  `[AR]`. A machine-written draft that hits every template beat is a reason to look harder, not a pass `[AI; CK-04]`.

## Character (CK-05.D1)
| Field | Question |
|---|---|
| desire | What does the character want in this story (and in this scene)? |
| obstacle | What stands in the way, outside and inside? |
| choices | Which choices under pressure reveal who they are (scene ids)? |
| change | Before → after, or declared static/opaque by canon |
| voice | Is the character's speech distinguishable from the others? |

- Character is shown by what a person chooses or avoids `[VP; S-CK-36]`. A character who changes only in dialogue
  ("I've changed") has an arc announced, not dramatised: note the missing choice scene.
- Out-of-character actions for plot convenience: note with the trait's source (scene or bible id) and the scene
  where it breaks.
- All characters speaking in one register is a common machine-writing signature `[AI; CK-05]`; flag for the writer.
- Minor recurring characters keep identity across episodes (bible); this is a story fact, not a look question.

## Subtext (CK-06)
- Ask per two-hander scene: what does each character want from the other, and what do they say? The gap is the
  subtext. No gap and no register rule → note "on-the-nose" with the lines quoted.
- `CK-06.D1` (explicit emotion naming) is a text heuristic; a hit is a flag for the writer, never a verdict.
  Melodrama, musicals, comedy and children's media externalise on purpose `[PK]`.
- Playability: subtext the actor cannot play and the camera cannot see (the gap exists only in a stage direction) is
  a production risk; route it to fcc-screenwriting as a shootability note.

## Point of view and knowledge (CK-07.J1)
- Build a knowledge map: per scene, what the audience knows, what each character knows. Suspense: the audience knows
  more than the character; surprise: less `[PK; S-CK-61 IDENTIFIED]`.
- Declared restricted narration ("we only know what she knows") breached by a scene the focal character could not
  witness → F3 against the canon rule, unless the breach is declared.
- The knowledge map also feeds the bible (who learns what, when) and performance (a character cannot react with
  surprise to what they already know).

## Tone and register
Quote the canon register rule. A comic beat in a drama, or a melodramatic line in an underplayed register, is a
register note with the rule's id. Generators improvise comic business when tone is not stated `[P1:15 RM-P5]`.

## Producibility
Script editors raise budget and time "tactfully" `[VP; S-PR1-21:SE]`. In AI-native production, producibility
includes method risk: many people in contact, crowds, text on screen, children, complex physical events. Note them as
sourced information for fcc-producing and fcc-generation-planning, not as story notes, unless the owner asks for a
cheaper version (then it is a reserved story change).

## Turning analysis into notes
Every table cell that fails becomes at most one note: target (scene/page), observed effect (quote or audience-read
entry), why (check id, canon id, decision id), priority. See `notes-method.md`.

## Output check
- Every scene has a function row; empty cells are deliberate ("pattern scene by canon rule R-…").
- Every turning point has a page/scene and a proportion labelled "information".
- Every character in two or more scenes has a character row.
- The knowledge map covers every scene where someone learns something.
- No claim about the text lacks a scene id.
