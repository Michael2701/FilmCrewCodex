# Frame suitability — <unit> <start|end> frame

<!-- Owned by fcc-consistency-references. One sheet per candidate start/end frame; results go into the pack's
     frames[].suitability. Judge the ENTIRE frame first, then 100 % contact crops. UNKNOWN is not PASS.
     FIXED: unit, reference id + sha256 under review. VARIABLE: results and evidence. -->

- Unit: `<SC-xx/Sxx>` · Kind: start | end · Reference: `REF-…` v<n> sha256 `<…>` · Pack: `RP-…@<v>`
- Shot record: `<path#unit>` · Ledger state: `<ledger id>` · Camera spec: `<path#unit>` · Identity spec: `IDS-…@<v>`

| Id | Check | Class | Result (pass/fail/unknown/n/a) | Evidence (what you saw or measured) |
|---|---|---|---|---|
| FS-01 | Before-state (start) / end state (end) equals the ledger | D + J | | |
| FS-02 | Whole-frame identity of every character (face, age, build, hair, wardrobe) | J (M tripwire) | | |
| FS-03 | Relative scale vs canon heights and furniture (CK-13.D2 expectation, CK-13.M1 measurement) | D + M | | |
| FS-04 | Presence: everyone in view per shot record; no extra/doubled people | D + M + J | | |
| FS-05 | Set fidelity vs plate/render (sides, openings, windows; no redraw) | M + J | | |
| FS-06 | Camera matches spec (size, height, angle, perspective) | D + M | | |
| FS-07 | Light continuity (key direction vs set, time of day, colour) | M + J | | |
| FS-08 | Wardrobe/props state for the story day; recurring props match references | J | | |
| FS-09 | Whole-frame integrity (seams, sharpness/grain match, limbs, contact) | J + M | | |
| FS-10 | Native resolution and sharpness at full size; no silent upscale | D + M | | |
| FS-11 | Room for the planned action inside frame; no occluded detail the action will expose | J + previs | | |
| FS-12 | No guide leakage (proxies, markers, grids) | J | | |
| FS-13 | Identity-critical faces large enough and visible | D + J | | |
| FS-14 | Expression/posture match the performance spec start, not the reference portrait | J | | |
| (end only) | Motion start → end achievable in the planned duration (previs distances, reach) | D + J | | |

Verdict: PASS | FAIL | UNKNOWN — <one line>. Failed checks route to: <earliest artifact per references/start-end-frames.md>.
Validation is not approval: approved by `<owner approval id | delegation id + DD id>` on `<date>`.
