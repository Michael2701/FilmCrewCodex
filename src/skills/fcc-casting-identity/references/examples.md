# Worked examples

**Contents:** 1 Domestic drama with a small child (evidence case) · 2 Period crime drama with identical twins ·
3 Stylised animated fable

## 1 Domestic drama with a small child (evidence case, generic wording)
**Situation.** A naturalistic drama in a small flat: a mother (canon 1.65 m), a four-year-old son (canon 1.03 m), an
older neighbour who stays seated at the table. Earlier frames had the boy almost as tall as his mother; an earlier
assembled version had him doll-sized; a fixed-fraction seated rule had put his head at the table top
`[P1:15 RM-H1, RM-H2; P1:EXP OS-01]`.

**Spec decisions.**
- Mother: `basis: adult`, ratios from the adult survey (eye offset 0.11 m, sitting-height ratio 0.53), source cited.
- Son: `basis: age-specific`; eye offset and sitting-height ratio from a cited age-appropriate chart (the project's
  own measurement replaced the default once a proxy was approved). Script warning cleared: eye offset 0.09 of stature,
  not adult-like.
- Seated pose computed for the real chair (seat 0.45 m) and for a child's stool; both rows go to cinematography.
- Relations generated, not typed: "son head_top (standing) 1.03 m is at mother waist (standing) 1.02 m". The older
  hand-written anchor "reaches an adult's chest" was deleted; it contradicted the numbers `[P1:15 RM-H5]`.
- Invariants: face, age impression (reads four, not six), build, child proportions, stature relation to the mother.
- Hand-off: eye heights → camera heights for the boy's singles at his eye line (CK-13.D1).

**What the agent did not do.** It did not raise the boy's height when a two-shot framed poorly; cinematography moved
the camera back and lower (delegated) and the problem disappeared.

## 2 Period crime drama with identical twins (non-evidence production)
**Situation.** A 1950s port-city crime drama; twin brothers played as synthetic characters; one is the protagonist,
the other appears in flashbacks and in one scene where both are in frame. Story twist: the audience must not be able
to tell them apart until scene 41, then must tell them apart instantly.

**Spec decisions.**
- Shared invariants (same face, stature 1.80 m, build) with ids per twin; distinguishing features designed as
  *intended changes*: from scene 41 twin B has a healed burn on the left hand and a different parting — recorded with
  `at: SC-41` and the owner's decision id.
- Allowed variation before SC-41 deliberately excludes any distinguishing cue; a reviewer finding "twins look
  different in SC-12" is F2 against the spec, not a preference.
- Voice briefs: same timbre, different tempo signatures (B speaks faster, swallows endings) so that off-screen lines
  identify the speaker after SC-41.
- Casting options: three face options shown as a line-up with the protagonist's wife and mother (family
  resemblance to the mother was a story requirement); the owner chose option C.
- Consent: option A had been built from a photograph of a crew member's grandfather. It was shown as blocked
  (`likeness.kind: real-person`, consent missing) and not recommended.

## 3 Stylised animated fable (non-evidence production)
**Situation.** A short animated fable: a giant (story height 6 m) and a fox who speaks. The art direction is
stylised: the giant has a head one-fifth of his height, the fox walks upright.

**Spec decisions.**
- Both characters `proportions.basis: stylised` with the art-direction decision id; ratios measured from the
  approved model sheets (turnaround, hands, expressions `[VP; S-P3-casting-05]`); stature 6.0 m and 0.9 m.
- Pose heights derived from the model-sheet measurements; relations generated: "fox eye (standing) 0.80 m is below
  giant knee (standing) 1.68 m" — the story's key image (the fox looking up at a knee) is now a checked fact.
- Invariants include silhouette (the giant's hunched shoulders, the fox's white tail tip) because faces will be tiny
  in wide shots; identity-critical close shots are flagged to cinematography.
- The script's stature range check (0.3–2.6 m) flags the giant; the finding is recorded as an intended departure
  (stylised, decision cited), which turns it into information (fcc-authority R-A3).
