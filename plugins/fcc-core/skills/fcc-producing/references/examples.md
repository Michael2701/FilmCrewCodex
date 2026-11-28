# Worked examples

**Contents:** 1 Period animated short — slice, estimate and delegation request (fictional) · 2 Same production —
change request after frames exist (fictional) · 3 Generated small-apartment drama segment — waste accounting
(evidence case, generic wording)

## 1. "The Lamplighter's Daughter" — slice, estimate, delegation request
*Fictional: 1890s coastal town, painterly animated look, 11 minutes, 14 scenes, one owner, one agent, credits budget.*

**Breakdown result.** 14 scenes, 96 planned shots, 412 s of generated picture incl. handles; risk classes: R1 41, R2 28,
R3 19, R4 6 (market crowd), R5 2 (lamp falls and catches). Canon gaps: the girl's seated eye height; the lighthouse
stair geometry (blocks SC-06…SC-09).

**Units policy.** Owner: "credits, no conversion; show money only in the final report at the dated rate."

**Slice.** SC-03 (R2 dialogue) and SC-11 (R3 two-person) taken to owner acceptance: 7 accepted shots, 19 attempts,
212 credits → 30.3 credits per accepted shot, 2.7 attempts per accepted shot, first-attempt acceptance 3/7. Origins of
the 12 rejects: performance 6, generation-specification 4, stochastic 2.

**Estimate** (basis = slice, n = 7, 2026-11-25): R1–R2 at 26 (slice R2 subset) → 69 × 26 = 1 794; R3 at 38 → 19 × 38 =
722; R4/R5 UNKNOWN → second slice proposed (2 shots, cap 150). Review/repair 10 % (252); contingency 20 % on R3
(144) for the unmeasured stair scenes. Expected ≈ 2 900 credits (2 516 + 252 + 144), range 2 400–3 900 (R4/R5
excluded until sliced).

**Delegation request** (agent drafts, owner signs): units `SC-01/*…SC-05/*, SC-10/*…SC-14/*`; operations
`generation.image.submit, generation.video.submit`; budget 2 600 credits (expected for these units + contingency);
retry limit 3 (slice 2.7); lock mode `owner` for the first scene of each set, then `delegated`; require review; expiry
21 days; completion "these scenes in an owner-accepted assembly"; reserved: foundation list + "the lamp-fall method".
The agent runs `python3 -I .fcc/runtime/fcc.py owner draft-delegation …`, gives the owner the draft path and the slice contact sheet, and stops.

**What the agent did not do.** It did not include SC-06…SC-09 (stair geometry not in canon), did not raise the retry
limit to 4 "to be safe", and did not convert credits to money.

## 2. Same production — change request after frames exist
**Request (owner, 2026-12-04):** "The lighthouse lamp room should be octagonal, not round."
**Earliest artifact:** environment spec ENV-LAMPROOM v2 (approved canon) → owner CR.
**Invalidation list** (from `depends_on`, lock records and the EDL):

| Item | Consumed | Status now | Effect | Credits spent | Redo est. |
|---|---|---|---|---|---|
| SC-12/S01–S05 start frames | ENV v2 sha … | locked | re-lock after new renders; regenerate frames | 64 | 70 |
| SC-12/S02, S04 clips | frames above | owner-accepted | regenerate | 118 | 140 |
| SC-13/S01 clip | ENV v2 (window view only) | generated | re-check only (walls not in frame) | 0 | 0 |
| SC-12 cut v3 | clips above | assembled | re-cut after redo | — | review time |

**Options:** A) change now, redo ≈ 210 credits (inside remaining 640); B) change from SC-14 on, keep SC-12 round (owner
must accept the canon inconsistency); C) do not change. Recommendation A, because SC-13/S01 is unaffected and the
redo fits the delegation. **Decision needed:** owner (canon). Meanwhile SC-12 units go `needs-recheck`; other scenes
continue.

## 3. Generated small-apartment drama segment — waste accounting (evidence case)
*Generic wording of the production evidence `[P1:15 §1–§2]`.* A 104 s segment of 33 plans was accepted by the owner. The
retrospective from the analytics ledger showed: 2.52 attempts per accepted clip; first-attempt acceptance 0.425; ≈ 17.3
credits per accepted generated second; 3.9 : 1 generated-to-cut ratio. Waste: a whole first pass of clips (≈ 26 % of
all credits) was generated from start frames that were replaced the same day when the set method changed — class
**superseded-upstream**, preventable; ≈ 19 % more went to frames and references rejected before the set, prompt method
and directing were stable — **rejected-before-lock**. Pure stochastic retries were a small share.

**Diagnosis to the earliest artifact.** Not "the generator was unreliable" but the schedule: paid video was released
before the set, frames and directing were locked and reviewed. **Correction** at the planning step: paid units gated on
locks, a slice per new location, a change request with invalidation list before any upstream method change. The next
segment's preparation ran 10 director documents and 11 executor reports with 0 paid credits `[P1:15 §2]`.
**Limit.** The supersession split was reconstructed from dates and start-frame provenance; record `waste_class` at
rejection time instead `[P1:15 §9]`.
