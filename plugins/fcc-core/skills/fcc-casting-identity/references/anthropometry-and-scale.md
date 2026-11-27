# Anthropometry and scale

**Contents:** Definitions · Adult reference ratios · Children are not scaled adults · Pose heights · Relative scale and
computed wording · What goes to other skills · Limits

## Definitions (use these exact meanings)
- **Stature**: floor to top of head, standing `[VP; S-P3-casting-01]`. Canon stores barefoot stature; footwear per
  story day is added (`footwear_m`).
- **Eye height**: floor to the outer corner of the eye (ectocanthus), standing `[VP; S-P3-casting-01]`. This is the
  number a camera "at eye level" uses (CK-12.D2, CK-13.D1).
- **Sitting height (erect)**: sitting surface to top of head; **sitting eye height**: sitting surface to outer eye
  corner `[VP; S-P3-casting-01]`. Seated heights above the floor add the seat height of the actual furniture.
- **Eye offset**: top of head to eye height, vertical. Standing and seated eye offsets are about equal in the adult
  survey data (≈ 0.11–0.12 m) `[VP; S-P3-casting-01]`.

## Adult reference ratios (default only when canon has no measurement)
From a clothed survey of 1,244 adult workers (men / women, 50th percentile) `[VP; S-P3-casting-01]`:

| Ratio | Men | Women |
|---|---|---|
| Standing eye height ÷ stature | 165.2/176.7 = 0.935 | 151.8/162.6 = 0.934 |
| Sitting height (erect) ÷ stature | 92.7/176.7 = 0.525 | 86.5/162.6 = 0.532 |
| Sitting eye height ÷ stature | 81.0/176.7 = 0.458 | 75.4/162.6 = 0.464 |
| Eye offset (standing) | 0.115 m | 0.108 m |

> Two independent adult surveys (S-P3-casting-01, S-P3-pvs-01) give ratios that agree within 0.004 (≤ 7 mm at 1.7 m stature); either is acceptable as an estimate. Canon values always override both, and per-character eye heights by pose are owned by fcc-casting-identity (its identity spec), which previs and cinematography consume.

One production independently calibrated "seated head top = seat + 0.52 × stature" for its adult proxies, which agrees
with the survey ratio `[P1:EXP §3.5]`. Percentiles are not additive and one population is not another (ancestry and
cohort shift sitting-height ratios `[VP-s; S-P3-casting-02]`); prefer a measurement of the cast performer or a
population-appropriate source, and cite it in `proportions.source`.

## Children are not scaled adults
- The head is about a quarter of body length at birth and shrinks toward roughly one-seventh to one-eighth in
  adulthood (sources disagree on the adult figure) `[VP-s; S-P3-casting-03]`. So a child's eye offset is a larger
  fraction of stature than an adult's, and a child figure built by shrinking an adult has a small head, long legs and
  reads as a small adult (the "doll-like" defect `[P1:EXP OS-01]`).
- The sitting-height ratio is high in early childhood, falls to a minimum around early puberty and rises again in late
  puberty; it also differs between ancestry groups `[VP-s; S-P3-casting-02]`. A child at an adult chair therefore sits
  relatively taller than the adult ratio predicts, but its eyes may still be near table height.
- Default: `proportions.basis: age-specific` with a cited age- and population-appropriate chart, or `measured` from a
  cast performer or an approved design. The script flags `basis: adult` for any child or adolescent (CI-D3) and warns
  when a child's eye offset is adult-like (< 0.07 of stature).
- Gap: no age-by-age numeric table was inspected this session; the skill does not ship child ratios. Canon or a cited
  chart must supply them (CK-13 evidence gap).

## Pose heights (all metres above the floor)
| Pose | Head top | Eye | Source of the ratio |
|---|---|---|---|
| Standing | stature + footwear | head top − eye offset | definition |
| Seated (erect) | seat height + sitting-height ratio × stature | head top − eye offset | survey or measurement |
| Slumped / relaxed seated | lower than erect by a few cm `[VP; S-P3-casting-01 lists both]` | | measurement |
| Kneeling, stooping, crouching, lying | canon or measured proxy (`character.inspect_geometry`) | | cite it; no inspected ratio |

Rules: never derive a seated height as a fixed fraction of standing height — it ignores the seat and put a child's
head at table level in the reference project `[P1:15 RM-H2]`. Every pose function gets regression tests across
statures (child, short adult, tall adult) when a tool implements it. A lowered pose can never be taller than standing
(CI-D2).

## Relative scale and computed wording
- Relations ("his head top is at her chest", "her eyes are above the table top when seated") are data: subject point
  and pose, reference point and pose (or a furniture height), stated relation, tolerance. The script computes both
  heights and writes the sentence; a hand-written sentence that disagrees with the numbers is a finding (CI-D4,
  CK-13.D2) `[P1:15 RM-H5]`.
- Landmarks (shoulder, chest, waist, hip, knee) are fractions of stature per character in `landmarks_ratio`; a child's
  fractions differ from an adult's.
- The on-screen expectation (head-top gap as a fraction of frame height for a given camera) is computed by
  cinematography or previs from these heights and the camera model (CK-14 F2/F6); frames are then measured against it
  (CK-13.M1). A generator that normalises sizes is caught only by that measurement `[P1:15 RM-H1]`.
- Props carried or handled by a character are sized relative to the hand and body in the prop spec (production
  design), because a reference image alone carries no scale `[P1:15 RM-H4]`.

## What goes to other skills
| Skill | Receives |
|---|---|
| fcc-previs-spatial | stature, shoulder width, pose heights → proxies at canon scale |
| fcc-cinematography | eye heights per pose for every character (child eye-line cameras) |
| fcc-consistency-references | invariants, scale cue requirement (reference shows a known object or another character) |
| fcc-review / fcc-technical-qc | expected relations for CK-13.M1 measurement |

## Limits
Adult ratios are population medians from one survey of clothed workers; footwear handling in that survey was not
checked. Child statements are from abstracts and teaching texts (SNIPPET-level). Stylised or non-human characters use
`basis: stylised` with an approved style decision and their own measured model sheet.
