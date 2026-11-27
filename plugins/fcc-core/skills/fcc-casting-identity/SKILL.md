---
name: fcc-casting-identity
description: "Defines each character's physical and vocal identity: numeric height, proportions, pose eye heights, invariants, voice brief, casting options. Use when casting or checking identity or scale. Not for reference packs (see fcc-consistency-references)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities,ck-frame-scale,ck-story-drama,ck-continuity-state"
  fcc-foundation-version: "0.1.0"
---
# Casting and character identity

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Never edit them — write a change request. Inside a valid delegation, decide and record — when FilmCrewCodex holds
the directing role, production decisions (including revising an earlier director's) are yours, not questions; only
reserved decisions go to the owner (fcc-authority).

## Scope
Casting transformed for generated production: the **identity spec** (`identity_spec`) that fixes who each character
is — age, build, numeric stature, proportions, derived eye heights by pose, distinguishing features, identity
invariants vs allowed variation, intended changes, relative scale — plus the voice casting brief and casting options
prepared for the owner. Not: reference images and their lifecycle (fcc-consistency-references), costume/hair/make-up
by story day (fcc-character-look), voice production and lip-sync (fcc-dialogue-voice), consent and rights
(fcc-provenance-consent), proxies in the set (fcc-previs-spatial), prop sizes (fcc-production-design).

## Required inputs
- Locked screenplay (character facts stated or implied: age, relations, physical business), canon character records
  and any approved identity spec, approved decisions with dates, the delegation (scope, reserved items).
- Set furniture heights for seated/kneeling poses (`scene.inspect` or the set spec); proxy dimensions if they exist
  (`character.inspect_geometry`).
- Missing input → draft what the script supports, set the field to `null`/UNKNOWN, list it in `open_questions` with
  the decision owner. Never invent a height or an age to unblock previs `[P1:15 RQ-02]`.

## Output contract
- `assets/templates/identity_spec.yaml` (schema `identity_spec`): one entry per character; lengths in **metres above
  the floor**, eye height = outer eye corner, stature barefoot plus `footwear_m`. Pose heights and relation wording
  are DERIVED by `scripts/check_identity_scale.py --table`; the scale table goes to previs and cinematography.
- `assets/templates/casting-options.md`: options for the owner (pictures at canon scale, line-up, trade-offs,
  recommendation, the exact question).
- `assets/templates/voice-casting-brief.md`: one per speaking character, handed to fcc-dialogue-voice.
- The spec is written as `status: proposed` in the plans area; it becomes canon only through a signed owner approval
  (`approval_ref`). Delegated choices (proportions source, derived values, drafted invariants) go to
  `decisions_applied`.

## Core decisions
| Decision | Understand → default | Evaluate | If it fails |
|---|---|---|---|
| Stature | A height is a canon number in metres, not "tall"; every scale check depends on it `[P1:15 RQ-08]` | CI-D1; CK-13.D2 | Missing → UNKNOWN + question; never guess |
| Proportions basis | A child is not a scaled adult: head and trunk are relatively larger and change with age `[VP-s; S-P3-casting-02, -03]`. Default: adult ratios only for adults; children age-specific or measured | CI-D3 | Re-derive with a cited age-specific source |
| Pose eye heights | Derive, never type: standing eye = stature − eye offset; seated top = seat + sitting-height ratio × stature `[VP; S-P3-casting-01]`; kneeling/stooping cite canon or a measurement | CI-D2 (regression across statures) | Correct the derivation, re-run, re-check every camera that used it `[P1:15 RM-H2]` |
| Relative scale | "Reaches her chest", "eyes above the table" are computed from the numbers and generated as text `[P1:15 RM-H5]` | CI-D4; CK-13.D2; CK-13.M1 in frames | Replace wording with the generated sentence |
| Invariants vs variation | Identity is the whole person — face, age impression, build, hair, signature costume, scale — not a face match `[P1:EXP OS-07; P1:15 RQ-27]`. Each feature is either invariant (with a check class) or allowed to vary within a range owned by a named skill | CI-D5; CK-05.M1; CK-22.M1 | Split ambiguous features; move a varying one to the look sheet |
| Intended changes | Ageing, injury, weight loss are recorded with story point so a reviewer can tell change from drift `[AI; P1:06 §1.1]` | CI-D5 | Unrecorded change to an invariant → change request (reserved) |
| Voice brief | Voice identity (timbre, age, accent) and vocal performance (intent, rhythm) are separate; brief both `[AP; P1:06 §1.3]` | Brief fields present | Hand gaps to fcc-dialogue-voice |
| Casting options | Prepare 2–3 options judged as whole persons at canon scale next to the other cast; recommend; the cast decision is the owner's `[VP; S-PR1-21:CD]` | CI-D7 | Agent-cast entry → set `options-prepared`, ask |
| Likeness and consent | Any real person's face, body or voice (or a close look-alike) is a consent question `[VP; S-GAP-17]` | CI-D6; G-CONSENT | Stop dependent work; hand to fcc-provenance-consent |

## Gotchas
- Generators normalise figure sizes: a child came out near its mother's height while every number in the plan was
  right. State heights numerically and measure frames against them; adjectives do not carry scale `[P1:15 RM-H1]`.
- The opposite failure also happened: a child sized by a pixel rectangle in an assembled frame came out doll-sized.
  Size never comes from a picture region; it comes from the canon number `[P1:EXP EXP-02-03, OS-01]`.
- Seated height as one fixed fraction of standing height put a child's head at table level; four cameras had to be
  re-solved. Use seat height + sitting-height ratio, and test several statures `[P1:15 RM-H2]`.
- Two hand-written anchors for one child ("head at her waist", "reaches an adult's chest") contradicted each other.
  Only the script writes relational wording `[P1:15 RM-H5]`.
- A face-similarity check passed one character played as two visibly different people (stout vs gaunt, different
  age). Invariants must include age impression and build `[P1:EXP OS-07]`.
- Frontal smiling portraits used as identity references became the performance ("passport poses"). Identity specs say
  who a person is; expression and pose belong to performance and the pack `[P1:15 RM-P4, RM-P1]`.
- An adult-height camera on a child shows the top of a head. Hand the child's eye height to cinematography as a
  first-class number `[P1:15 RM-H3; CK-13.D1]`.
- "Approved" by an agent pick is not approved. Only a signed owner record makes the spec canon `[P1:15 RQ-21]`.
- A cast character mentioned in the story but never cast (no identity, no voice) blocks every shot it appears in;
  find these early `[P1:EXP EXP-10-01]`.
- Do not write lip-sync or mouth-repair methods into a voice brief; such methods are project policy, and the reference
  project banned the ones it once approved `[P1:EXP X-01]`.

## Procedure
1. Breakdown: list every character the script names or implies (including background regulars) with the facts the
   script fixes; mark everything else UNKNOWN (`references/identity-spec-method.md`).
2. Numbers: take stature and age from canon; choose the proportions basis and cite its source; derive pose heights
   for the furniture the scenes use (`references/anthropometry-and-scale.md`).
3. Identity: write distinguishing features, whole-person invariants with check classes, allowed variation with owners,
   intended changes with story points.
4. Relations: add the relative-scale relations the story relies on; run `python3 -I ${CLAUDE_SKILL_DIR}/scripts/check_identity_scale.py
   <spec> --table` and paste the generated wording and table.
5. Voice: one brief per speaking character (`references/voice-casting.md`); hand off to fcc-dialogue-voice.
6. Likeness: set `likeness.kind`; any real person → identities and hand-off to fcc-provenance-consent; `[]` declares
   none.
7. Options: prepare casting options as pictures at canon scale with the other cast (`references/casting-options.md`);
   record `options-prepared`; put the decision in `pending_approvals`.
8. Self-check: script exit 0; schema valid (`python3 -I .fcc/runtime/fcc.py validate identity_spec`); no UNKNOWN on a character a locked shot
   uses; every invariant has a check class.
9. Correct: a scale or identity finding downstream (previs, frames, review) routes here when origin is
   `character-proportions` or an incomplete invariant list; fix the spec, re-run, set dependents `needs-recheck`. If
   the fix touches approved identity → change request, not an edit.
10. Hand off: approved spec → fcc-consistency-references (pack), fcc-previs-spatial (proxies), fcc-cinematography
    (eye heights), fcc-character-look (variation ranges), fcc-review (invariants as rubric).

## Reference map
- Read `references/identity-spec-method.md` when drafting invariants, variation, intended changes or features.
- Read `references/anthropometry-and-scale.md` when deriving pose heights, child proportions or relative scale.
- Read `references/voice-casting.md` when writing a voice casting brief.
- Read `references/casting-options.md` when preparing options for the owner or handling a request to change identity.
- Read `references/failure-modes.md` when a scale or identity defect must be diagnosed to its origin.
- Read `references/examples.md` for worked specs (a drama with a child, a stylised animated feature).
- Read `references/sources.md` to check the evidence behind a claim.

## Collaboration
- fcc-consistency-references builds and locks the reference pack from the approved spec; it reports drift back here
  only when the spec itself is ambiguous.
- fcc-previs-spatial builds proxies from the spec numbers (`character.place`); a proxy that disagrees is a previs
  defect, not a spec change.
- fcc-cinematography uses the eye-height table for camera height (CK-13.D1).
- fcc-character-look owns wardrobe, hair and make-up inside the allowed-variation ranges.
- fcc-dialogue-voice owns voice identity production; fcc-provenance-consent owns consent; fcc-review uses invariants.
- The owner decides the cast and every change to established identity.
