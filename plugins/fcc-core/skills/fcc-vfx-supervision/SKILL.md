---
name: fcc-vfx-supervision
description: "VFX supervision for generated and hybrid shots: method per shot, integration, repair ladder in post (cleanup, paint, composite), review in motion. Use when a shot is fixed or combined in post. Not for regenerating it (see fcc-generation-planning)."
metadata:
  version: "0.1.0"
  fcc-layer: "L2"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-capabilities,fcc-production-records,fcc-production-economics,ck-light-colour,ck-optics-perspective,ck-continuity-state,ck-perception-attention"
  fcc-foundation-version: "0.1.0"
---

# VFX supervision

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Project policy on composites, masks, region regeneration and face or mouth edits lives in canon and binds
every recommendation here. Never edit canon or approvals; write a change request. Inside a valid delegation, choose
the method and repair, and record it; policy exceptions, performance or identity changes and spend beyond the
delegation are reserved to the owner (fcc-authority).

## Scope
Method choice per shot (capture/render, generate, composite, repair/cleanup, previs-guided generation) with its
risks; integration planning (edges, grain/noise, black level, light, perspective and lens, motion blur, depth);
the repair ladder for generated shots; review of composites, cleanup and AI-artefact repair in motion; finishing
hand-off. Not: the grade or look (fcc-color), generation specs and attempt budgets (fcc-generation-planning), the
cut and trims (fcc-editing), measured compliance (fcc-technical-qc), consent and disclosure (fcc-provenance-consent),
deliverables (fcc-mastering-delivery).

## Required inputs
- **Project policy** from canon: allowed and banned methods (composites, masks, pasted elements, region regeneration,
  face/mouth edits, upscaling), with dates. No policy found → record `UNKNOWN: method policy`, recommend only rungs
  that alter no pixels (trim, reframe) and ask the owner once.
- **Defect evidence**: finding lines with frame ranges, the used interval (in/out), the QC report and review record.
- **Shot record and canon**: beat, centre of interest, camera spec, continuity ledger, identity kit, approved
  decisions and the approved version (by hash).
- **Media facts** (`asset.inspect`): native resolution, every scale step so far, frame rate as a rational, bit depth,
  colour encoding, generation record and lineage.
- **Delivery target**: output resolution and extraction (from fcc-mastering-delivery), colour pipeline (fcc-color).
- **Delegation**: scope, budget, retry limit. Missing → no paid rung; prepare the sheet and stop at the gate.

## Output contract
- One **repair sheet** per unit and defect (`assets/templates/repair_sheet.yaml`, schema `fcc.repair_sheet@1`):
  unit, defect finding, origin, policy check (rule id + date), method chosen, rung, alternatives rejected and why,
  inputs by hash, integration plan, acceptance criteria (measurable and judged), review record (rate, resolution,
  interval, whole-frame, in-cut), resulting version, status. Validate with `scripts/check_repair_sheet.py`.
- `decisions_applied` entries for delegated method choices; `open_corrections` entries for each loop turn.
- Findings in fcc-findings format with `VFX-` check ids (`references/review-in-motion.md`) and CK ids.
Units: pixels at native resolution, frames and frames per second as exact rationals, seconds, code values or
cd/m² for black level, millimetres for focal length.

## Core decisions
| Decision | Default and why | Evaluate / if it fails |
|---|---|---|
| Is this a post problem at all? | Diagnose origin first (fcc-correction-loop). A wrong plan, geometry or spec is fixed upstream; post only repairs a shot whose plan is right `[AR; 06 §1.20]` | `VFX-L2`; planning origin → upstream, not the ladder |
| Policy gate | Read canon policy before naming any method; a banned method is not offered as an option, only as an owner question with evidence `[P1:EXP X-01, EXP-07-03]` | `VFX-P1`; violation → F3/F2, remove the method |
| Ladder rung | Cheapest rung that meets the acceptance criteria: trim → reframe within resolution → cleanup/paint → composite element → partial regeneration → full regeneration → re-cover. Skipping a rung needs a recorded reason `[AI; 06 §1.20]` | `VFX-L1` in the sheet |
| Method per new shot | Simplest method that sells the shot; physical events, crowds and exact layouts lean to capture/render or previs-guided generation, not one-shot generation `[AP; 02B R-C6-01]` `[AI; 06 §1.16]` | Risk recorded per method |
| Integration targets | Match the plate: black level, grain/noise, edge softness, light direction and colour, perspective and lens, motion blur, depth cues; work in a managed colour pipeline `[AP; 06 §1.18]` `[VP; S-P3-vfx-01, S-P3-vfx-02]` | `VFX-I1…I8` |
| Acceptance criteria | Written before work: the defect gone over the used interval, nothing else changed (diff), integration targets met, no new artefact in motion | Criteria missing → sheet invalid |
| Review mode | Full frame rate, native resolution, whole frame, whole used interval, then in the cut; stills never accept a temporal fix `[P1:EXP OS-14]` (CK-36.M1) | `VFX-R1…R6` |
| Regeneration hand-off | Partial or full regeneration and re-cover are paid or replanned: hand the sheet to fcc-generation-planning with failure class, region, held-fixed list and impact list `[P1:15 RQ-13]` `[P1:EXP OS-11]` | G-BUDGET / G-RETRY decide |
| Versioning | Every repair is a new version with lineage; a composite is a composed asset with all ingredients recorded `[AR; 06 §1.23–1.24]` | `VFX-V1` |

