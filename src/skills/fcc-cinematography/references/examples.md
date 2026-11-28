# Worked examples

**Contents:** E1 Period drama, lamp-lit shot/reverse between an adult and a child (fictional) · E2 Walk-in shot with a
vertical crop, fixed on the wrong axis first (production evidence case, generalised) · E3 Interrogation room, near-lens
eyeline found before generation (fictional)

## E1 — *The Keeper's Daughter* (fictional, 1890s lighthouse, night interior)
**Beat.** The daughter (canon height 1.20 m, standing eye 1.10 m) asks her father (canon 1.80 m, seated on a 0.45 m
stool, seated eye 0.83 m above the seat → 1.28 m) whether her mother will come back. He cannot answer. Purpose: "we
feel the size of the question for her and the weight of the silence for him".

**Requirements.** Two singles, priority must: her face MCU at start/key/end, three-quarter; his face MCU with the
silence held at the key moment (5.5 s). Must-be-absent: none (his shoulder may frame her single, priority prefer).
Eye level: *hers* for her single, *his* for his single, both relation level — equal footing, because the scene is
about two people meeting the same loss. Lens range 35–50 mm (format: Super 35-sized 24.9 × 14.0 mm active area,
horizontal fit, 16:9). Stop condition 300 candidates, fallback: over-the-shoulder two-shot.

**Decisions (delegated, recorded in `decisions_applied`).**
- Distance first: 1.20 m for both singles, the intimacy of a person at the table, and the same distance so the room's
  depth matches across the cut (CK-14.D3, CK-19.D1).
- Lens second: 40 mm. Frame height at 1.20 m = 14.0 × 1.20 / 40 = 0.42 m (F2). Her ratio 0.42 / 1.20 = 0.35 → MCU;
  his 0.42 / 1.80 = 0.23 → MCU. Equal frame heights, both MCU in the production table.
- Heights: her single at 1.10 m, his at 1.28 m (canon pose numbers; his seated value from seat + seated eye, not a
  fraction of 1.80 m).
- Considered and rejected: his single from *her* eyeline (camera 1.10 m → a = atan((1.10 − 1.28) / 1.20) = −8.5°, a
  low angle). That reads as her point of view of a powerful father; the beat is shared grief, so it was not chosen.
  Had it been, `eye_level.motivation` and the POV declaration (CK-07) would carry the reason.
- Light: one oil lamp on the table between them is the only source (lighting plan P1, on in every shot). Key from the
  lamp side in both singles — the lamp is in the same place in the world, so it falls on opposite sides of frame
  across the cut. No fill, as candle-lit period practice did `[VP; S-CK-29]`; shadow sides go dark by intent.
- Focus: f/2, c = 0.025 mm (stated criterion), D = 1.20 m → DoF ≈ 2·2·0.025·1.2²/40² ≈ 0.09 m (F8): eyes only. The spec
  says so, so nobody "fixes" the soft ears.

**Verification.** camera.verify: both singles MCU, eyes level within 1°, gaze-to-lens 26° and 24°, nothing occluding.
Hand-off: look intent to colour (warm lamp, deep blacks, skin priority); generation-planning gets world-term light
("lamp on the table between them, east of her, west of him").

## E2 — Walk-in shot, vertical crop, fix on the wrong axis (production evidence case, generalised)
**What happened** `[P1:EXP EXP-04-04, EXP-04-05, OS-22]`. A static 35 mm camera at roughly the walker's eye height held
a character walking toward it. Geometry showed the head top leaving the top of frame from about 2.6 s, when the end
mark was about 0.8 m from the lens. The first approved fix was a horizontal pan. A pan rotates about the vertical
axis: it cannot move a point vertically in frame. The approved and applied correction was an upward tilt follow of
about 6°, over the 0.4 s before the defect, same position and lens.

**How to reach the right fix (procedure).**
1. Finding: `F1 | S-x | head_top leaves frame top from t=2.6 s | CK-11.D2; CK-15.D3 | origin=camera-placement`.
2. Axis of the defect: vertical (image y beyond VFOV/2). Candidate parameters on that axis: pitch, camera height, or a
   wider lens. Off-axis parameters (yaw, track) are excluded before anyone argues taste.
3. Choose by intent: the end frame must stay a medium shot on the same lens, so neither widening nor raising the
   camera (which would change the angle onto the eyes) — a tilt follow.
4. Re-verify over the whole shot, at every sample, and the checks it feeds (headroom at the end frame, the next cut).
5. Record: the approved pan is superseded by the newer dated decision; the tilt is the current rule (R-A1).

**Limits of the evidence.** The fix passed the executor's own mesh-level checks; it has had no independent review and
no generated video `[P1:EXP EXP-04-06]`.

## E3 — *Cold Room* (fictional contemporary thriller, interrogation)
**Beat.** The suspect looks at the detective and lies. Requirement: suspect's face CU at the key moment, looking at
the detective by world identity, three-quarter; gaze-to-lens minimum 20° (project card for the bound generator;
`[HY]` provider data, not craft).

**First spec.** Camera beside the detective's head, 85 mm at 2.0 m: computed gaze-to-lens angle 11°. Generators drift
to camera gaze at small angles `[P1:15 RM-C3]`, so the flag (CK-18.D2) is a pre-generation finding, not a retry.

**Correction on the right parameter.** The defect is angular separation between the look and the lens, so the camera
moves laterally (track 0.55 m off the eyeline at the same distance) rather than changing lens. New angle 26°, still
three-quarter, CU unchanged (same distance and focal length), same side of the axis. One variable changed, recorded
in `tried`, re-verified.
