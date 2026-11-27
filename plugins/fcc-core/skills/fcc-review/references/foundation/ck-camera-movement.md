---
id: ck-camera-movement
title: Camera movement
version: 0.1.0
concepts: [CK-15]
---
# Camera movement

**Contents:** CK-15 Camera movement (types · motivation · physical plausibility · checks)

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

**Shared rules for this cluster.** Layer L3. Movement types differ in what they change: pan, tilt and roll rotate the
camera (about the entrance pupil: no parallax, perspective unchanged); dolly, track, crane and pedestal translate it (parallax; perspective
changes with distance, CK-14 F4); a zoom changes focal length only (field of view and magnification, not
perspective). Missing inputs → UNKNOWN, never PASS `[P1:15 RQ-02]`. Check definitions are `[AR]`/`[AI]` proposals
unless a source is given.

## CK-15 Camera movement
- **Principle.** Pan, tilt, track/dolly, crane, handheld, stabilised (Steadicam/gimbal), zoom, whip pan; following
  shots and reframing `[VP; S-CK-28]`.
- **Purpose.**
  - Movement reveals or conceals offscreen space (a tilt that builds suspense), links places or characters (a pan),
    gives omniscience (a crane), and expresses spontaneity or instability (handheld; vérité and Dogme associations)
    `[VP; S-CK-28]`.
  - Speed carries meaning: a slow pan reveals, a fast pan signals urgency `[VP; S-CK-28]`.
  - Technical: movement can carry the viewer across the axis of action legitimately (arcing moves, CK-17)
    `[VP; S-CK-32]`, and a short corrective move can keep a subject in frame through an action.
- **Applies when.** Any shot in which the camera moves or reframes; cut points into or out of a moving shot.
- **Consequences.**
  - Followed: **motivated movement**: the camera moves with or because of a character, an action or a dramatic shift,
    and starts and stops on purposeful frames `[AP; PK]`. Unobtrusive reframing keeps the action primary
    `[VP; S-CK-28]`.
  - Unmotivated violation: the move becomes the subject; moves that start late, drift or land on nothing; cutting
    from moving to static shots without a motivated settle `[PK]`. Implied head rotation without a vestibular signal
    can cause discomfort `[VP; S-CK-01]`.
- **Legitimate exceptions.**
  - Unmotivated or "authorial" movement as a signature: Yale notes that von Trier keeps Steadicam jerkiness in *Dancer
    in the Dark* as a marker of authorial intervention `[VP; S-CK-28]`.
  - Whip pans hide cuts `[VP; S-CK-28]`.
- **Intentional departure.** A canon movement rule ("handheld throughout", "locked-off tableau", "authorial drift") or
  a per-shot decision. Still required: start and end frames satisfy the shot's required content (CK-11.D2), and the
  trajectory is physically possible for the declared rig (`.D2`), unless the style is declared non-physical.
- **Violation signatures.**
  - A fix chosen by the name of a move rather than the axis of the defect: a horizontal pan approved to cure a
    vertical crop; the defect needed a tilt `[P1:EXP EXP-04-08, OS-22]`.
  - Framing verified at the start or end only, so the subject leaves the frame mid-move `[P1:15 RM-C5]`.
  - A move or viewpoint introduced only for variety `[P1:15 RM-C6]`.
  - **[AI]** The default "slow cinematic push-in" or orbit on every shot. Camera motion that obeys no physical rig
    (impossible accelerations, parallax inconsistent with the move). Motion that ignores the subject's action.
- **Checks.**
  - `CK-15.D1` Move record: every moving shot records type (pan, tilt, roll, dolly/track, crane/pedestal, orbit, zoom,
    handheld), start and end camera states, timing (start, end, ease), and motivation (the character, action or beat
    it follows). Missing motivation → finding unless a canon movement rule covers it.
  - `CK-15.D2` Physical plausibility (CG or previs camera): velocity, acceleration and jerk along the trajectory stay
    within the limits the production sets for the declared rig; translation and parallax agree (a "pan" with
    parallax, or a "dolly" without it, is mislabelled).
  - `CK-15.D3` Framing over time: CK-11.D2 (required content in frame, F6 projection) is evaluated at key moments
    throughout the move, not only at its ends; a corrective move is re-checked against the defect's axis (vertical
    defect → tilt or pedestal; horizontal → pan or track) before it is recorded `[P1:EXP OS-22]`.
  - `CK-15.M1` From pixels: optical-flow estimate of the camera trajectory; smoothness and jerk metrics (motion
    smoothness is a standard generative-video metric `[VP-s; S-CK-27]`); parallax vs the declared move type.
  - `CK-15.E1` Cut points in and out of movement: settles, matched speeds, whether a moving-to-static cut reads.
  - `CK-15.J1` Is the movement motivated, or authorial by design?
- **Evidence.** Grade H/P. Sources: S-CK-28, -32, -01, -27 (snippet). Production: `[P1:15 RM-C5, RM-C6]`,
  `[P1:EXP EXP-04-08, OS-22]`. Gap: no inspected source on rig speed or acceleration norms; `.D2` limits are
  production-set, not sourced.