## Gotchas
- **A project ban is not a library rule, and not optional either.** One production approved a mouth composite, then
  retired it two days later and banned masks and composites in clips `[P1:EXP X-01]`. Check the current dated rule;
  never reintroduce a retired method as "best practice".
- **Assembly hides defects that per-piece checks pass.** A masked collage set a child's size by a pixel box and put him
  "on the table"; a forearm was sliced off `[P1:EXP OS-01]` `[P1:15 RQ-22]`. Review every composite as one frame.
- **Fixes judged on stills flicker in motion.** A per-frame window recolour looked right on stills, flickered, put a
  patch on a face and made the window float `[P1:EXP OS-14]`.
- **Every pass and rescale costs detail.** Chained edits went waxy; assembled frames were 5–10× softer than one-pass
  frames `[P1:EXP OS-06, X-19]` `[P1:15 RM-G3]`. Keep a resolution ledger; reframe only within native resolution.
- **A fix re-rolls everything.** Regenerating four accepted clips for one set note brought new errors `[P1:EXP OS-11]`.
  List affected locked shots and their cost before proposing regeneration.
- **Colour and exposure are grade problems.** Sending them to regeneration wasted credits `[P1:15 RM-M4]` (CK-36.D2).
- **Most defects live in a few frames.** A stranger's hand at 0.8–2.4 s may be outside the used interval
  `[P1:15 RM-G5]`; check the interval before repairing anything.
- **The best score is not the accepted repair.** The highest sync score belonged to the rejected variant
  `[P1:EXP X-02]`. Metrics flag; the eye and the owner accept.
- **Repair scope creeps.** A regenerated region drifts past its mask in time and space `[HY; 06 §1.20]`; diff
  outside the region must be empty.
- **Proof scope.** A method that worked once on one close-up is proven only for that case `[P1:15 RQ-28]`.
- **Generated plates lack what comps need.** Flattened 8-bit display-referred pixels, no alpha, no passes; heavy
  pushes band `[AI; 06 §1.18]`. Plan the element, not the rescue.

## Procedure
1. **Collect** the defect findings, used interval, shot record, approved version hash, media facts and project policy.
2. **Diagnose origin** (fcc-correction-loop order). Planning origins go upstream with a finding; stop here for them.
3. **Check policy** for every candidate method; write the rule id and date into the sheet (`VFX-P1`).
4. **Walk the ladder** from the cheapest rung; for each rejected rung write why (policy, resolution, attended region,
   continuity, cost). Use `references/repair-ladder.md`.
5. **Plan integration** for pixel-altering rungs (`references/integration.md`) and write acceptance criteria.
6. **Execute** through capabilities: trims and reframes via `edit.assemble`/`edit.render` (editor owns the cut);
   region or full regeneration only through fcc-generation-planning and `generation.*.submit` (gated). Paint and
   composite operations have no capability name yet: report `MISSING`, use a named human operator or escalate
   (fcc-capabilities). Never fake a repair.
7. **Review in motion** (`references/review-in-motion.md`): full rate, native size, whole frame, before/after diff,
   then in the cut; request `qc.frames` flicker and screens on the new version; independent review for composites.
8. **Correct** on failure: back to the earliest defective artifact; never repeat a tried change; stop per the stop
   conditions and escalate with the packet.
9. **Self-check**: `python3 -I ${CLAUDE_SKILL_DIR}/scripts/check_repair_sheet.py <sheet>` exits 0; sheet names rule ids, hashes, rate and
   interval; acceptance requested, never claimed. Hand off: new version to fcc-color for grade and to fcc-editing for
   conform; record lineage via `asset.register`.

## Reference map
- Read `references/method-selection.md` when choosing how to make or fix a shot and stating its risks.
- Read `references/repair-ladder.md` when a generated shot has a defect: rungs, entry and exit tests, hand-off.
- Read `references/integration.md` when a rung alters pixels: what must match and how to check it.
- Read `references/review-in-motion.md` for the `VFX-` check catalogue and the motion review protocol.
- Read `references/failure-modes.md` when a repair keeps failing or creates new defects.
- Read `references/examples.md` for worked repair sheets (period drama, generated domestic drama, sci-fi short).
- Read `references/sources.md` for claim-to-source mapping, labels and the VFX handbook gap.

## Collaboration
- **fcc-generation-planning** owns partial/full regeneration specs, attempt budgets and re-cover plans; this skill
  hands it the repair sheet and receives the new version for review.
- **fcc-editing** owns trims, cut-aways and conform; **fcc-cinematography** is consulted on reframes that change
  composition; **fcc-color** owns grade and colour pipeline; **fcc-technical-qc** measures flicker and screens;
  **fcc-review** gives the independent eye; **fcc-provenance-consent** checks consent scope for any edit of a real
  person's likeness or voice.
