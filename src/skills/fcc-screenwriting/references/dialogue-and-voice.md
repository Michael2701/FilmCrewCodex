# Dialogue, subtext and voice

**Contents:** Evidence status · What dialogue does · Subtext on the page · Distinct voices · A voice profile ·
Period and culture · Exposition · Machine-writing signatures · Checks

## Evidence status
No dialogue manual was read; Weston and Mamet are IDENTIFIED (S-CK-51, S-CK-53). Inspected anchors: Aristotle —
speech that reveals no choice does not express character `[VP; S-CK-36]`; theatre pedagogy on objectives as transitive
verbs, emotion as by-product `[VP; S-P3-perf-01]` (shared with fcc-performance). The rest is `[PK]`.

## What dialogue does
Each line does at least one of: pursues the speaker's objective (tries to make the other do or feel something),
reveals a choice, moves information the audience needs, or sets up a payoff. A line that does none is a cut candidate
in a rewrite `[PK]`. Characters talk to get something, not to report their state.

## Subtext on the page
- Write the action (what the character is trying to do to the other), not the feeling `[PK; CK-06]`. "You sold the
  car." carries accusation without "I'm angry that you sold the car."
- Give the actor and the camera something to play: a pause, an object, an evasion, a change of subject. Subtext that
  lives only in a stage direction ("she says this bitterly") is a production risk; the gap must be playable.
- Register rule first: melodrama, musicals, comedy and children's media may name feelings on purpose (CK-06
  exceptions). Follow canon, keep it consistent across characters.

## Distinct voices
Characters who all speak alike are a common defect, and a default of machine-written dialogue `[AI; CK-05]`. Test: cover
the character cues; can you tell who speaks? Distinguish by vocabulary, sentence length, rhythm, what they never say,
how they ask (or avoid) questions, humour type, formality and dialect `[PK]`.

## A voice profile (keep it in the rewrite brief, per character)
```yaml
voice:
  character: FATHER
  diction: "plain, workshop words; no abstractions"
  sentence_length: "short; often fragments"
  questions: "never asks directly; states and waits"
  avoids: ["the mother's name", "apologies"]
  humour: "dry understatement"
  sample_lines: ["SC-03: 'Kettle's on.'", "SC-09: 'Car runs.'"]   # verbatim from the writer's own pages
```
Build it from the writer's pages, not from adjectives. In a rewrite, every new line is read against it; the note set's
`voice_markers` (fcc-story-development) are binding defaults.

## Period and culture
Period and culture shape idiom, forms of address and what may be said aloud. Machine-written dialogue drifts into
modern idiom in period settings `[AI; CK-40]`. Check doubtful words and phrases against a research brief; a dialect or
cultural authenticity judgement needs a human expert (CK-40.J1).

## Exposition
- Put information under pressure: a character tells because they want something from the telling `[PK]`.
- "As you know" lines (characters telling each other what both know) are a flag.
- Prefer a visible correlate over a line when the beat can be seen (CK-03.D1).

## Machine-writing signatures (check every draft this skill writes)
- Emotions named in dialogue; therapeutic vocabulary ("I need you to hear me").
- Balanced, complete sentences for every character; no interruptions, overlaps or unfinished thoughts (CK-31:
  synthetic dialogue scenes lack overlapping speech and listening behaviour).
- Moralising final lines; characters summarising the theme.
- Modern idiom in period pieces; generic names.

## Checks
`scripts/scan_screenplay.py` SW-D1 flags emotion naming in dialogue (CK-06.D1 heuristic). Whether the subtext is
present and playable is judgement (CK-06.J1); whether voices are distinct is judgement read aloud by a human or an
independent reviewer.
