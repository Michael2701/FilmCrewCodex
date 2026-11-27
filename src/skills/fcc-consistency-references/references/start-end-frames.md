# Start-frame suitability and end-frame requirements

**Contents:** Why frames are special · Start-frame checks · End-frame requirements · Verdict and approval · Correction
routes

## Why frames are special
For image-to-video and keyframe methods the start frame *is* the shot's first frame: every defect in it is carried
into every following frame, and a video model does not add detail the frame lacks `[AI; P1:06 §1.1; P1:EXP OS-06]`.
Approve stills before video; lock accepted frames `[P1:EXP EXP-07-04, EXP-12-01]`. Whether an end frame is supported,
and how strongly it binds, is a capability fact (T4 card), never assumed from another model `[P1:EXP EXP-10-02]`.

## Start-frame checks (template `assets/templates/frame-suitability.md`)
| Id | Check | Class | Evidence |
|---|---|---|---|
| FS-01 | Before-state: the frame shows the shot's first moment, not its event already done; matches the ledger start state | D (ledger) + J | 10 of 32 frames showed the event done `[P1:15 RM-CS2]` |
| FS-02 | Whole-frame identity: every character reads as canon (face, age, build, hair, wardrobe) on the entire frame | J (M tripwire) | `[P1:15 RQ-27]` |
| FS-03 | Relative scale vs canon heights and furniture (expected head-top gap from the camera model) | D expectation + M measure | CK-13.D2/M1, `[P1:15 RM-H1]` |
| FS-04 | Presence: everyone the shot record says is in view is there; no extra or doubled people | D (ledger) + M count + J | `[P1:15 RM-CS1, RM-G1]`; counts are tripwires `[P1:EXP EXP-02-05]` |
| FS-05 | Set fidelity vs the plate/render: furniture sides, openings, windows; no redrawn room | M (region/overlay) + J | `[P1:15 RM-PD3, RM-PD4]` |
| FS-06 | Camera matches the spec: framing size, height, angle, lens perspective | D (spec) + M | CK-12.D1/D2, CK-14 |
| FS-07 | Light continuity: key direction and time of day match the lighting reference and neighbours | M + J | CK-23.M1 |
| FS-08 | Wardrobe and props state for the story day; recurring props match their reference | J | CK-22, `[P1:15 RM-CS3]` |
| FS-09 | Whole-frame integrity: no seams, mismatched sharpness or grain, floating or cut-off limbs, contact plausible (feet, seats, hands) | J + M (region sharpness ratio) | `[P1:15 RQ-22; P1:EXP OS-01]` |
| FS-10 | Native resolution and sharpness at full size; resolution ledger shows no silent upscale | D + M | `[P1:15 RQ-26; P1:EXP OS-06]` |
| FS-11 | Room for the action: the planned motion fits inside frame and does not need the generator to invent what the frame hides (occluded set pieces in an actor's path tend to be redrawn) | J + previs | `[P1:EXP OS-15]` |
| FS-12 | No guide leakage: proxies, markers, grids from layout references absent | J | `[P1:15 RM-G5]` |
| FS-13 | Identity-critical faces large enough and visible (not back-turned) at the start if identity must hold | D (face px) + J | `[HY; P1:EXP OS-16]` |
| FS-14 | Expression and posture match the performance spec's start, not the reference portrait | J | `[P1:15 RM-P1, RM-P4]` |
Inspect the full frame first, then contact crops at 100 % (hands on objects, feet on floor, seated contact) `[P1:EXP
EXP-02-08, EXP-07-05]`. Never approve on a crop alone.

## End-frame requirements
Prepare an end frame when the shot must land in a specific state the method cannot otherwise guarantee: an object
placed on a named surface, a door closed, a character at a mark for the next shot's start, a handoff across a cut
`[P1:15 RM-O4, RM-E6]`. In the reference project, explicit ordering words did not stop an action happening at the
wrong time, while splitting the shot or pinning first and last frames worked `[P1:EXP EXP-08-01]` (model-specific,
T4). Requirements:
- The end frame equals the shot record's end state and the next shot's start state (ledger), same set, light and
  wardrobe as the start frame (FS-02…FS-10 apply).
- The motion between start and end is physically achievable in the planned duration (distance, reach, timing from
  previs) — otherwise the generator invents a jump.
- If the method has no end-frame support, record the requirement and route it to fcc-generation-planning (split,
  re-cover, insert) instead of hoping.

## Verdict and approval
Record each check `pass | fail | unknown | n/a` with evidence; verdict PASS only when nothing fails and nothing is
unknown; the checker enforces this (RP-D8). A PASS is a validation, not approval: the frame becomes `approved` only
through the delegated decision (recorded) or the owner's signed approval, as the delegation's `reference_lock` mode
requires (G-REF-FRAME).

## Correction routes
| Failed check | Earliest artifact to fix |
|---|---|
| FS-01, FS-04, FS-08 | continuity ledger / shot record (fcc-script-supervision), then the frame spec |
| FS-02, FS-13, FS-14 | identity reference or performance spec; identity spec if ambiguous |
| FS-03 | identity spec numbers → proxies → layout reference → generation spec |
| FS-05, FS-12 | layout/environment reference (re-render from the approved set) |
| FS-06 | camera spec (fix on the axis of the defect, `[P1:15 RQ-33]`) |
| FS-07 | lighting reference / plan |
| FS-09, FS-10 | method (avoid assembly; regenerate whole frame at native size) |
| FS-11 | blocking or shot design (previs, generation planning) |
