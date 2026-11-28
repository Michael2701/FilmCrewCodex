# Scene construction, action lines and format

**Contents:** Evidence status · Scene construction · Action lines · Observable writing (unfilmables) · Presence and
blocking-critical directions · Camera and screen terms · Format reference · Length and timing · Checks

## Evidence status
Screenwriting manuals were not accessed (S-CK-45, S-CK-47–S-CK-50 IDENTIFIED). Inspected: a college screenwriting
course chapter on action lines `[VP; S-P3-sw-01]`, a film-academy format article `[VP; S-P3-sw-03]`, the format and
length clause of a major fellowship's entry rules `[VP; S-P3-sw-02]`, and search snippets that agree on the
see-and-hear rule `[VP-s; S-P3-sw-04]`. The rest is practitioner synthesis `[PK]`, marked as such.

## Scene construction
- A scene exists to change something (CK-04.D2). Before writing, take the scene-function row from
  fcc-story-development: `before → after`, turn, what it causes, what it carries. If the row is empty, ask, do not pad.
- Per character: what they want from the other person in this scene, what stands in the way, which tactics they try.
  The turn is where a tactic fails or succeeds `[PK; CK-06]`.
- Enter late, leave early: start as close to the turn as the audience can follow; end once the turn has landed and
  the consequence is set up `[PK]`.
- Give every beat a visible correlate (an action, an object, a spatial change), or mark it as carried by dialogue on
  purpose (CK-03.D1). That correlate is what directing and performance will build on.
- Character is shown by choice (what a person chooses or avoids) `[VP; S-CK-36]`; write the choice, not the trait.

## Action lines
- Present tense, third person. Write only what is visual or audible: "it's important to only write action lines that
  are visual or audible" `[VP; S-P3-sw-01]`.
- "A general rule is to allow one paragraph per beat of action or image" `[VP; S-P3-sw-01]`. Short paragraphs mark
  beats for the director and editor; a ten-line block hides them `[VP-s; S-P3-sw-04]`.
- Introduce a speaking character in capitals on first appearance; capitalise sounds the audience hears
  `[VP; S-P3-sw-03]` (house styles vary; follow the project's convention).
- Prefer specific verbs and objects to adverbs and adjectives: "She drops the keys on the table" over "She angrily
  puts the keys down" `[PK]`. Downstream, specific actions survive; adjectives become default expressions
  `[P1:15 RM-P1]`.

## Observable writing (unfilmables)
An unfilmable is a direction the camera and microphone cannot capture: thoughts, memories, knowledge, backstory,
intentions, smells and tastes. A novel can show a character staring out a window thinking of the past; a film cannot
show the thought `[VP; S-P3-sw-01]`. The reaction to a smell or a memory can be seen and heard `[VP-s; S-P3-sw-04]`.

| Unfilmable | Shootable alternative (keep the meaning) |
|---|---|
| "She realises he lied." | The behaviour that shows it: she stops, re-reads the receipt, looks at him |
| "He remembers the war." | A trigger and a response (a sound; he stops mid-step) — or a declared flashback |
| "Odell looks at Tomas for the first time." | Establish the avoidance earlier (she keeps her eyes off the defence table) so the look reads as first |
| "The room smells of decay." | What people do (a hand to the nose, a window opened) and what we see (rot, flies) |
| "Years of resentment between them." | A choice in the scene that only resentment explains |

Unfilmables are not always defects: a short line of intent can help the director ("she means it as a joke; he does
not take it as one"). Keep it if it helps interpretation, but never rely on it to carry a beat. On locked text, flag
it; do not rewrite.

## Presence and blocking-critical directions
These matter for production more than for reading `[P1:15 RQ-25, RM-CS1, RM-CS2, RM-CS4]`:
- **Presence:** who is in the room for the scene, including people who stay silent. Say so when it matters ("PETRA
  stays at the stove throughout"); the shot decides who must be seen.
- **Entrances and exits** with direction and the door's state if it matters.
- **Object states and hands:** who holds what, lit/unlit, open/closed, at the start and after the event.
- **Before-state vs event:** write the situation before, then the event ("The wheel is on. He loosens the last nut;
  the wheel comes off"), so a start frame is not drawn with the event already done.
- **Positions in world terms:** "by the window", "at the defence table", never "frame left".

## Camera and screen terms
Directions such as ANGLE ON, CLOSE ON, PAN or POV exist as screenplay elements `[VP-s; S-P3-sw-04]`, but shot choice
belongs to directing `[PK]`. Use a camera direction only when the shot *is* the story point (an insert of the letter
the audience must read) and mark it as such. Screen-relative wording (left/right of frame, "we see") is ambiguous
across set-ups and caused looks into the lens and wrong objects in the reference production `[P1:15 RM-E3, RM-E5]`.

## Format reference (default convention; projects may declare another)
- Scene heading: `INT.`/`EXT.` location – time of day, in capitals `[VP; S-P3-sw-03]`.
- Character cue in capitals above dialogue; extensions `(V.O.)`, `(O.S.)`/`(O.C.)` for voice-over and off-screen
  speech `[PK]`. An extension names the source of sound, not a camera set-up.
- Parentheticals: short delivery or addressee hints, used sparingly; action that matters for blocking goes in the
  action line, not a parenthetical `[PK]`.
- Transitions (CUT TO:) rarely, only when the transition is meaningful `[PK]`.
- 12-point Courier is the standard face for submission `[VP; S-P3-sw-02]`.

## Length and timing
One page is roughly a minute of screen time `[VP-s; S-P3-sw-04]`. A major fellowship accepts 70–160 pages and suggests
80–125 `[VP; S-P3-sw-02]`. Page timing is a planning estimate only; production durations come from takes, walks and
beats, never shorter than the line plus reaction space `[P1:15 RQ-10, RM-D2]`.

## Checks (scripts/scan_screenplay.py)
SW-A1 unfilmable interior or backstory · SW-A2 emotion named without behaviour · SW-A3 camera or screen-relative terms ·
SW-L1 action paragraph too long · SW-P1 action inside a parenthetical or a camera note in an extension · SW-C1
speaker never introduced in the scene · SW-D1 dialogue names an emotion (CK-06.D1) · SW-F1 scene without a heading.
All are heuristics: a flag is a prompt to re-read, resolve or justify, not a verdict.
