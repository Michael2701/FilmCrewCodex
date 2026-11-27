---
name: fcc-color
description: "Colour: manages colour from generation or capture to master, separates technical normalisation from the look, matches shots and scenes, routes grade-range defects. Use when grading or matching colour. Not for lighting (see fcc-cinematography)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,fcc-production-economics,ck-light-colour,ck-continuity-state"
  fcc-foundation-version: "0.1.0"
---
# Colour

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority). The approved look is binding; a major look change is reserved.

## Scope
Colour management from capture, render or generation to master (scene- vs display-referred, ACES/OCIO concepts, CDL
exchange, tagging); normalising generated media into a managed pipeline; look development from cinematography's
intent into a look spec; shot matching and colour continuity within scenes (CK-36) and time of day (CK-23); the
scene-to-scene colour arc; routing colour defects (grade vs upstream); review in motion; preparing the DoP check.
Not: lighting design and look intent (fcc-cinematography), palette and sets (fcc-production-design), compositing and
repair (fcc-vfx-supervision), deliverable compliance (fcc-technical-qc), packaging (fcc-mastering-delivery).

## Required inputs
- Look intent from fcc-cinematography (look book, references with hashes, lighting plan, time-of-day map); canon
  colours (costume, set, props); approved decisions with dates; project policy on local corrections and masks.
- The cut: EDL version with asset ids and hashes; per asset its source class, encoding, tag and bit depth
  (`asset.inspect`); deliverable list with output targets.
- Reference display and its calibration record.
- Missing input → produce what you can, mark the field `UNKNOWN` (an untagged clip is UNKNOWN, never assumed), list
  the gap in `open_questions`; never invent a look approval.

## Output contract
- `assets/templates/look-spec.md`: part A colour pipeline (working spaces, source classes with tag, input transform or
  "normalise only", tested reference, grade-range limits; look carriers; output transforms; displays; versions) and
  part B look states (story job, reference frames, contrast, highlights, temperature relative to the motivated source,
  saturation, skin targets, protected colours, texture, "never", optional CDL with its space); time-of-day map.
- `assets/templates/shot-match-notes.md` per scene and grade version: moments and hero shots, per-shot normalisation
  and match, measurements with method, motion/flicker review, findings with route.
- Grades, LUTs and CDLs as registered, versioned, hashed assets (`asset.register`); decisions in `decisions_applied`.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Declare the pipeline | Every source class has a known encoding, tag and transform; file extensions imply nothing `[VP; S-P3-color-01]` | Pipeline table complete; tags vs `qc.technical` | UNKNOWN → identify by test render; fix export settings |
| Respect the encoding | Generated clips are display-referred, often 8-bit; normalise, don't fake linear light `[HY; 02B]` `[PK]` | Tested reference per class | Use linear renders where available; record approximations |
| Technical ≠ creative | Per-clip normalisation (levels, neutral to the motivated source, exposure to hero) sits apart from the per-scene look; "one LUT per project" conflates them (`14` §4) | Layers separate in the grade record | Rebuild layers; never put the look in normalisation |
| Look spec | Intent from the DoP turned into observable properties and reference frames per look state, with an arc (CK-35) | DoP check (`[VP; S-PR2-29]` co-sign practice) | Adjective without a property → rewrite |
| Grade order | Normalise → primary balance (luminance, chroma, saturation) → match to hero → secondaries → look → output `[VP; S-P3-color-04]` | Hero per moment named | Practice varies; keep layers auditable |
| Shot matching | Match within a scene moment to its hero, then judge in sequence at speed (CK-36.D1, CK-36.E1) | Measured or scope-read differences; cut review | Re-match; drift beyond range → reference pack |
| Time of day | Shots of a moment share temperature and level; grade cannot move the key or the sky's time (CK-23.D1) | ToD tags equal; CK-23.E1 at the cut | Lighting/generation route, not a heavy secondary |
| Defect routing | Within grade range → grade, never regeneration (CK-36.D2) `[P1:15 RQ-13, RM-M4]`; test the grade first, it is free | Grade-range test in motion | Out of range → earliest artifact with evidence |
| Motion review | Every post-processed clip at full rate in sequence with a flicker measure (CK-36.M1) `[P1:EXP OS-14]` | `qc.frames` flicker + human look | Simplify or remove the local fix; route to VFX |
| Base-asset notes | List affected locked shots and options: now, in the grade, from next scene `[P1:EXP OS-11]` | Impact list with cost | Beyond budget or canon → reserved |

