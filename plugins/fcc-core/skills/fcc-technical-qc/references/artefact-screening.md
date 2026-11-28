# Screening generated frames and clips

**Contents:** Policy · Two separate questions · Calibrating a screen · Sampling · Screen by screen · From FLAG to
decision · Evidence

## Policy: metrics reject, humans accept `[AR; 06 §3]`
1. No metric alone accepts a shot. A calibrated screen may **FLAG** a gross objective defect and block acceptance; the
   flag is confirmed or overridden by a human or an independent reviewer, and that confirmation is recorded.
2. A **CLEAR** means "no screen fired", never "accepted". Acceptance is the owner's (or the delegated director's) act on
   the material itself (fcc-authority, `[P1:15 RQ-21]`).
3. Thresholds are calibrated **per project** on approved material and recorded with the metric model's version; they
   are T3/T5 data, not skill content.
4. LLM or VLM judges are never the only quality signal; real-vs-generated detectors are never used as provenance
   (provenance comes from records) `[VP; S-AN-29]`.

Evidence: the highest sync confidence belonged to the variant the owner rejected `[P1:EXP X-02]`; an uncalibrated
identity check warned on nearly every take `[P1:15 RM-G6]`.

## Two separate questions
- **Defect QC:** does this frame or clip contain an objective error (count, identity, scale, anatomy, text, flicker,
  leakage)? → this skill.
- **Craft:** is it good — performance truth, composition, rhythm? → fcc-review. A QC report that says "the reaction is
  weak" has left its lane.

## Calibrating a screen (before it may gate) `[P1:15 RQ-14]`
| Step | What | Record |
|---|---|---|
| 1 | Positive controls: approved frames/clips that must CLEAR (≥ 5 where available, across shot sizes used) | ids |
| 2 | Negative controls: known-bad items that must FLAG (planted or past rejects: extra person, other character's face, wrong height) | ids |
| 3 | Set the threshold between the two distributions; for identity, set a **margin** (best match minus next-closest character) | value, metric model + version |
| 4 | Re-run controls when the metric model, the generator or the reference set changes | date |
| 5 | Any new miss found by a human becomes a new negative control (QC as code) `[P1:15 §7]` | id |

If positive and negative distributions overlap, the screen stays `UNCALIBRATED` for that shot class (e.g. small faces);
report it as information and require a human pass. Example of overlap: true matches 0.43–0.67 against an invented face
≤ 0.41 left almost no margin `[P1:EXP OS-07]`.

## Sampling `[P1:15 RM-G5]`
- Screen the **whole clip** (defects arrive mid-clip: a stranger's hand at 0.8–2.4 s, a figure morphing in at 2.6 s)
  and report the **used interval** separately — an editor can often trim around a defect (repair ladder step 1,
  `06` §1.20).
- Sample at least every N frames (project setting; default every 6 frames at 24 fps `[HY]`) plus every frame in
  flagged segments; screen at native resolution.
- Post-processed clips (recolour, region fix, retime) are screened in motion at full frame rate with a flicker measure
  (CK-36.M1, `[P1:EXP OS-14]`).

## Screen by screen
- **People count (TQC-G1).** Expected count from the shot record's in-view list, not from the state ledger alone:
  presence ≠ visibility `[P1:15 RQ-25]`. Partial secondary figures declared in the shot record are expected; an
  *unintended* partial figure is a FLAG. The scope matters: "unintended secondary performers", not a full-body framing
  rule `[P1:15 RM-PR5]`.
- **Whole-person identity (TQC-G2).** Face similarity plus age, build, hair, costume against the canon identity kit;
  report the margin to the next-closest canon character. Small (< calibrated face size) or back-turned faces are
  `UNCALIBRATED` by default `[P1:EXP OS-16]` `[HY]`.
- **Scale (TQC-G3).** Expected head-top gap from canon heights, pose (standing/seated/kneeling) and the camera model
  (CK-13.D2); measured gap from pose/face detection. Generators normalise figure sizes, so a child near adult height is
  the typical FLAG `[P1:15 RM-H1]`. A lean or crouch in the beat is a legitimate reason for a human override; record it.
- **Gaze class (TQC-G4).** Classes: at named target / at lens / at another person / elsewhere. Expected class from the
  shot record's named world target (CK-18.D1). "At lens" when not intended is the common generative default
  `[P1:15 RM-E3]`.
- **Flicker (TQC-G5).** Warping error or flicker MAE, paired with a perceptual or sharpness measure (blur scores as
  stable) `[VP; S-AN-18]`. Feed every generated sequence to the PSE check too.
- **Hands, limbs (TQC-G6) and text (TQC-G7).** Detector plus frame-by-frame human look at flagged segments; text that
  the story needs readable must be readable and constant.
- **Set and prop permanence (TQC-G8).** Object set and states against the continuity ledger; watch for background
  redraw when a person crosses detailed set pieces `[P1:EXP OS-15]` and for region-class mismatches (floor/wall/
  furniture) against the set model `[P1:15 RM-PD3]`.
- **Leakage (TQC-G9).** Previs mannequins, markers, guide overlays left in picture `[P1:15 RM-G5]`.
- **Start/end adherence (TQC-G10)** and **camera move (TQC-G12)**: difference outside the intended change; estimated
  trajectory vs the camera spec.
- **AV offset (TQC-G11).** Per line, transcript plus envelope correlation; low-confidence measurements leave items in
  place and report UNKNOWN `[P1:15 RM-S1, RM-S2, RQ-15]`.

## From FLAG to decision
| Result | Action |
|---|---|
| FLAG, human confirms | Finding F1 (objective) or F2 (canon) with the TQC id; route via fcc-correction-loop (origin: generation-specification, reference-preparation, model-limitation, stochastic) |
| FLAG, human overrides | Record override, reason and who; feed the item to calibration as a false positive |
| CLEAR | Hand to human acceptance pass and fcc-review; nothing is accepted by QC |
| UNCALIBRATED | Information only; human pass required for that dimension |
| Defect outside the used interval | `note`; editorial trim is the cheapest repair |

A FLAG is never by itself a reason to regenerate: first ask whether the defect is in a few frames (trim), local
(region repair), stochastic (one retry) or planned in (correct the spec) `[P1:15 RQ-13]`.

## Evidence
`06` §1.15, §1.19, §3 (metrics catalogue and policy); `[P1:15 RM-G1, RM-G5, RM-G6, RM-H1, RM-E3, RM-PD3, RQ-14, RQ-25,
RQ-27]`; `[P1:EXP OS-07, OS-14, OS-15, OS-16, X-02]`. Calibrated numbers in the reference production are single-project and model-specific;
they show the method, not targets.
