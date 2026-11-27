---
name: fcc-character-look
description: Designs costume, hair, make-up and prosthetics per character and story day and tracks wear, wet, torn and injury states across generated shots. Use when planning or fixing a look. Not for identity canon (see fcc-casting-identity).
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,ck-continuity-state,ck-world-authenticity,ck-staging-space,ck-frame-scale,ck-light-colour"
  fcc-foundation-version: "0.1.0"
---
# Character look

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority).

## Scope
Costume, hair, make-up and prosthetics as one designed look per character per story day: character truth, period and
culture, palette and silhouette, breakdown and ageing, continuity states (wet, dirty, torn, sweat, blood, injury
progression), and the look's part in whole-person identity for generated shots; look sheets that feed the continuity
ledger and the reference packs. Not: identity canon and invariants (fcc-casting-identity), managing reference packs
over time (fcc-consistency-references), the per-shot ledger (fcc-script-supervision), sets and props
(fcc-production-design), lighting (fcc-cinematography), grade (fcc-color), acting (fcc-performance).

## Required inputs
- Locked screenplay with story-day chronology (from fcc-script-supervision); scene list per character.
- Canon identity spec per character (age, build, numeric height, distinguishing features, invariants) from
  fcc-casting-identity; world bible and palette from fcc-production-design; approved decisions with dates.
- Delegation record; consent scope where a real person's likeness is involved (fcc-provenance-consent).
- Missing input → produce the sheet with `UNKNOWN` fields and an `open_questions` entry naming the decision owner;
  never invent identity features or story-day boundaries `[P1:15 RQ-02]`.

## Output contract
- `assets/templates/look_sheet.yaml` (schema `look_sheet`): one per character. Item inventory (each garment,
  accessory, wig, prosthetic with a stable id); looks per story day with scenes, change reason, items and states,
  hair, make-up, injuries with stage and cause, conditions with cause, events, resets, identity invariants present,
  height/silhouette deltas, role-labelled references, approval. Validate with `scripts/check_look_sheet.py` and
  `python3 -I .fcc/runtime/fcc.py validate look_sheet`.
- `assets/templates/look-plot.md`: character × story-day matrix (the costume plot) for the whole production.
- `assets/templates/look-reference-brief.md`: what fcc-consistency-references must produce per look and state.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Look per story day | Continuous story time keeps one look; a change needs a story reason (dressing, weather, event). Default: one look per character per story day `[VP; S-P3-CL-01, S-P3-CL-02; VP-s; S-P3-CL-05]` | LS-01 | Missing or double-assigned scene → fix the breakdown |
| Character truth | A look shows who this person is at this moment: personality, means, challenges, arc; real people re-wear clothes `[VP; S-P3-CL-01]` | J (CK-08.J1) | Generic look → re-derive from the character, not the genre |
| Palette and silhouette | Agree colour with set and grade; patterns and textures read differently on camera — test them `[VP; S-P3-CL-01]` | Look test render; CK-35.D1 descriptive | Clash → propose to the owner of the approved element |
| Breakdown and wear | Age garments where use happens: elbows, knees, cuffs, collars, hems, pockets; job-specific soiling `[VP; S-P3-CL-01]` | J; reference match | Too new/too uniform → breakdown pass |
| Continuity states | Wet, dirty, torn, blood, sweat each have a cause scene and persist until a stated reset; injuries progress, never regress `[CK-22]` | LS-02, LS-03; CK-22.D1 | Unexplained change → fix the sheet or the frame, whichever is wrong |
| Identity-bearing elements | Glasses, scars, hairstyle, signature garments are identity; they change only by canon or decision `[P1:15 RQ-27]` | LS-05 (F2) | Departure without decision → reserved; escalate |
| Whole-person references | Each look and each distinct state gets an approved whole-person reference plus details (fastening, side, jewellery); costume refs are separate from identity portraits `[P1:15 RM-P4; P1:EXP EXP-07-08]` | LS-04 | Missing → brief consistency-references before generation |
| Height and bulk deltas | Footwear, headwear, hair volume and padding change apparent height and silhouette; record them so scale checks compare like with like `[AI; CK-13.D2]` | Deltas present | Scale finding → check deltas before blaming the generator |
| Period and culture | Research bible per period/locale; silhouette needs period undergarments; deliberate departures declared `[VP; S-P3-CL-01; CK-40]` | CK-40.M1; CK-40.J1 human | Uncertain → expert question via fcc-review |

