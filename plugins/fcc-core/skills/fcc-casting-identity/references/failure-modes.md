# Failure modes — casting and identity

**Contents:** Table · Diagnostic order

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Child normalised toward adult height | In frames, child and parent nearly the same height; plan numbers right | Generator prior; scale carried only in words; no measured check | Keep the spec; route to generation-planning (scale cue in references, layout reference at canon scale) and measure frames (CK-13.M1) | `[P1:15 RM-H1]` |
| Child shrunk or doll-like | Child tiny vs furniture, adult-shaped head and limbs | Size from a picture region or adult proportions scaled down | Spec: `basis: age-specific`; size from the canon number; previs proxies rebuilt | `[P1:EXP EXP-02-03, OS-01]` |
| Seated head at table level | Seated child or short adult framed with head cut or hidden by the table | Seated height as a fixed fraction of stature | Seat + sitting-height ratio; regression tests; re-check every camera that used the old value | `[P1:15 RM-H2]` |
| Contradictory relational wording | Two documents disagree ("waist" vs "chest") | Hand-written anchors | Delete wording; generate it from numbers (CI-D4) | `[P1:15 RM-H5]` |
| Camera at adult eye level on a child | Top of head only; steep unmotivated top-down | Child eye height not handed to cinematography | Publish the eye-height table; camera spec uses it (CK-13.D1) | `[P1:15 RM-H3, RM-C4]` |
| "Two different people" for one character | Same face, different age/build across shots; face metric passes | Invariants list only the face | Add age impression, build, silhouette, hair; review whole frames | `[P1:EXP OS-07]` |
| Identity swap or blend | Features of one character on another in a two-person frame | Similar characters; references not role-separated | Increase distinguishing features at casting; pack keeps one identity per reference | `[P1:EXP EXP-07-08]`, `[AI; P1:06 §1.1]` |
| Portrait pose leaks into performance | Characters stand "as for a passport", face the camera | Identity references doubled as pose references | Identity spec excludes expression/pose; pack separates roles | `[P1:15 RM-P4]` |
| Uncast character in a locked shot | Shot cannot be prepared; no identity or voice | Breakdown missed an implied or background character | Breakdown includes everyone; open question to the owner | `[P1:EXP EXP-10-01]` |
| Intended change reported as drift (or drift excused as change) | Reviewer flags ageing make-up; or real drift waved through as "story" | No `intended_changes` record | Record change with story point and decision | `[AI; P1:06 §1.1]` |
| Agent "casts" | `casting.status: cast` without a signed decision; options never shown | Authority confusion | Revert to options-prepared; present options | R-A4; `[P1:EXP X-17]` |
| Identity edited to fix framing | Spec height changed so a two-shot fits | Downstream problem pushed upstream into canon | Revert; delegated camera/staging fix or change request | fcc-authority |
| Real-person likeness without consent | Option built on a relative's photo or a performer's recording | Consent not considered at casting | Block; hand to fcc-provenance-consent | `[VP; S-GAP-17]` |
| Unit error | 165 instead of 1.65; script flags stature out of range | Mixed cm/m | Units block in metres; fix the value | CI-D1 |

## Diagnostic order (scale or identity defect seen downstream)
1. Is the spec complete and consistent? Run `check_identity_scale.py`. A finding here → origin
   `character-proportions` or `canon-ambiguity`; fix the spec (or ask if approved values conflict, R-A1 first).
2. Did previs proxies use the spec numbers (`character.inspect_geometry` vs spec)? No → previs defect.
3. Did the camera use the right eye height? No → camera spec.
4. Did the reference pack carry scale and whole-person identity? No → reference-preparation.
5. Did the generation spec state the numbers and references correctly? No → generation-specification.
6. All correct and the frame still fails twice → model-limitation; re-cover or change method (fcc-correction-loop).
