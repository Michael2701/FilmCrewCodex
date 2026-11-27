# Voice identity

**Contents:** Identity vs performance · Writing the spec · Invariants and variation · Routes and what they move ·
The reference · Continuity checks · Consent scope · Changes

## Identity vs performance
Voice identity (timbre, age impression, accent, habitual pitch and pace, register) says *who* speaks; vocal
performance (intent, rhythm, intensity) says *how this line is played*. Both need direction and they fail
differently: identity drifts between sessions; performance goes flat or wrong for the scene `[AP; 06 §1.3]`.
fcc-performance owns the read (delivery notes); this skill owns identity and its continuity, and measures timing.

## Writing the spec (`voice_identity`)
- Start from the fcc-casting-identity voice brief and canon (age, origin, class, period). Accent and dialect carry a
  canon source (region, period); period speech is a world-authenticity question (CK-40) for canon, not invention.
- Describe timbre and pitch in listening terms (warm, nasal, gravel, bright; low-mid, narrow range); optional f0 only
  if measured on the approved reference.
- Pace as habit plus a measured range on approved takes (syllables per second); register as social and vocal
  (formal in court, casual at home; projected or quiet).
- Idiolect: habits (breath before answers, laugh, fillers). Words still come only from the screenplay.
- Pronunciation list for names and rare words, with its source.

## Invariants and variation
Invariants are the attributes a viewer uses to recognise the person: timbre, accent, language, age impression.
Variation is the range a story allows: whisper to shout, hoarseness after an event (story day), slowing under stress.
A change of an invariant is a canon change (reserved) with a change request; a scene's need outside the variation
range is escalated, not improvised.

## Routes and what they move
| Route | What it keeps | What it moves | Consent |
|---|---|---|---|
| Recorded performer | human identity + performance | nothing | performer agreement for the uses |
| Speech-to-speech conversion | human performance timing and prosody | timbre to the canon voice | both the performer and the target voice |
| Synthesis | text only | identity and performance both synthetic | target voice (if modelled on a person) |
| Dub (cross-language) | meaning | language; often timing | language scope explicitly `[HY; S-AN-65]` |
Each route moves authorship and consent differently `[AI; 06 §1.6]`. Volatile which systems support which route; read
the project's dated capability notes (fcc-model-qualification), never assume a model accepts a modality because a
related one does `[P1:EXP EXP-10-02, EXP-11-10]`.

## The reference
Zero-shot cloning works from seconds of audio and preserves the prompt's acoustic environment `[VP; S-AN-08]`, so
room tone and mic colour in a reference leak into every line `[AI]`. Record references close and dry, 48 kHz/24-bit,
low noise floor, neutral read plus a range sample; hash and register the asset; never use a reference whose consent
or provenance is unknown.

## Continuity checks
- **Speaker similarity** (speaker-verification embedding cosine, ECAPA-class model `[VP; S-AN-07]`; use as a gate
  `[AI]`): calibrate on approved takes (positive) and the next-closest cast voice (negative); report the margin. A
  metric without controls is `UNCALIBRATED` and cannot gate `[P1:15 RQ-14]`. It says nothing about acting.
- **Text and intelligibility:** transcript against the locked text, listing differing words, not only a rate
  (ASR word error rate as a screen `[PK]`).
- **Listening review (J):** blind A/B against approved takes from earlier scenes; whole-voice, as identity QC is
  whole-person for faces `[P1:15 RQ-27]`.
- **Sequence (E):** consistent room and perspective across cuts; no "same read" monotony.

## Consent scope
Voice is identity: consent records name the project, languages and uses (dialogue, ADR, dub, trailer, alteration of
picture to match audio) `[AI; 06 §4]`. Visual re-sync of a real performer alters their performance and needs consent
beyond the cosmetic/timing exemptions `[VP; S-AN-54]`. Legal landscape (ELVIS Act, NO FAKES bill, union terms) is
`[HY]` from snippets: fcc-provenance-consent decides; this skill stops the dependent work and hands off.

## Changes
Approved voice = canon (rank 2). Anything that alters an invariant, adds a language or use, or replaces the performer
is a change request to the owner with the affected lines listed (needs-recheck).
