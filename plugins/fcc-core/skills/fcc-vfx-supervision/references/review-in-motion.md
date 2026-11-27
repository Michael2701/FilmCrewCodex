# Review of composites, cleanup and AI-artefact repair

**Contents:** Protocol · Check catalogue (VFX-P, L, I, R, V) · Finding lines · Verdict and hand-off · Evidence

## Protocol
1. **Exact version.** Review the file whose hash is in the sheet; record it.
2. **Full frame rate, native resolution, whole frame.** Play at the delivery rate (exact rational), at 100 %; then
   step frame by frame over the repaired region and its boundary. Stills and contact sheets are supporting evidence
   only; they cannot accept a temporal fix `[P1:EXP OS-14]` (CK-36.M1).
3. **Whole used interval plus handles.** Check the full interval the edit uses, and the handles the editor may need
   `[P1:15 RM-G5]`.
4. **Before/after diff.** Difference against the previous version: change must be confined to the declared region and
   window; anything else changed is a finding (`VFX-R4`) `[P1:15 RQ-15]` `[AR; 06 §1.20]`.
5. **Whole-frame integrity.** Scale against furniture and people, grounding and contact, edge cuts, light and sharpness
   match across elements `[P1:EXP OS-01]` `[P1:15 RQ-22]`.
6. **Screens.** Request `qc.frames` on the new version (people count, identity, flicker, text, set redraw); calibrated
   screens may flag, never accept `[P1:15 RQ-14]` `[P1:EXP X-02]`.
7. **In the cut.** Watch the shot with its neighbours at speed: does the repair read, does colour or grain jump at the
   cut (CK-36.E1, CK-22.E1)?
8. **Independent eye** for composites and for any face-adjacent repair: an fcc-review packet with the artifact and the
   intent, without the author's reasoning `[P1:15 RQ-03]` `[P1:EXP OS-08]`.

## Check catalogue
| Id | Check | Class | Pass rule |
|---|---|---|---|
| VFX-P1 | Policy checked | D | Sheet cites the governing canon rule id and date for the chosen method; method not banned |
| VFX-P2 | Consent scope | D | Any change to a real person's likeness/voice is covered by a consent record (fcc-provenance-consent) |
| VFX-L1 | Ladder order | D | Every cheaper rung has a rejection reason; the chosen rung is the cheapest unrejected |
| VFX-L2 | Origin | J | Origin is model-limitation, stochastic or technical-execution; otherwise routed upstream |
| VFX-L3 | Resolution | D | Reframe/crop output ≤ native pixels on both axes; any upscale declared as its own step |
| VFX-L4 | Impact list | D | Regeneration rungs carry the list of affected locked shots and cost |
| VFX-I1…I8 | Integration targets | M/J | See `integration.md`; `n/a` needs a reason |
| VFX-R1 | Motion review | D (record) | Review record states rate (rational = delivery rate), native resolution, interval |
| VFX-R2 | Temporal stability | M + J | Flicker measure on the region and the whole frame; no visible pulse, swim or seam in motion |
| VFX-R3 | Boundary artefacts | J | No halo, chatter, seam or mask edge visible over time |
| VFX-R4 | Change confined | D/M | Diff outside region/window is empty within the measured tolerance |
| VFX-R5 | Whole-frame integrity | J | Scale, grounding, edges, light and sharpness consistent across the frame |
| VFX-R6 | In-cut review | E | Repaired shot judged in sequence at speed |
| VFX-V1 | Version and lineage | D | New version id, parent, ingredients and operation recorded; approval attaches to the new hash |

AI-artefact classes to look for in every repaired shot: morphing figures, extra or vanishing people and hands, garbled
text, boiling texture, light pulsing, objects popping, occlusion-triggered redraw of the set `[HY; 06 §1.15, §1.19]`
`[P1:15 RM-G5]` `[P1:EXP OS-15]`.

## Finding lines
```
F1 | SC-04/S07 v3 @1.10–1.42 s | window region luminance pulses ±6 % frame to frame; v2 stable | VFX-R2 / CK-36.M1 | origin=technical-execution | fix=replace per-frame recolour with a tracked single correction
F3 | SC-04/S07 v3 | composite used; canon policy P-02 (2026-11-15) bans composites in clips | VFX-P1 | origin=vfx-method | fix=withdraw v3; ladder from rung 1
F1 | SC-09/S02 v2 | crop 1.38× from 1280 px to 1920 px output | VFX-L3 / RQ-26 | origin=technical-execution | fix=reframe within native or re-cover
```

## Verdict and hand-off
The sheet's review block ends `PASS | FAIL | UNKNOWN` per check; overall PASS only with no open F1–F3. PASS is a
technical and craft validation, never acceptance: request owner or director acceptance for the new version
(`pending_approvals`) and record who accepted it `[P1:15 RQ-21]`.

## Evidence
Motion review and flicker measure `[P1:EXP OS-14]`; whole-frame integrity `[P1:EXP OS-01]`; temporal metric caveats
(flow warping error must be paired with a perceptual measure) `[VP; S-AN-18]`; artefact screens are tripwires
`[AR; 06 §3]`; blind review works `[P1:EXP OS-08]`.
