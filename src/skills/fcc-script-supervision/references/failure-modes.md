# Failure modes: script supervision and continuity

**Contents:** each row: failure → signature → diagnosis → correction → evidence. Rows are ordered from the cheapest to
catch (plan) to the most expensive (cut).

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Presence merged with visibility | Empty chair in a frame that shows someone's place; or every present person forced into frame and crowded generations | Ledger has one list for "in scene" and "in frame"; or `in_camera_field` never measured | Separate `present` and `visibility`; measure the field with `camera.verify`; add to `seen`, name the occluder, or re-stage | `[P1:15 RM-CS1, OS-05, RQ-25]` |
| No before-state | Start frame shows the event already done (wheel off, object already on the table) | `state_in` copied from the shot description or from `state_out` | Write `state_in` as the first moment; the event becomes a declared change | `[P1:15 RM-CS2]` (10 of 32 frames) |
| Prop swap | Recurring object changes identity between shots | Item catalogued without an approved reference; prompt-only description | Hero/story items get one approved, scaled reference (consistency-references); spec cites it | `[P1:15 RM-CS3]` (14 swaps in 32 frames) |
| Set dressing diverges from script | Object on the wrong surface in the built set or render | Dressing configured separately from the ledger | Ledger is the source; dressing config is checked against it; change request if the set is approved | `[P1:15 RM-CS4]` |
| Practical states undefined | Wrong or all burners lit; lamp on in one angle, off in the next | No per-shot practical state | Add the practical with state per shot; spec cites it | `[P1:15 RM-CS5]` |
| No handoff | Next scene/segment starts with unknown positions | No `exit_state` | Derive `exit_state`; ask directing when the script is silent | `[P1:15 RM-CS6]` |
| Unscripted attention prop | A lit match, weapon or phone appears where the script has none | Spec or reference set carried the prop outside its scripted shots | F1 against the script; remove from the spec; ledger lists where it is scripted | `[P1:15 RM-O3]` |
| Hand not on object | A hand turns a knob in the air; held item has no hand | Holder recorded without hand or contact | Record holder + hand + contact point; generation spec names the hand | `[P1:15 RM-O1]` |
| Screen-relative eyeline | Actor looks into the lens; look lands on the wrong person | Target written as "right of frame" or missing | World-id target; compute gaze-to-lens angle; route near-lens geometry to the camera spec | `[P1:15 RM-E3, RM-C3]` |
| Eyelines miss across the cut | Both characters look the same way at the cut | Each set-up solved alone | Cut-pair check on geometry before generation; re-cover as singles if generation cannot hold the eyeline | `[P1:15 RM-E1, RM-E4]` |
| Direction flip in a walk | Character swaps screen side mid-movement | Coverage from opposite sides of the line | Same camera side, a neutral shot between, or a declared reversal | `[P1:15 RM-E2]` |
| Handoff side or timing implausible | Object leaves picture-right and enters from the right; flight across a cut too long | Exit/entry not recorded | Record exit/entry sides and exit-to-entry time; edit measures onsets | `[P1:15 RM-E6, RM-O2]` |
| Line not covered | A line exists in the script and in no set-up | Shot list written from beats, not lines | Lined-script check; add or extend coverage (editing decides) | CK-25.D1 |
| Speaker never on screen | Editor has no on-screen option for a line | Coverage design | F4 to editing/directing unless O.S. by script or decision | CK-25.D1, fcc-findings example |
| Self-certifying checks | "0 errors" from a checker run on the author's own markup while the markup is wrong | Same author for markup and check | Independent re-extraction from the screenplay (fcc-review) | `[P1:15 RM-PR1]` |
| Convention ambiguity | Positions mirrored or "south" misread | Axis convention unstated | `frame_of_reference` field; F1 when two specs disagree | `[P1:15 RM-PR2]` |
| Silent contradiction resolution | One source quietly edited to match another | Supervisor acting as decision-maker | Newest dated rule wins (say which) or a question with both texts | `[P1:15 RQ-02, RQ-34]`, fcc-authority |
| Over-enforcement | Budget or takes spent on non-salient mismatches | Uniform pixel strictness | Rank by salience; accept-for-performance through a recorded decision | CK-22, `[S-CK-01, S-CK-30]` |
| Identity checked on the face only | "Same" character visibly a different person (build, age) | Face-embedding check only | Whole-person check (age, build, costume, face) on the whole frame; metric margin over the next-closest character | `[P1:15 RQ-27, OS-07]` |
| Consumable reset across generated shots | Glass refills, cigarette unburns, food reappears | Independent generations, no state in the spec | Per-shot consumable state in ledger and spec; review checks it | `[S-P3-ss-02; 06 §1.17]` |
