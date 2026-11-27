---
id: ck-point-of-view
title: Point of view
version: 0.1.0
concepts: [CK-07]
---
# Point of view

**Contents:** CK-07 Point of view (narrative and optical)

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

**Shared rules for this cluster.** Upstream: CK-18 (eyeline) and CK-13 (eye heights); downstream: CK-28 (montage).
Geometry uses the formulas of ck-optics-perspective (F1, F6). A check whose inputs are missing returns UNKNOWN, never
PASS `[P1:15 RQ-02]`. Check definitions are `[AR]`/`[AI]` proposals unless a source is given.

## CK-07 Point of view (narrative and optical)
- **Principle.**
  - *Optical POV*: a shot from approximately a character's eye position, normally cut next to a shot of the character
    looking `[VP; S-CK-28]`.
  - *Narrative POV*: whose knowledge and experience the film aligns us with; restricted vs unrestricted narration
    `[PK; S-CK-46]`.
- **Purpose.** It controls identification, suspense (what we know vs what the character knows) and surprise
  `[PK; S-CK-61]`. Technically, an optical POV is a camera with a fixed origin (the looker's eyes) and a fixed aim (the
  looker's gaze target), so it is the most computable shot in a scene.
- **Applies when.** Optical POV: whenever a shot is presented as what a character sees. Narrative POV: every scene,
  as a decision about whose knowledge the audience shares.
- **Consequences.**
  - Followed: the glance–object–(reaction) structure reads as "she sees this". Kuleshov-type context effects reportedly
    *depend* on POV editing being read as such. Persson's conditions (via Baranowski & Hecht): the actor does not look
    into the lens; the object shot is framed from the onlooker's perspective; glance shots before and after; matching
    environments; behaviour change before the cut; a reaction after; continuous soundtrack
    `[VP; S-CK-13 summarising S-CK-64]`.
  - Unmotivated violation: the shot is not read as POV, or is read as a POV the geometry contradicts (the object seen
    from an angle the looker cannot have), which breaks the inference the cut was built for.
- **Legitimate exceptions.**
  - Optical POV is relatively rare; identification depends more on sympathy and narrative information than on literal
    POV shots `[VP; S-CK-28]`. Absence of POV shots is not a defect.
  - Sustained subjective camera is a stylised, non-naturalistic choice `[VP; S-CK-28]`.
  - Horror and thrillers use unattributed POV for an unseen threat `[VP; S-CK-28]`; no glance shot exists by design.
- **Intentional departure.** Declared per shot ("unattributed POV", "subjective camera, sequence X") or as a canon
  rule for narrative POV ("restricted to the protagonist"). Still required: a declared optical POV keeps the looker's
  eye height and position (`.D1` runs), and a declared restricted narration does not show what the focal character
  cannot know unless that breach is itself declared.
- **Violation signatures.**
  - POV shot at the wrong height or angle for the looker (an adult-height view for a seated or small looker); framing
    that contradicts the established positions of looker and object.
  - Gaze written in camera terms ("looks right of frame") instead of naming the world target, so the POV object and
    the glance cannot be matched `[P1:15 RM-E3]`.
  - **[AI]** An independently generated "POV" shot shows the object from an angle inconsistent with the looker's
    eyeline, or includes the looker in frame.
- **Checks.**
  - `CK-07.D1` POV origin: with layout metadata, camera position is within the project tolerance of the looker's eye
    position (pose-specific canon eye height, CK-13) and the camera aims at the looker's named gaze target (vertical
    angle by F6).
  - `CK-07.D2` Looker exclusion: the looker's body does not project into the POV frame (F6 projection test), except
    parts declared visible (own hands, held object).
  - `CK-07.D3` Glance structure: in the edit list, every shot marked optical POV is adjacent to a glance shot of the
    same looker; missing glance → finding unless declared unattributed.
  - `CK-07.M1` From pixels: estimated camera height and angle vs the looker's eye height; detection of the looker in
    the POV frame.
  - `CK-07.E1` Does the POV read in the cut (Persson's conditions as a checklist)?
  - `CK-07.J1` Narrative alignment: whose knowledge the scene shares, and whether that matches the declared narration.
- **Evidence.** Grade P/T (partial). Sources: S-CK-28, -13, -64 (IDENTIFIED, via S-CK-13), -46, -61. Production:
  `[P1:15 RM-E3]`. Gap: Persson (S-CK-64) not accessed; conditions known only through a secondary summary.
