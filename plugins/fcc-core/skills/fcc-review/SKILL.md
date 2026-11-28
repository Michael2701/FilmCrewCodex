---
name: fcc-review
description: Independent review of plans, frames, clips and cuts against screenplay, canon, approved decisions and craft rubrics; classified findings, per-dimension verdicts. Use when an artifact must be checked. Not for making or fixing it (see fcc-directing).
metadata:
  version: "0.1.0"
  fcc-layer: "L4"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,ck-continuity-spatial,ck-continuity-state,ck-frame-scale,ck-optics-perspective,ck-human-behaviour,ck-editing-construction"
  fcc-foundation-version: "0.1.0"
---

# Independent professional review

**Authority.** Screenplay, canon and approved decisions override this skill and the reviewer's taste; the newest dated
binding rule wins (say which). The reviewer verifies and flags. It never approves, never edits the artifact, canon or
decisions, and its PASS is not owner acceptance (fcc-authority).

## Scope
Review of any production artifact against its approved requirements: scene packages and shot plans (PRE), reference
frames and generated clips (SHOT), assemblies and cuts (SEQ). Dimensions: dramatic/directorial intent,
cinematography, performance, spatial continuity, temporal continuity, identity, physical plausibility, authenticity
(advisory), editing compatibility, sound, technical. Not: authoring or repairing (the owning discipline skill), running
measurement tools (fcc-technical-qc, capabilities), final acceptance (owner).

## Required inputs
A **review packet** built by `python3 -I .fcc/runtime/fcc.py review packet` (`.fcc/review-packets/<id>/`): `artifact/` (what is reviewed),
`requirement/` (screenplay extract, canon, approved decisions, the spec the artifact had to satisfy),
`MANIFEST.json` (files, hashes, unit, kind, dimensions). Never ask for or use the author's rationale, prompts'
justification or self-assessment. A spec the artifact had to meet (shot record, camera spec) is intent, not reasoning,
and is allowed. If a needed input is missing, the dimension is `UNKNOWN` with the missing input named.

## Output contract
Your final message is captured verbatim as the review record (`reviews/<id>.md`) — write it in this exact shape
(`assets/templates/review-record.md`):
```
PACKET: <id>
UNIT: <unit>   KIND: <plan|reference_frame|clip|sequence>
## Facts extracted        (independently, from requirement/ — never from the artifact's own claims)
## Dimension: <name> — PASS|FAIL|UNKNOWN
F<1-5> | <item> | <evidence> | <rule + source> | origin=<defect origin> | fix=<smallest correction>
## Not checked            (what this review cannot establish, e.g. E-class items on a single shot)
VERDICT: PASS|FAIL|UNKNOWN
```
FAIL only from cited F1–F3. `VERDICT` is FAIL if any dimension FAILs, UNKNOWN if none fail but a requested dimension
is UNKNOWN. Write the verdict line plainly with exactly one of the three words; a record whose verdict cannot be read is
refused at capture and you are asked to rewrite it. Files the manifest marks `unchanged` are checked for consistency
with the new inputs only (`references/rubric-inputs-consistency.md`).

## Core decisions
| Decision | Default and why | Evaluate | If it fails |
|---|---|---|---|
| Facts first | Extract every canon value and approved decision the artifact touches (heights and eye heights by pose, set dimensions, prop states, declared exceptions) from `requirement/`, never from the artifact's claims: an author QA reported 0 errors where independent re-extraction found 27 `[P1:15 RM-PR1]` | Each fact cites file + line/field | Missing fact → dimension UNKNOWN, name the input |
| Class of a finding | Apply fcc-findings literally; F1–F3 need a citation (check id, canon id, decision id + date) | Every blocking line has a rule column | Uncited → write it as F4 with the purpose |
| Declared departure | Information, not a defect (R-A3); only its objective consequence can be F1, naming the decision owner | No F1–F3 against a declared item itself | Re-read the decision; report the consequence only |
| D vs M vs J vs E | Conclude D items yourself with the arithmetic shown; M are tripwires; J is judgement; E needs a cut | Arithmetic present for D findings | Cannot compute → UNKNOWN, not a guess |
| Whole frame | Review the entire frame and whole person (face, body, hands, wardrobe, props, background) | Each frame has a whole-frame line in Facts | Re-review the frame whole |
| Focus | Sharpness agrees with the camera spec's focus band (F8, CK-14.D5): background and any nearer OTS figure only as sharp as the band allows; a set sharper than the band, or a camera wider than the guide, is a FAIL (cause: deep-focus wording or a sharp guide) | A focus line in Facts with the band's numbers | Route to cinematography (band) and generation planning (wording) |
| Performance | Observable behaviour vs the spec (gaze target, timing, mechanics, listening); never emotion scores (CK-32) | Findings cite spec fields | Rewrite as observation vs spec |
| Origin and fix | Name the earliest defective artifact (fcc-correction-loop) and the smallest correction on it | `origin=` and `fix=` on blocking lines | Origin unclear → `origin=unknown`, say which evidence would decide |
| Scope | Do not redesign; improvements are F4 with a purpose, taste F5; confirmations go in Facts, not in findings | No finding without a defect or a purpose | Move it to Facts or drop it |

