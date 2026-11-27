# Identity spec method

**Contents:** What the spec is for · Breakdown · Whole-person invariants · Allowed variation · Intended changes ·
Distinguishing features · Check classes · Status and versioning · Delegated vs reserved

## What the spec is for
With a physical actor, identity is guaranteed by the person who turns up. In generated production it must be
re-imposed in every shot and it degrades in its own ways: drift within a shot, drift between shots, blending between
characters, collapse toward a generic face `[AI; P1:06 §1.1]`. The identity spec is the single written answer to
"who is this person, measurably" that every downstream skill reads: previs builds proxies from its numbers,
cinematography sets camera height from its eye heights, consistency-references builds the pack to its invariants,
character-look varies only what it allows, review judges against it.

The model generalises the product-film distinction between **invariants** (silhouette, proportions, colourway, label
layout) and **creative variables** (setting, camera path, lighting) to people `[P1:14 §4]`. The traditional ancestors
are the casting breakdown, the continuity bible kept by costume, hair and make-up, and the animation model sheet that
keeps many artists "on model" — head and body at several angles, hands, basic expressions `[VP; S-P3-casting-05]`.

## Breakdown (step 1)
Per character: name, story function, age (years and life stage; playable range), relations, what the script states
physically (height words, injuries, glasses, a limp), what the action requires (carries a child, reaches a high
shelf, fits under a table), whether the character speaks. A breakdown limits physical description to features the
story needs and describes the role, not a preferred look `[VP; S-P3-casting-04]`; the identity spec then fixes the
chosen look once the owner has cast it. Include implied and recurring background people: an uncast person who appears
in a locked shot blocks it.

## Whole-person invariants
Write invariants as observable features, each with an id and a check class. Minimum set for every principal:

| Feature | Why | Typical class |
|---|---|---|
| Face (shape, eyes, nose, distinctive marks) | recognition | J (M tripwire after calibration) |
| Age impression | the same face can read 15 years older; a face check misses it `[P1:EXP OS-07]` | J |
| Build and silhouette | stout vs gaunt was the defect a face check passed `[P1:EXP OS-07]` | J |
| Stature and relative scale | normalised by generators `[P1:15 RM-H1]` | D (numbers) + M in frames (CK-13.M1) |
| Hair colour and hairline | high-salience identity cue (CK-22) | J |
| Signature elements (glasses, scar, tattoo, prosthetic) | appear/disappear in generation `[AI; CK-22]` | J |
| Skin tone | drifts between generations (CK-36) | M (ΔE vs reference) + J |
| Hands (if story-relevant: missing finger, ring) | inconsistent in generation `[HY; P1:06 §1.1]` | J |

Invariants are judged on the whole frame. A metric (face similarity, ΔE) is a tripwire, calibrated per character and
lighting with a margin over the next-closest character before it may block (CK-05.M1, `[P1:15 RM-G6, RQ-14]`).

## Allowed variation
Everything the story lets change, with the range and the skill that owns it: wardrobe per look sheet
(fcc-character-look), hairstyle within a hairline, make-up states by story day, expression and pose (fcc-performance),
lighting on the face (fcc-cinematography). A feature cannot be both invariant and variable; split it ("hair colour"
invariant, "hairstyle" variable). The script flags overlaps (CI-D5).

## Intended changes
Ageing across decades, an injury that worsens, weight loss, a disguise. Record `feature, from, to, at (story point),
decision_ref`. Without this record, a reviewer cannot tell an intended change from drift and a metric cannot either:
recognition embeddings are built to ignore make-up and age, and a high score says nothing about whether a change was
meant `[HY; P1:06 §1.1]`. A change to an invariant needs an owner decision.

## Distinguishing features
Two to four features a viewer would use to tell this person from the others in the cast at a glance, including at a
distance (silhouette, gait, hair, a coat). Prefer features that survive wide shots and back views: small or
back-turned faces lose identity in generation `[HY; P1:EXP OS-16]`, so identity-critical shots need either a readable
face size (a cinematography decision, CK-12) or body-level cues.

## Check classes
D for numbers (stature, pose heights, relations: the script), M for calibrated metrics (tripwire only), J for
judgement by a reviewer or the owner on the whole frame. Never present a J invariant as passed by a metric
(fcc-findings).

## Status and versioning
`draft` → `proposed` (complete, script clean, sent for approval) → `approved` (only with `approval_ref`, a signed owner
record) → `superseded`. Increase `version` on every change; never edit an approved version in place. After approval
the spec is canon (rank 2): later changes are change requests listing every dependent artifact (proxies, cameras,
packs, frames, clips) and their redo cost.

## Delegated vs reserved
Delegated (decide and record in `decisions_applied`): breakdown, proportions source among cited options, derived
numbers, drafting invariants and variation for approval, generated wording, voice brief drafts, preparing options.
Reserved (owner): the cast choice, stature/age once approved, any change to established identity, stylised
proportions as an artistic direction, everything touching a real person's likeness or voice.