## Gotchas
- A face-similarity check passed one character who was visibly two different people (stout vs gaunt); identity
  covers age, build, costume and face `[P1:EXP OS-07; P1:15 RQ-27]`.
- Five to seven references in one request mixed people: one character wore another's headscarf. Cap and role-label
  references; keep characters' looks distinct `[P1:EXP EXP-07-08]`.
- Frontal studio portraits used as identity references produced "passport" posture; costume, pose and identity refs
  are different roles `[P1:15 RM-P4]`.
- When faces are small or turned away, identity rides on costume, hair and silhouette; keep those distinctive between
  characters who share a frame `[P1:EXP OS-16 (HY)]`.
- Generators make jewellery, buttons and tattoos appear and disappear, reset dirt and shift costume colour
  `[CK-22 AI signatures]`; treat each visible detail as a ledger item.
- A start frame already showing the torn sleeve is a before/after error, not a costume note `[P1:15 RM-CS2]`.
- Small colour or exposure shifts within grade range go to fcc-color, not regeneration `[CK-36.D2; P1:15 RM-M4]`; a
  per-frame garment recolour judged on stills flickered in motion `[P1:EXP OS-14]`.
- Re-generating accepted shots to apply a late look note re-rolls everything; list affected locked shots and cost
  first `[P1:EXP OS-11]`.
- Hand-written relational height ("her hat reaches his shoulder") contradicts canon; compute it `[P1:15 RM-H5]`.
- A specific garment, colour or hairstyle of one production is canon data, not a library rule `[P1:15 §8]`.

## Procedure
1. Read script, story-day chronology, identity canon, world bible, decisions (R-A1). List scenes per character.
2. Break down per character: story days, look changes and reasons, scripted state events (rain, fight, fall, meal),
   injuries and their progression, quick changes, period needs (`references/look-design-method.md`).
3. Design each look: garments and accessories as inventory items, hair, make-up, prosthetics, palette and silhouette
   with production design and cinematography; record height/bulk deltas.
4. Plan states: breakdown level, conditions and injuries with cause and reset; state variants that need their own
   reference (`references/continuity-states.md`).
5. Write `look_sheet` and `look-plot.md`; run `scripts/check_look_sheet.py`; fix F1/F2 in the sheet; record
   delegated design choices in production state `decisions_applied`.
6. Brief references (`look-reference-brief.md`) for fcc-consistency-references: whole-person and detail refs per look
   and state (`references/ai-identity-and-look.md`). Feed states to the ledger (fcc-script-supervision).
7. Self-check: every scene covered once; every change has a reason; every state has a cause; invariants present or
   departure cited; references role-labelled; no identity feature invented.
8. Correct: diagnose a look defect in frames to the earliest artifact — sheet, reference pack, generation spec or
   model limitation — and fix there; revalidate the same check and the shots fed by it.
9. Hand off for independent review; the owner or director approves looks (record, not your verdict).

## Reference map
- Read `references/look-design-method.md` when breaking down a script into looks or designing costume, hair, make-up.
- Read `references/continuity-states.md` when planning breakdown, wet/dirty/torn states or injury progression.
- Read `references/ai-identity-and-look.md` when looks must hold across generated shots or references are prepared.
- Read `references/failure-modes.md` when diagnosing a look defect by its signature.
- Read `references/examples.md` for worked look sheets (a period drama and a contemporary thriller; one evidence case).
- Read `references/sources.md` to check the evidence and label behind a claim.

## Collaboration
- fcc-casting-identity owns identity invariants and canon heights; this skill applies them and proposes changes by
  change request.
- fcc-consistency-references builds and versions the reference packs from the look-reference brief.
- fcc-script-supervision owns per-shot state in the ledger; the look sheet supplies the state vocabulary and causes.
- fcc-production-design shares palette and period research; fcc-cinematography tests fabrics under the lighting plan;
  fcc-color owns grade fixes; fcc-performance owns how costume restriction shapes movement.
