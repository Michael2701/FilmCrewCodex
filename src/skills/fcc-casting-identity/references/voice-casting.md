# Voice casting brief

**Contents:** Purpose · Two things to cast · Brief fields · Reference material · Consent · Hand-off and boundaries

## Purpose
The voice brief says who the character *sounds like* so that fcc-dialogue-voice can cast, design or record a voice
and keep it consistent. It is written with the identity spec because voice and body must belong to the same person:
age impression, size, region, class and health are heard as well as seen `[AP; PK]`.

## Two things to cast
- **Voice identity**: timbre, apparent age and size, accent and dialect, pitch range, resonance, idiosyncrasies
  (a lisp, a smoker's rasp). Stable across the film unless an intended change is recorded (illness, ageing).
- **Vocal performance**: intent, rhythm, tempo, intensity, how the character listens and pauses. It varies with the
  beat and is directed per line by fcc-performance and fcc-dialogue-voice.
The two are separate and both need direction `[AP; P1:06 §1.3]`. A brief that only lists adjectives ("warm, kind")
gives the voice department nothing to test.

## Brief fields (template `assets/templates/voice-casting-brief.md`)
| Field | Content |
|---|---|
| Character, identity spec id@version | link to the body the voice belongs to |
| Apparent age and size | consistent with the identity spec (a seven-year-old does not have an adult's vocal weight) |
| Accent / dialect / languages | from canon and the screenplay; who verifies authenticity (human expert) |
| Timbre and pitch range | comparative terms with an audible reference role, not a celebrity name |
| Tempo and rhythm signature | habitual pace, pauses, sentence melody |
| Signature traits | the one or two features that let a listener identify the character off-screen |
| Performance range needed | the emotional extremes the script demands (shouting, whispering, crying) |
| Pronunciation list | names and invented words with phonetic spelling |
| Established voice | if a voice is already approved, it is an invariant; the brief preserves it `[P1:EXP EXP-11-06]` |
| Likeness | synthetic / real performer / voice resembling a real person → consent hand-off |
| Open questions | what the owner must decide |

## Reference material
A voice reference (a recording used to guide or condition a voice) carries its room tone and microphone colour into
every line generated from it; it must be clean and dry `[VP; S-AN-08]` `[AI; P1:06 §1.3]`. Naming a real person as the
target voice is a likeness use even when the recording is not used directly; describe qualities instead, unless the
person has consented.

## Consent
Any real person's voice (an actor's recording, a family member, a public figure) requires a consent record whose
scope covers the use (project, languages, alteration, duration) before any paid voice operation; the gate checks it
(G-CONSENT). This skill only marks the character `likeness.kind` and identity ids and hands off to
fcc-provenance-consent `[VP; S-GAP-17]`. Voice is covered by publicity-right law in some jurisdictions; that is a
question for a human with legal responsibility, not a skill `[HY; P1:06 §4]`.

## Hand-off and boundaries
- fcc-dialogue-voice owns voice design or casting execution, recording, consistency checks (speaker similarity as a
  tripwire, intelligibility), lip-sync method and timing.
- Lip-sync and mouth-repair techniques are project policy (some projects ban methods they once used); never write a
  technique into a voice brief `[P1:EXP X-01]`.
- The choice of voice is a casting decision: prepare options with audio samples reading the same lines in context,
  recommend, and let the owner decide (`references/casting-options.md`).
