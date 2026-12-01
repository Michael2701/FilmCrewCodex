# Evaluating attempts, repair and regeneration

**Contents:** 1 Reviewing an attempt against the spec · 2 Observation, finding, hypothesis · 3 Failure classes and
routes · 4 One changed variable · 5 Repair ladder · 6 Stop and escalate · 7 Re-rolling accepted work

## 1. Reviewing an attempt against the spec
Whole frame, full resolution, over the used interval (`cut_duration_s` inside the handles), first and last frames,
around each beat and occlusion `[P1:15 RQ-22, RM-G5]`. Check the spec's acceptance rows: first-frame fidelity, person
count and whole-person identity, holders and hands, end state, beat order and timing, gaze landing, camera behaviour,
physics, set fidelity. Automated screens (`qc.frames`) flag; people accept — the highest sync score once belonged to the
visually rejected variant `[P1:15 X-02; 06 §3 policy]`. A review PASS is not acceptance; an agent pick is never
"accepted" `[P1:15 RQ-21]`.

## 2. Observation, finding, hypothesis
Keep them apart in the attempt log `[P1:15 RQ-13]`:
- **Observation** — what is seen, with time: "4.2 s: look lands camera-side of CH-A".
- **Finding** — fcc-findings line citing the spec field or check id.
- **Hypothesis** — why, written before the next attempt: "target 35° off axis is adequate; mechanics did not ask for
  the eyes to move first".

## 3. Failure classes and routes
| Class | Signature | Route |
|---|---|---|
| stochastic-artefact | stranger's hand, morph, flicker in a few frames; spec correct | trim around it if outside the used interval; else retry within limit |
| minor-motion-glitch | small slip, jitter | trim, then retry |
| timing-drift | right action, early/late within handles | edit trims (measure onsets) — not regeneration `[P1:15 RM-ED4]` |
| grade-recoverable | exposure, white balance, small colour shift | grade `[P1:15 RM-M4]` |
| behaviour-miss | gaze, expression, action order not as specified, spec complete | one changed variable; second miss with a correct spec → model-limitation |
| identity-drift | face/build/costume drifts | verify the reference set first (consistency-references); then retry |
| spec-defect | spec omitted or contradicted a fact (state, target, scale, hand) | correct the spec, re-check, re-lock |
| planning-defect | eyeline near the lens, occluded content, impossible blocking, presence error | correct camera/blocking/ledger upstream, re-derive spec `[P1:15 RM-C3, RM-CS1]` |
| reference-defect | wrong or mixed reference, unscaled prop | reference pack |
| model-limitation | requirement unmet twice with a correct, complete spec | method change (split, re-cover, insert, composite) or escalate |
| technical-failure | job failed, no output, timeout | check the instrument's job ledger and resume; never resubmit blind `[P1:EXP EXP-13-10]` |
| superseded-upstream | inputs changed after spend | re-derive; tag waste class 1 |
| editorial | fine shot, not needed | none (waste class 6) |
Tag every rejected attempt with a waste class (fcc-production-economics).

## 4. One changed variable
When the cause is uncertain, change exactly one declared variable per attempt (a mechanics phrase, the end key, one
reference, the camera height) and verify afterwards that the declared change is the only change in the inputs (hashes)
`[P1:15 RM-M3; fcc-correction-loop]`. Never repeat a change already tried. Two different corrections that did not move
the measured defect = no credible improvement path → stop.

## 5. Repair ladder (cheapest first, `[AI; 06 §1.20]`)
1. Editorial: trim, cut away, reorder, use a reaction — most defects live in a few frames.
2. Grade/post for recoverable defects (and compositing where the project allows it).
3. Local repair (region regeneration) — a new version, re-reviewed in full.
4. Regeneration from the approved keyframe within the retry policy.
5. Re-plan: split, re-cover, insert, change the operation; correct the upstream artifact.
Repairs never drift from approved creative decisions.

## 6. Stop and escalate
Stop autonomous attempts when the budget would be exceeded (G-BUDGET), the retry limit is reached (G-RETRY), the bound
capability cannot satisfy the requirement, a reserved decision is needed, or no credible path remains. Send the
escalation packet of fcc-correction-loop: problem (finding lines), evidence (frames, times), diagnosis (origin), tried
(change → result, credits), options with cost and risk, the exact decision needed. Continue with unaffected units.

## 7. Re-rolling accepted work
Before regenerating for a base-asset note (a stain on a wall that appears in locked shots), list the affected locked
shots and their redo cost and offer now / in the grade / from the next scene: a fix that re-rolled four accepted clips
brought new errors `[P1:EXP OS-11]`. Reject drift against the approved reference rather than rerolling unrelated
accepted work `[P1:EXP EXP-07-09]`.

## Other gotchas
- Large mixed reference sets blended identities; differently framed references re-framed the shot `[P1:EXP EXP-07-08]`.
- A new tool or method silently dropped the old method's checks; carry every check over or have it retired `[P1:15 RM-M2]`.
- After an infrastructure failure, check the instrument's job ledger before resubmitting: double payment `[P1:EXP EXP-13-10]`.
- Negative prompts did not remove an unwanted flame (4 of 4); `must_not` is a review criterion, not a prompt tactic
  `[P1:EXP EXP-08-04]`.
- Ordered clauses ("then") were still executed out of order; split shots or start+end frames worked `[P1:EXP EXP-08-01]`.
