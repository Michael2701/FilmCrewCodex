# Worked examples

**Contents:** 1 Period feature switching video model mid-production (fictional) · 2 Animated short qualifying a
still-to-video operation (fictional) · 3 Small-apartment drama: a limitation kept in scope (evidence case, generic)

## 1. "The Lamplighter's Ledger" — 1890s mill-town feature, mid-production model change (fictional)
**Trigger.** The bound video model's reported version changed from `v3.1` to `v3.2`; the production is 40 % through
the shot list. Card CC-mill-v31-20260910 is current until 2026-12-09.
**Need.** Remaining shots: 22 dialogue singles, 9 two-shots, 4 three-shots at the loom, 6 pours (tea, molten wax), 3
slow push-ins, gaslight flicker as a story element (so flicker screens must distinguish story flicker).
**Plan.** Sentinel first: QT-IDH and QT-MCS-3P (the riskiest previously passed test) with the same fixtures as v3.1,
n = 2 each, plus QT-PHY-POUR (wax) n = 2 because wax was `not-qualified` on v3.1. Estimate 6 runs × 5 s × the
binding's rate; cap with 10 % reserve; draft request QUAL/CC-mill-v32.
**Owner** signs the delegation (cap, 6 attempts, valid 7 days).
**Results.** QT-IDH 2 of 2 pass (margin unchanged within tolerance); QT-MCS-3P 1 of 2 (a weaver's face swapped with
her neighbour's at 3.4 s — FLAG confirmed by blind reviewer); QT-PHY-POUR wax 0 of 2 (wax behaves like water).
**Card** CC-mill-v32-20261125: identity `qualified` (scope: medium singles, face ≥ the production's typical size);
three-shots `not-qualified` for 3 people at 5 s (1 of 2 with a swap is not a pass, and n = 2 cannot support
"qualified-with-limits" without a narrower scope that passed); wax `not-qualified`.
Limitation L-2: "As of 2026-11-25, v3.2, video.from-key, 3 people on marks at 5 s: identity swap in 1 of 2 runs
(QT-MCS-3P); expires 2027-02-23; re-qualify on version change." Supersedes the v3.1 card.
**Consequence** (fcc-generation-planning, not this skill): loom three-shots re-covered as a wide without readable
faces plus singles; wax pours planned as a practical plate. The card contains no rule about three-shots.

## 2. "Paper Foxes" — 9-minute stop-motion-styled animated short (fictional)
**Trigger.** New provider for `still.ref` and `video.between-keys`. Need: two fox characters with distinctive
patchwork costumes (wardrobe hold matters more than faces), a hand-lettered sign readable in 5 shots, constant
stepped motion style.
**Subset.** QT-WDH (patchwork pattern), QT-TXT (sign), QT-SEF (between-keys arrival on the end key), QT-CAM-locked,
plus PSE screen awareness: animated content may require BT.1702-compliant testing at delivery (fcc-technical-qc).
QT-LIP skipped: the film has no lip-sync (narration only). QT-PHY none (no physical events planned).
**Controls.** Known-bad for wardrobe: the other fox's costume swapped onto the character; the attribute screen must
flag it. It did not separate cleanly → wardrobe scored J only, noted on the card.
**Results.** QT-SEF 2 of 2; QT-TXT 0 of 2 (letters re-draw each frame); QT-WDH 2 of 2 (J); camera locked 2 of 2.
**Card.** Text `not-qualified`, limitation scoped to generated lettering inside `video.between-keys`; workaround noted as
a method (sign composited from the approved still in the edit) — the owner accepts the compromise in a decision
record; the card only cites its id.

## 3. Small-apartment drama — evidence case from the reference production (generic wording)
**What happened.** Off-screen gaze with two faces in picture failed 8 of 8 still images; intended "hands/shoulder
only" inserts came out with a full head 8 of 8; frames with three to four people swapped or doubled people
`[P1:15 RM-E4, RM-O5, RM-G1]`. The executor generalised one constraint into "a person is fully visible or out of the
picture"; the director narrowed it to *unintended partial secondary performers* and forbade turning it into a
universal full-body framing requirement `[P1:15 RM-PR5]`.
**As a qualification it would read:** QT-OSG (two faces) `not-qualified`, observed 0 of 8 on one image operation and
model, November 2026; QT-PRT `not-qualified` for intended partial figures on that operation; QT-MCS-3P/-4P
`not-qualified`. Scope: that model, operation and month; confidence `repeated`. Production response recorded as
method, not rule: re-cover off-screen looks as singles (worked at attempt 1) `[P1:EXP EXP-13-06]`.
**What the card is for:** evidence for one model, operation and month. Planning's craft defaults (at most two people
per generated shot, hand work as inserts) need no card. A card that qualifies more (three people holding identity, a
person in a mirror) lets a project go beyond the defaults for that model only. Another model or a later version may
pass or fail: re-test per provider `[P1:15 §8; owner 2026-12-01]`.
