# The repair ladder for generated shots

**Contents:** Before the ladder · The rungs · Rung tests (entry, exit, risks, owner) · Hand-off to generation
planning · Impact analysis · Stop conditions · Evidence

## Before the ladder
The ladder repairs a shot whose **plan is right**. Run the origin taxonomy (fcc-correction-loop) first. If the origin
is screenplay interpretation, directing, geometry, proportions, blocking, camera, lighting, continuity ledger,
performance spec, references or the generation spec, write the finding against that artifact and stop: repairing the
symptom repeats the defect in the next shot `[AR; fcc-correction-loop]` (`VFX-L2`). Model limitation and stochastic
failure are the origins the ladder is for, plus technical execution (wrong file, wrong scale).

Three questions decide whether repair is needed at all:
1. **Is the defect inside the used interval?** If the edit uses 0.6–3.1 s, a defect at 3.4 s needs no repair
   `[P1:15 RM-G5, RM-ED4]`.
2. **Is it in an attended region at speed?** Text and faces are attended; a background detail in a 1-second shot may
   not read (CK-01.E1, CK-22.E1). Judge in the cut, not on a frame grab.
3. **Is it a colour or exposure difference within grade range?** Then it is fcc-color's, not a repair
   `[P1:15 RM-M4]` (CK-36.D2).

## The rungs (cheapest first)
| # | Rung | Fixes | Does not fix | Owner of execution | Paid? |
|---|---|---|---|---|---|
| 1 | **Trim** (shift in/out, shorten, cut away) | Defects at head/tail; late starts | Defects in the needed beat | fcc-editing | No |
| 2 | **Reframe / crop within resolution** | Edge intrusions, minor framing; stabilise | Defects near the centre of interest; anything needing more pixels than native | fcc-editing (fcc-cinematography consulted if composition changes) | No |
| 3 | **Cleanup / paint** | Small, short, local defects (a stray hand, a garbled sign, a leaked guide) | Large or moving regions over long durations; faces | VFX operator (capability gap, see below) | No (labour) |
| 4 | **Composite element** | Replace a region with a rendered, captured or generated element; set extension; clean plate | Defects that span the whole frame; performance | VFX operator | Element may be paid |
| 5 | **Partial regeneration** (`still.region`, `video.region`, `video.extend`) | Region defects where paint is impractical | Global drift; identity across the shot | fcc-generation-planning | Yes, gated |
| 6 | **Full regeneration** from the approved key and the same (corrected) spec | Stochastic failure across the shot | Planning defects; confirmed model limitations | fcc-generation-planning | Yes, gated |
| 7 | **Re-cover** (different set-up, split action, insert, cut-away) | Model limitations confirmed with a correct spec; unshootable interactions | — | fcc-directing + fcc-editing, then generation planning | Usually |

The ladder in `research/06` §1.20 is editorial fix → local repair → regeneration from the approved key → re-plan; the
seven rungs here are that ladder at production granularity `[AI]`.

## Rung tests
For every rung considered, the sheet records **entry** (why it might work), **exit** (measured result or why it was
rejected), **risk** and **owner**.
- **Trim.** Entry: defect outside the beat's needed frames. Reject when the trim breaks the line, the action or the
  reaction space (timing from evidence, `[P1:15 RQ-10]`). The editor decides; this skill recommends.
- **Reframe.** Entry: the crop keeps the centre of interest and the composition intent; the output size ≤ native
  pixels on both axes after the crop (no upscale). Compute: crop factor = output width ÷ cropped width; any factor > 1.0
  is an upscale and needs a declared `image.enhance` rung with its own risks (hallucinated detail, identity shift)
  `[AI; 06 §7]` `[P1:15 RQ-26]` `[P1:EXP OS-06]`. A reframe that changes an approved framing decision is F3 territory:
  consult the decision owner.
- **Cleanup / paint.** Entry: region small and short, background reconstructable. Reject on faces and on long moving
  regions, where temporal stability is hard (boiling, chatter) `[PK; 02B R-C6-06]`.
- **Composite.** Entry: policy allows it; an element can be made that matches the plate (integration plan).
  Reject when the scale, grounding or light cannot be matched; review the whole frame `[P1:15 RQ-22]`.
- **Partial regeneration.** Entry: region and time window bounded; everything else must be held. Reject when the
  defect is global or identity-bearing. Diff outside the mask must be empty; seams over time are checked
  `[AI; 06 §7 video.region]`.
- **Full regeneration.** Entry: failure class stochastic (class 5) and the spec is verified correct
  (fcc-production-economics). Reject for planning defects and confirmed limitations.
- **Re-cover.** Entry: the same requirement failed twice with a correct spec (model limitation) or the action is
  better told in coverage. Splitting a throw and a reaction into singles and re-covering an off-screen look as singles
  worked at the first attempt where retries had failed `[P1:15 RM-ED3]` `[P1:EXP EXP-13-06]`.

## Hand-off to fcc-generation-planning
Rungs 5–7 are handed over as the repair sheet plus: failure class and code, observation (what is seen) kept apart from
hypothesis (why), region and time window, held-fixed list, the one variable to change, attempts already tried, and the
impact list `[P1:15 RQ-13, RM-M3]`. Generation planning decides operation, attempts and estimate; the gate decides
spend. The new version returns here for review in motion.

## Impact analysis before regenerating
List every locked or accepted shot that the fix touches (same asset, same reference, same set note), the cost of
redoing each, and the options: fix now, fix in grade/post, or carry to the next scene. Present it with the request;
regeneration re-rolls everything, including what was right `[P1:EXP OS-11]` (BM-28).

## Stop conditions
fcc-correction-loop stop conditions apply. Specific to repair: two different rungs failed on the same defect with no
measured improvement → escalate; every repair pass measurably lowers sharpness → stop stacking passes
`[P1:EXP X-19]`; a repair would need a banned method → escalate with the rule id.

## Evidence
Ladder `[AI; 06 §1.20]`; failure modes "regeneration roulette", repairs that create defects, scope creep `[HY; 06 §1.20]`;
roto/paint QC "clean, temporally stable mattes; no residue", "chatter, boiling edges" `[PK; 02B R-C6-06]`; the reference production cases
as cited.
