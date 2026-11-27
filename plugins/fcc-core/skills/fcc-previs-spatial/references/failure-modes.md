# Previs and spatial failure modes

**Contents:** table (failure → signature → diagnosis → correction → evidence) · origin routing

| # | Failure | Signature | Diagnosis | Correction (earliest artifact) | Evidence |
|---|---|---|---|---|---|
| P-01 | Blocking on paper only | People through people or tables, marks in walls; seven rounds of coordinate corrections | No walk-through against the model; decision-maker without the files | Convert to blocking data; blocking.validate at the declared depth; give directing the files and measurements | `[P1:15 RM-D1, RM-B2, RM-PR3]` |
| P-02 | Validation depth discovered, not declared | Each round finds a new class (cylinders → meshes → reach/force → stoop → heads) | Depth not fixed upfront | Declare depth by risk in the blocking; run it fully; batch findings | `[P1:15 RM-PR4, RQ-04]` |
| P-03 | Endpoint-only checking | Leaf crosses a route mid-move; head leaves frame mid-shot | Only marks and first/last frames checked | Sample swept paths and door arcs; key moments always included | `[P1:15 RM-B3, RM-C5; P1:EXP EXP-03-04]` |
| P-04 | Door physics ignored | Actor inside the sweep; hand off the handle at 83°; ~720 N grip near the hinge | Doors modelled as openings, not leaves | Model hinge/latch/swing/handle and states; check reach; force at deeper depth | `[P1:15 RM-B3]` |
| P-05 | Unreachable contact | Knob "held" in the air; pick-up point inside a wall | Interaction target not specified or not checked | Every contact has a world target and hand; reach check; pose the pick-up | `[P1:15 RM-O1, RM-B2, RM-O4]` |
| P-06 | Wrong pose height | Child's head at the table top; four cameras re-solved | Seated height from one ratio of stature | Seat height + seated eye height from canon; regression tests over statures | `[P1:15 RM-H2]`; CK-13.D2 |
| P-07 | Proxy resized for composition | Child "on the table", doll-like; or adult and child almost equal | Scale set by a pixel box or a generator prior | Canon metric proxy; never resize; scale QC from the camera model | `[P1:EXP EXP-02-03, OS-01; P1:15 RM-H1]` |
| P-08 | Convention ambiguity | "South" misread; door moved across a toilet | Axes/handedness not stated in the hand-off | One axes block in every spec; convert once, test with a known point | `[P1:15 RM-PR2; P1:EXP EXP-04-09]` |
| P-09 | Text-derived views | Reverse angle puts the stoves on the wrong wall (4 of 4); wrong room through a door | Views made from descriptions, not geometry | Derive all views from one model version; overlay check per frame | `[P1:EXP OS-12, OS-18]`; CK-10.D1 |
| P-10 | Realism approval read as geometry approval (or the reverse) | Beautiful plate with a free-standing stove where the model has a corner; correct room rejected as "fake" | One verdict for two questions; weak line check | Separate approvals; region-class overlay; realism pass that does not move geometry | `[P1:15 RM-PD3, RM-PD6; P1:EXP OS-03]` |
| P-11 | Silent assumptions | Elevations (stove, table, shelves) guessed and built upon | Model incomplete in z | List assumptions; confirm with production design before dependent work | `[P1:15 RM-PD5]` |
| P-12 | Presence confused with visibility | Empty chairs where people should be; or everyone forced into frame | Ledger and shot requirement merged | Compute in-frustum presence; shot spec lists who must be seen; off-screen people implied | `[P1:15 RM-CS1, RQ-25; P1:EXP OS-05]` |
| P-13 | Self-certified verification | "1,222 checks, 0 errors" over wrong markup | Checker and markup by the same author | Independent re-extraction from source text; validators with positive and negative controls | `[P1:15 RM-PR1, RQ-14]` |
| P-14 | Endless camera search | Searching for a frame that hides background people after the director had moved on | No priority or stop condition | Requirement priorities and stop condition; return options | `[P1:15 RM-D5, RM-B5]` |
| P-15 | Fix verified on the wrong axis | Approved pan for a vertical crop | Fix named, not measured | Re-verify the fix against the defect's axis over time | `[P1:EXP OS-22; P1:15 RQ-33]` |
| P-16 | Cut-level blindness | Both characters look picture-right across a cut; sides swap on a walk | Set-ups verified singly | continuity.check_cuts per pair; declare crossings | `[P1:15 RM-E1, RM-E2]` |
| P-17 | Over-depth | Force and stoop simulation for a static two-hander delays the slice | Depth not scaled to risk | Choose the level by risk; record why | `[P1:15 §8]` |
| P-18 | Counter as QC | "people == 3" accepts a frame with wrong anatomy | Count stands in for placement | Full-frame and contact-crop inspection against the proxy render | `[P1:EXP EXP-02-05]` |

**Origin routing (fcc-correction-loop).** environment-geometry → model / production design; character-proportions →
proxy or canon (change request); blocking → blocking data within intent, else directing; camera-placement → camera
spec (cinematography for creative fields); technical-execution (wrong units, wrong file, default sensor) → re-run the
instrument with the fix. Never fix a downstream spec to match a wrong upstream one.
