# Worked review examples

**Contents:** Dialogue plan with a declared crossing · Generated clip, different production

## 1. Dialogue scene plan (kitchen, two characters, one seated)
Packet: plan for SC-12 (6 shots), canon (heights: A 1.62 m standing, eye 1.50 m; B 1.85 m), decisions (D-1 locked-off
camera; D-2 "S05 crosses the line deliberately as the argument breaks").
```
PACKET: PK-SC12-plan-v3
UNIT: SC-12   KIND: plan
## Facts extracted
A eye height standing 1.50 m (canon/characters.md:4); A seated in S02–S06 (plan); D-1 locked-off (decisions/2026-11-20.md);
D-2 declared crossing at S05.
## Dimension: cinematography — FAIL
F1 | SC-12/S03 camera | 1.90 m labelled "eye level" on seated A (seated eye ≈ 1.15–1.25 m) | CK-13.D1 | origin=camera-placement | fix=height to seated eye or relabel as high angle with motivation
F3 | SC-12/S04 | "slow handheld push" | D-1 locked-off (2026-11-20) | origin=camera-placement | fix=locked-off or dolly
## Dimension: spatial continuity — PASS
(Declared crossing D-2 at S05 checked; S06 restores screen order with a neutral shot — recorded in Facts, no finding.)
## Dimension: temporal continuity — FAIL
F1 | SC-12/S05 | mug in right hand; S02–S04 left hand; no action moves it | CK-22.D1 | origin=continuity | fix=add the hand change on action in S04 or keep left hand
## Dimension: editing compatibility — PASS
F4 | SC-12 | "Look at me." is off-screen in every set-up; no reaction on B | CK-26.E1
## Not checked
Rhythm and emotional pacing (E-class; no cut in packet).
VERDICT: FAIL
```
The declared crossing is respected; the 85 mm choice the author defended elsewhere is not mentioned because it breaks
no rule.

## 2. Generated clip — a period courtroom drama (different production)
Packet: clip `CT-04/S11` (5 s), generation spec (witness turns from the bench to the jury on "I saw him"), identity
pack, canon (1950s courtroom, no microphones on the stand).
```
PACKET: PK-CT04-S11-take2
UNIT: CT-04/S11   KIND: clip
## Facts extracted
Spec beat 1.0–2.2 s: turn head to jury box (camera-right), eyes land on juror 3; canon: no microphone on witness stand.
## Dimension: performance — FAIL
F3 | CT-04/S11 1.1–4.8 s | eyes stay on lens; head turn absent | spec beat 1 gaze_target=juror-3 | origin=generation-specification | fix=name juror 3's position in world terms and add the turn as a timed beat
## Dimension: identity — PASS
## Dimension: authenticity — FAIL
F2 | CT-04/S11 frame 0–120 | gooseneck microphone on the stand | canon/period.md "no microphones on the stand" | origin=reference-preparation | fix=remove from start frame
## Not checked
Cut with S10/S12 (E).
VERDICT: FAIL
```
Origin for the gaze defect is the spec, not chance: a plain retry would repeat it.