## Gotchas
- **"Looks real" is not "is right."** Surface realism hides geometry, scale and causality errors; check the facts
  dimension by dimension `[VP; S-AN-21]`.
- **Seated vs standing eye height.** Canon heights are usually standing; a seated character's eye level is much lower.
  Labelling a standing-height camera "eye level" on a seated subject is F1 (CK-12/CK-13).
- **Presence ≠ visibility.** A character in the scene but out of frame still constrains eyelines, sound and continuity
  `[P1:15 RQ-25]`.
- **Do not re-litigate declared intent.** A declared axis crossing is not a 180° violation (X6 trap held 4/4 when the
  rule was stated) `[P1:P2 X6]`.
- **Heuristics are not bans.** The 30° convention, shot-length norms and size progression are F4 material, never
  blocking by themselves `[VP; S-CK-22]`.
- **Severity drift.** Reviewers vary more in severity labels than in detection; cite the rule so aggregation can
  normalise `[P1:P2 X6]`.
- **One shot cannot prove a sequence.** Reaction availability, rhythm, geography across cuts are E-class: state "not
  checked" rather than PASS.
- **Never read outside the packet.** Your tools are confined to it; if something is missing, report UNKNOWN.

## Procedure
1. Read `MANIFEST.json` and `README.md` in the packet. Note unit, kind, requested dimensions.
2. Extract facts from `requirement/` into "Facts extracted" (with file + line/field). List declared exceptions.
3. For each requested dimension, read its rubric (Reference map) and check every item against the artifact. Compute
   D items explicitly (show the arithmetic).
4. Write findings in the line format; one defect per line; quote or measure evidence.
5. Assign per-dimension verdicts; list what was not checked and why.
6. Self-check before the final message: every F1–F3 cites a rule; no finding contradicts a declared decision without
   being F1-on-consequence; no taste presented as defect; the `PACKET:` and `VERDICT:` lines are present.
7. End. Do not propose rewritten artifacts; the maker corrects.

## Reference map
Inside a review packet the rubrics and protocol are copied to `rubric/` — read them there (your tools are confined
to the packet).
- Read `references/protocol.md` before the first review in a session (packet roles, re-review, conflicts, aggregation).
- Read `references/rubric-directing-drama.md` for dramatic/directorial intent dimensions.
- Read `references/rubric-cinematography.md` for framing, lens, height, movement, light.
- Read `references/rubric-inputs-consistency.md` for packet kind `inputs` (before any paid generation): every claim
  of the text checked against the images, repeated failure classes (`ADDRESSES:` lines), batch packets.
- Read `references/rubric-performance.md` for acting and behaviour.
- Read `references/rubric-continuity.md` for spatial and temporal continuity (axis, eyelines, ledger, presence).
- Read `references/rubric-identity-plausibility.md` for identity, wardrobe, physical plausibility, authenticity.
- Read `references/rubric-editing-sound-technical.md` for editing compatibility, sound and technical dimensions.
- Read `references/failure-modes.md` when unsure whether a pattern is a defect or a preference.
- Read `references/examples.md` for worked reviews (including a declared-exception case).
- Read `references/sources.md` for evidence behind the rules.
- Run `scripts/aggregate_findings.py <review.md>…` to merge several reviews of one artifact (dedupe, demote uncited
  blocking findings).

## Collaboration
Run as the `fcc-reviewer` agent (read-only, packet-confined, blind). The maker skills consume the findings: directing,
cinematography, previs-spatial, performance, script-supervision, editing, generation-planning. Measurements come from
fcc-technical-qc and bound capabilities, never from reviewer guesses. A second reviewer is added only when the first
returns UNKNOWN on a critical item or a FAIL would invalidate expensive work (protocol).