## Gotchas
- Exposure and colour mismatches were regenerated until a "grade, never regenerate" code existed; each retry also
  re-rolls behaviour `[P1:15 RM-M4; P1:EXP OS-11]`.
- A per-frame recolour passed on stills and flickered in motion, with a patch on a face `[P1:EXP OS-14]`.
- A render's view transform bakes a look into the plate; know whether you hold display-referred PNGs or linear EXRs
  `[P1:EXP §3.2]`.
- Per-zone exposure and white balance in a lit set are intent; match within zones, keep the step `[P1:EXP §3.3]`.
- Heavy pushes on 8-bit generated clips band; land the look upstream in lighting and the generation spec `[HY; 02B]`.
- A CDL is meaningless without its working space and output transform `[VP; S-P3-color-02]`.
- "Moody" on every scene flattens the colour arc; colour-emotion lookups are not rules (CK-35).
- Taste ("too dark") against an approved look is F5 at most; a new look is reserved (fcc-authority).
- Canon colours change by dated ruling; the newest wins, older ones are history `[P1:EXP EXP-01-12, X-07]`.
- Masks may be forbidden by project policy; read it before planning secondaries `[P1:15 §8]`.
- No grading or colour-measurement capability is in the vocabulary: report `MISSING`, label manual scope readings,
  never type a value nobody measured (fcc-capabilities).

## Procedure
1. **Read** look intent, canon colours, decisions (note the R-A1 winner), policy, EDL, deliverables.
2. **Pipeline** (`references/colour-management.md`): fill look spec part A; identify each source class by test;
   record grade-range limits per class.
3. **Look spec** (`references/look-and-matching.md`): part B with the DoP's intent; time-of-day map.
4. **Normalise** per clip; record values (CDL-style) so it is reversible.
5. **Balance and match** per scene moment to its hero; measure (or scope-read, labelled); write shot-match notes.
6. **Apply the look** per look state on its own layer; output transforms per deliverable.
7. **Route** each finding (`references/grade-routing.md`): grade-range test → grade, or earliest artifact upstream
   with evidence (lighting, generation spec, reference pack, VFX, technical setting). Track attempts; never repeat a
   tried correction.
8. **Review in motion** in the cut at full rate with flicker measure; hand deliverable checks to fcc-technical-qc.
9. **Self-check**: tags known; layers separate; heroes named; every post fix reviewed in motion; no value without a
   method; open items listed. Prepare the DoP check packet; request owner acceptance — never record it.

## Reference map
- Read `references/colour-management.md` when setting up the pipeline, tagging, choosing spaces, exchanging CDLs or
  normalising generated and rendered media.
- Read `references/look-and-matching.md` when writing the look spec, matching shots, handling time of day, skin or
  the colour arc, or preparing sign-off.
- Read `references/grade-routing.md` when deciding whether a defect belongs in the grade or upstream, or when a
  base-asset note hits locked shots.
- Read `references/failure-modes.md` when a grade keeps failing or a shot "doesn't match".
- Read `references/examples.md` for worked pipelines and matches (generated drama, western, archive drama).
- Read `references/sources.md` for the evidence and label behind a claim.

## Collaboration
- **fcc-cinematography** owns look intent and lighting; it checks look conformance (the DoP check); lighting defects
  go back there.
- **fcc-production-design / fcc-character-look** own palette and protected colours; **fcc-consistency-references**
  owns identity drift beyond grade range.
- **fcc-generation-planning** receives out-of-range defects whose origin is the spec or a model limit.
- **fcc-vfx-supervision** owns local repairs and composites where policy allows.
- **fcc-editing** supplies the EDL version and shot-match groups; a picture change invalidates the grade per event.
- **fcc-technical-qc** measures tags, levels and gamut against the deliverable spec; colour fixes what fails.
