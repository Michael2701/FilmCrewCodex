# Worked examples

**Contents:** 1 Domestic drama, small flat (evidence case) · 2 Night-time period western (non-evidence) · 3 Product
film with a hero object (non-evidence)

## 1 Domestic drama in a small flat (evidence case, generic wording)
**Situation.** Four people around a table, morning light from one window, a child and three adults. History: room
references generated before the set existed were mostly rejected; clips were made from start frames replaced the same
day; picks failed an independent audit `[P1:15 §2]`.

**Pack.** Built only after the set was approved as geometry. Environment and layout references are renders at each
shot's camera spec with canon-height proxies (geometry only, never in a copied slot). Identity references per
character: three-quarter left/right and full figure in the day-1 look, neutral expression, with the mother in frame
for the child's scale cue. Lighting reference: the window key rendered for the morning setup. Coverage matrix: 4
characters × 3 views × 1 light × 1 story day + set × 5 cameras; two `should` cells waived (profiles never seen).

**Frames.** Start frame S02: FS-01 caught the kettle already poured (the frame spec described the shot's content);
the origin was the shot record's start state, corrected there first, then the frame re-prepared. FS-04 flagged a
seated neighbour missing from the frame although the camera sees his place.

**Lock.** Delegation `reference_lock: owner` → approval draft with the four inputs; the owner signed; the generation
spec names references by id only. A later note about a wall stain produced a change-impact list (6 locked units, 2
accepted) and the owner chose "fix in grade for accepted, re-render the plate for the rest" — nothing accepted was
rerolled `[P1:EXP OS-11]`.

## 2 Night-time period western (non-evidence production)
**Situation.** A 1880s railway halt at night: a station master (lantern), a stranger in a long coat, rain from shot
5. Seven shots, three cameras, the lantern is the key light and moves.

**Pack design.**
- Lighting is the hard part: lighting references per lantern position (held at chest, hung on the hook), each with
  the key direction recorded relative to the set, plus a moonlight fill reference; colour temperature recorded for
  the lantern (warm) vs moon (cool) (CK-23, CK-34).
- Wardrobe states per shot: dry coat (shots 1–4), soaked coat (5–7) — two costume references, never mixed in one call;
  the rain transition is an intended change in the look sheet.
- The stranger's face is shadowed by a hat brim in most shots; identity-critical shot 6 (the reveal) gets a
  reference at the shot's face size and lantern angle; elsewhere identity rests on silhouette, coat and hat
  (distinguishing features from fcc-casting-identity).
- End frame for shot 3: the lantern on the hook (state needed by shot 4's start), checked for reach from the
  station master's mark in previs.
- Drift policy: face metric left uncalibrated (faces mostly shadowed) and advisory; silhouette and coat checked by J.

**Checker run.** RP-D4 failed a `must` cell (stranger, three-quarter right, lantern-on-hook light) → prepared; RP-D5
caught shot 5's spec still pointing at the dry-coat costume reference (status superseded for that unit) → spec fixed.

## 3 Product film with a hero object (non-evidence production)
**Situation.** A 30-second film for a mechanical wristwatch; the watch is the "character". Invariants: case shape,
dial layout, hands, logo position, strap colour; variables: setting, light, camera path.

**Pack.** Identity references of the watch at the four angles the shots use, plus a neutral grey-card reference for
colour comparison (grading may shift perceived colour) `[P1:14 §4]`; a scale reference on a wrist. Text on the dial is
an invariant judged on the whole frame at native size; garbled lettering is a reject, not a regeneration loop — the
route is an approved-asset replacement chosen by the generation planner. End frame for the final shot pins the dial
reading 10:10. The lock covers watch references and the plate; the start frame of shot 2 failed FS-10 (upscaled
reference) and was regenerated at native size before lock.
