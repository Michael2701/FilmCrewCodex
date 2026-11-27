---
id: ck-optics-perspective
title: Lens, optics and perspective
version: 0.1.0
concepts: [CK-14]
---
# Lens, optics and perspective

**Contents:** CK-14 Lens selection and perspective (principle · formulas F1–F8 · checks)

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

**Shared rules for this cluster.** Optics is the one place in the foundation where the core statements are geometry,
not convention: a declared departure changes the *intended* value (lens, distance, look), never the computation.
CK-14 feeds CK-11, CK-12, CK-13, CK-07 and CK-18, which reuse F1–F8. Missing inputs → UNKNOWN, never PASS
`[P1:15 RQ-02]`. Check definitions are `[AR]`/`[AI]` proposals unless a source is given.

## CK-14 Lens selection and perspective
- **Principle.**
  - **Field of view** is set by focal length relative to the dimension of the image area used.
  - **Perspective** (relative sizes of near and far objects, convergence of lines) is set by the *camera position*
    (distance to subject) `[VP; S-GAP-27, S-GAP-28]`.
  - **Depth of field** depends on aperture, subject distance and magnification, and on the acceptable-blur criterion
    `[PK; geometric optics; S-CK-39 (snippet)]`. Larger formats at matched framing and distance give shallower depth of
    field `[VP; S-GAP-27]`.
  - **Geometric distortion** (barrel, pincushion, mustache) is a separate property of the lens design, generally but
    not always greater in wide lenses `[VP; S-GAP-28]`.
  - **The "compression" correction.** Teaching texts describe telephoto as "compressing" and wide-angle as
    "exaggerating" depth `[VP; S-CK-28]`. That describes the usual effect, not the cause: to frame a face at the same
    size a long lens must stand farther away, and from farther away near and far objects differ less in relative size.
    A crop from a wide lens at the same position reproduces the telephoto perspective (a 14 mm crop at the same distance
    matches a 135 mm) `[VP; S-GAP-27, S-GAP-28]`. Wide-angle "face distortion" is likewise proximity
    `[VP; S-GAP-28]`, plus rectilinear stretching at the frame edges `[PK]`.
- **Purpose.** Artistic: camera distance shapes intimacy and space. A close, wide camera puts the viewer *in* the space;
  a distant long lens observes from outside (surveillance, isolation, figures pressed against the background: Yale's
  *Payback* example). Deep focus gives characters and space equal weight (Renoir, Welles, Hou, Kiarostami); shallow
  focus isolates and suggests introspection `[VP; S-CK-28]`. Technical: with a camera model, shot size, visibility,
  perspective and DoF are computable before anything is shot or generated `[P1:15 RQ-05]`.
- **Applies when.** Every shot. `.D` checks apply whenever camera metadata, a previs or a CG camera exists.
- **Consequences.** Followed: choose *camera position for perspective first*, then focal length for framing
  `[PK; S-CK-39 (snippet): DPs move the camera with primes]`; avoid extreme wide lenses in naturalistic styles (Yale
  cites *Yi Yi*) `[VP; S-CK-28]`; keep a consistent lens "family" per character or scene `[AP; PK]`. Unmotivated
  violation: shot sizes that contradict the plan, faces distorted by proximity, rooms whose depth changes between
  reverse angles, and long-lens singles that lose geography `[P1:15 RM-C7]`.
- **Legitimate exceptions.** Close wide-angle singles for grotesque or subjective effect; long-lens crowds to stack
  bodies; the dolly-zoom, which visibly changes perspective while framing holds (*Vertigo*) `[PK]`.
- **Intentional departure.** A canon lens rule ("wide and close for the breakdown") or per-shot decision. Still
  required: `.D1`–`.D5` run on the declared values; the record's description of the look agrees with its numbers.

### Formulas (deterministic)
Model: rectilinear (pinhole) lens, distances from the entrance pupil, focus breathing and distortion ignored; not
valid at macro distances `[PK; geometric optics]`. In production use as framing checks `[P1:15 RM-C2]`,
`[P1:EXP EXP-04-07]`. Units: mm on the sensor, m or mm in the scene (keep consistent).

