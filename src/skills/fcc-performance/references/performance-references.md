# Performance reference library

**Contents:** What it is · Three things a reference can carry · Entry record · Building entries · Selecting references
for a shot · Testing a reference method · Consent and rights · Status of the evidence

## What it is
A curated set of short performance takes per principal character, used to demonstrate behaviour (posture, gesture,
speech rhythm, listening, range) — acting references, not finished scenes `[P1:EXP EXP-10-01]` (proposed in the
project, not yet validated). With synthetic performers, a "driving" performance (recorded human, motion capture or
previs animation) can be transferred onto a generated character, which makes such takes a production asset `[AI;
06 §1.2]`.

## Three things a reference can carry — keep them separate
| Kind | Carries | Owner | Typical misuse |
|---|---|---|---|
| Identity | who the person is: face, age, build, costume | fcc-casting-identity / consistency-references | used as a pose or acting reference → frontal "passport" figures `[P1:15 RM-P4]` |
| Acting style | how the character behaves: tempo, stillness, gaze habits, listening, range | fcc-performance | tagged only by emotion label → indicating |
| Motion | the physical path of a specific action: timing, pose sequence | fcc-performance + generation planning | driving actor's identity leaks into the target `[VP; S-AN-10]` |

Separate identity conditioning, acting-style transfer and physical motion transfer; do not assume a method accepts a
reference modality because another one does `[P1:EXP EXP-10-02]`.

## Entry record
`{id, character, kind: acting_style|motion, beat_type (what the take serves: listening, refusing, waiting, …),
objective, tactic, intensity (low/medium/high), tempo, gaze behaviour, physical business, shot size, angle, duration_s,
source (performer, session, date), consent scope (project, purpose, duration, alteration), rights, provenance hash,
status (candidate|approved|retired), proof scope (where it has worked: method, n, shot size)}`.
Index by the beat it serves, not only by the emotion it shows `[AI; 06 §1.2]`.

## Building entries
1. Start from the behaviour profile: what must the library show for this character (listening, refusing, working with
   hands, walking in)?
2. Restrained and varied behaviour by default; exaggerated expressions are not the default reference
   `[P1:EXP EXP-09-02 note]`.
3. Several angles and sizes for acting-style takes, so the reference is not read as one fixed pose.
4. Approval: owner (or delegate) for anything canon-relevant; agent picks are candidates, not accepted
   `[P1:EXP OS-02, RQ-21]`.

## Selecting references for a shot
Pick by beat type and tactic, then check against the spec's mechanics and the shot size; one acting-style reference and
at most one motion reference per character per shot unless tested otherwise. Record the reference ids in the spec
(`reference_takes`) so review and retrospectives can trace them.

## Testing a reference method
A reference method is adopted only after a controlled comparison: fixed task and evaluation criteria, an image-only
baseline vs the reference method (and a previs animatic where available), all attempts and costs logged, independent
technical and directorial acceptance; do not scale until improvement is demonstrated `[P1:EXP EXP-10-02; RQ-28]`. A
pose guide once *raised* extra-person errors without improving placement `[P1:15 RM-G2]` — conditioning can hurt. The
result is a dated capability note scoped to the method and model (T4), not a rule in this skill.

## Consent and rights
A recorded performance used to drive another character may fall under digital-replica or alteration rules depending on
contract and jurisdiction `[OQ; 06 §1.2]`. Record consent scope as entry metadata and route any use outside it to
fcc-provenance-consent (block-capable). Acting eligibility rules for awards require roles demonstrably performed by
humans with consent `[VP; S-GAP-21]`.

## Status of the evidence
No validated metric exists for acting quality; pose/keypoint similarity to a driving take and head, mouth and brow
dynamics are partial proxies `[VP; S-AN-04]`. The library itself is untested in the evidence project
(EXP-10-01 UNVERIFIABLE). Treat everything here as a method to test, scaled to the experiment budget.