- **F1 Field of view.** `FOV_dim = 2·atan(s_dim / (2·f))`, where `s_dim` is the active image dimension actually used:
  width `w` (horizontal), height `h` (vertical) or diagonal `√(w²+h²)`. **Always state the dimension and the sensor fit**
  (horizontal or vertical fit decides which dimension is fixed when the picture aspect differs from the sensor's).
  Aspect extraction: with horizontal fit, `h = w / aspect`.
  *Example:* `w = 36 mm`, 16:9 → `h = 20.25 mm`. f = 35 mm: HFOV = 2·atan(36/70) = **54.43°**, VFOV =
  2·atan(20.25/70) = **32.27°**, DFOV ≈ 61.1°. f = 85 mm: HFOV = 23.91°. One lens, three "FOVs": an unlabeled FOV is
  unusable.
- **F2 Frame coverage at distance D.** `W = w·D/f`, `H = h·D/f`.
  *Example:* f = 35 mm, D = 4.0 m, 36 × 20.25 mm → W = 4.11 m, H = 2.31 m. A standing adult fits head to toe with room:
  this is a full-figure or wide shot whatever the label says `[P1:15 RM-C2]`.
- **F3 Subject distance for a framing.** `D = f·H_target / h` (or `f·W_target / w`), where `H_target` comes from the
  production's shot-scale table (CK-12).
  *Example:* table frames a chest-up single at `H_target = 0.60 m`; h = 20.25 mm → f = 24 mm: D = 0.71 m; f = 50 mm:
  D = 1.48 m; f = 85 mm: D = 2.52 m. Same framing, three different perspectives (F4).
- **F4 Perspective ratio (independent of f).** Image size ∝ `S/d`. For two equal-size objects at `d1` (near) and `d2`
  (far): near/far image-size ratio = `d2/d1` `[VP; S-GAP-27, S-GAP-28]` (principle).
  *Example:* subject at the F3 distances, a second head 2.0 m behind: 24 mm placement → 3.81; 50 mm → 2.35; 85 mm →
  1.79. The background head is 2.1× larger relative to the subject in the 85 mm version: that is "compression", caused
  by distance. Proximity distortion: a feature δ nearer the lens than a reference at d is magnified `d/(d−δ)`; δ = 0.10
  m → 1.25 at d = 0.5 m, 1.05 at d = 2.0 m.
- **F5 Crop-factor equivalence.** `c_dim = s_dim,ref / s_dim,sensor` on a **stated** dimension; equivalent focal length
  for the same FOV on that dimension `f_eq = f·c_dim`. Same position + same FOV ⇒ same perspective; DoF is not matched
  (to match it at the same framing, scale the f-number by c) `[PK; geometric optics]`.
  *Example:* active width 24.9 mm vs 36 mm reference: c_w = 1.446; 35 mm → f_eq = 50.6 mm (both HFOV 39.2°). On the
  diagonal (36 × 24 reference vs a 24.9 × 14.0 mm 16:9 area) c_d = 1.515 → 53.0 mm. Diagonal and width equivalents
  differ when aspect ratios differ. Anamorphic: horizontal `s_dim = w × squeeze` `[PK]`.
- **F6 Projection, elevation and eye height.** General: transform a world point into camera coordinates (X right,
  Y up, Z forward) using camera position, yaw, pitch and roll; image point `x = f·X/Z`, `y = f·Y/Z`; **in frame iff
  Z > 0, |x| ≤ w/2, |y| ≤ h/2**. In the vertical centre plane: elevation of a point at height z, horizontal distance d,
  camera height z_c: `e = atan((z − z_c)/d)`; with pitch τ it is in frame iff `|e − τ| ≤ VFOV/2`. Angle on a subject:
  `a = atan((z_c − z_eye)/d)`, positive = camera above the eyes (looking down). Eye heights per pose come from canon,
  not from a single standing ratio `[P1:15 RM-H2]`.
  *Examples:* camera 1.40 m, τ = 0°, top of a standing head at 1.70 m, d = 0.90 m → e = 18.4° > 16.1° (half VFOV,
  35 mm, 16:9): head top out of frame; τ = +5° brings it in (13.4°) — a tilt, not a pan, fixes a vertical defect
  `[P1:EXP OS-22]`. Camera 1.60 m, kneeling subject's eyes at 1.00 m, d = 1.00 m → a = 31° down: a strong high angle
  that needs a stated motivation `(constructed example, cf. [P1:15 RM-C4])`.
- **F7 Dolly-zoom.** Constant subject framing ⇒ `f2 = f1·D2/D1`. *Example:* 24 mm at 1.0 m → 72 mm at 3.0 m; an object
  4 m behind the subject goes from 1/5 to 1/2.33 of the subject's scale (F4).
- **F8 Depth of field** `[PK; geometric optics; S-CK-39 (snippet)]`. Circle-of-confusion criterion `c` is a stated
  choice tied to format and viewing, not a constant. Hyperfocal `Hh = f²/(N·c) + f`; near `Dn = D(Hh−f)/(Hh+D−2f)`; far
  `Df = D(Hh−f)/(Hh−D)` for D < Hh, else ∞. For D ≪ Hh: `DoF ≈ 2·N·c·D²/f²`. At matched framing D/f is constant, so DoF
  is roughly equal across focal lengths at the same f-number, while the longer lens magnifies background blur
  `[VP-s; S-CK-39, plus an unlogged MIT computational-photography text snippet]`. Yale's "wide lens gives greater DoF"
  holds at fixed distance, not fixed framing `[VP; S-CK-28; PK analysis]`.
  *Example:* f = 50 mm, N = 2.8, c = 0.03 mm (example criterion), D = 2.0 m → Hh = 29.8 m, Dn = 1.88 m, Df = 2.14 m,
  DoF ≈ 0.26 m; 85 mm at 3.4 m, N = 2.8: same ≈ 0.27 m by the approximation.

### Failures, checks, evidence
- **Violation signatures.**
  - Shot size named by label, not computed `[P1:15 RM-C2]`; FOV recorded without its dimension or sensor fit
    `[P1:EXP EXP-04-07]`; a lens chosen for face size that strips geography `[P1:15 RM-C7]`.
  - **[AI]** Image models conflate focal-length tokens with style: "85mm" yields shallow DoF and a flattering face but
    background scale inconsistent with the implied distance. Shot/reverse pairs show incompatible perspectives of the
    same room. DoF inconsistent with the stated aperture and light level (candle-lit deep focus). Bokeh everywhere as a
    "cinematic" default, erasing the deep-vs-shallow staging choice. Subjects near the lens pushed back or the camera
    pushed in: apparent distance not honoured `[P1:15 RM-G4]`.
- **Checks.**
  - `CK-14.D1` FOV record: recompute F1 from f, the active dimension and the sensor fit; missing dimension or fit →
    UNKNOWN; mismatch beyond rounding → finding.
  - `CK-14.D2` Framing math: F2/F3 coverage at the subject distance vs the shot-scale table; used by CK-12.D1.
  - `CK-14.D3` Perspective claims: any stated perspective intent ("compressed", "deep", "intimate close camera") is
    checked against camera-to-subject distances with F4, never against focal length; shot pairs of one space meant to
    match (e.g. shot/reverse) have comparable camera distances.
  - `CK-14.D4` Equivalence statements name the reference format and the matched dimension; recompute with F5.
  - `CK-14.D5` With f, N, D and c stated, compute F8; flag a described focus look the numbers contradict (e.g. "both
    sharp" for subjects farther apart than the DoF).
  - `CK-14.M1` From pixels: vanishing points and relative sizes of known-size objects vs scene geometry and the stated
    distance; DoF look vs stated aperture and light. Spot-check.
  - `CK-14.J1` Lens as expression; coherence of the lens family per character or scene.
- **Evidence.** Grade: physics (deterministic) + H/P for expressive use. Sources: S-CK-28, -39 (snippet), -44
  (IDENTIFIED), S-GAP-27, S-GAP-28. The former `[OQ]` on an authoritative source for distance vs focal length is closed
  by the ASC *Shot Craft* articles (S-GAP-27, -28). Production: `[P1:15 RM-C2, RM-C4, RM-C7, RM-G4, RM-H2, RQ-05]`,
  `[P1:EXP EXP-04-07, OS-22]`. Gap: F1–F3 and F5–F8 rest on `[PK; geometric optics]`; no inspected optics or
  cinematography textbook (S-CK-44 IDENTIFIED only), so the circle-of-confusion criterion and pupil-distance
  corrections have no source here.
