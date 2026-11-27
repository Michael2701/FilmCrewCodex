# Screenwriting failure modes

**Contents:** Format · Authority and authorship · Action lines · Dialogue · Rewrites · Adaptation and revision marking ·
Downstream defects that start on the page

Format: **failure** → signature → diagnosis → correction → evidence.

## Authority and authorship
- **Locked file edited** → screenplay hash differs from the lock; dependent locks invalid → "clarification" applied in
  place → restore the locked version; re-file as proposal items → fcc-authority rank 3, RP-09.
- **Proposal marked accepted by the agent** → `status: accepted` written by the skill → self-approval → back to
  `draft-for-owner`; the owner records acceptance → fcc-authority R-A4, RP-06.
- **Authorship claim** → "written by" the system or a name put on text that person did not write → credit treated as
  formatting → remove; record human decisions instead → `[VP; S-AN-53, S-GAP-21]`.
- **Guild or eligibility context ignored** → AI-drafted pages handed to a guild writer without disclosure, or entered
  in a competition that excludes AI text → no context check → flag to owner/counsel → `[VP; S-AN-53, S-P3-sw-02]`.

## Action lines
- **Unfilmable beat** → the beat exists only as a thought or a "realises" → no visible correlate → write the behaviour
  that shows it, or flag on locked text → `[VP; S-P3-sw-01]`, CK-03.D1, SW-A1.
- **Adjective direction** → "she smiles sadly"; generated faces show a broad default smile → emotion named instead of
  behaviour → specific face/body/object action → `[P1:15 RM-P1]`, SW-A2.
- **Screen-relative wording** → "frame left", "we see" → camera language in the page → world positions; shot to
  directing → `[P1:15 RM-E3, RM-E5]`, SW-A3.
- **Wall of action** → beats lost in a long paragraph; editor and director cannot find the turn → one paragraph per beat
  → `[VP; S-P3-sw-01]`, SW-L1.
- **Event written as state** → start frames show the event already done → before-state and event merged → split them
  → `[P1:15 RM-CS2]`.
- **Silent presence omitted** → a present character is missing from frames → the page never says they stay → state
  presence when it matters → `[P1:15 RM-CS1, RQ-25]`, SW-C1 (speakers only).

## Dialogue
- **On-the-nose** → characters name their feelings → writing the emotion, not the objective → rewrite to the action
  (rewrite mode) or flag (locked) → CK-06.D1, SW-D1.
- **One voice for all** → cues covered, speakers indistinguishable → no voice profile → build profiles from the
  writer's lines; vary diction, rhythm, what each avoids → `[AI; CK-05]`.
- **Modern idiom in a period piece** → anachronistic phrases → no research check → research brief; expert for dialect →
  `[AI; CK-40]`, CK-40.J1.
- **Exposition without pressure** → "as you know" exchanges → information not tied to a want → give the telling an
  objective or move it to an image → `[PK]`.

## Rewrites
- **Over-compliance** → every suggestion applied literally; the draft loses its voice → suggestions treated as
  orders → answer the diagnosis; keep the voice markers → `[PK; 02A C1.5]`, `[VP; S-P3-sdev-01]`.
- **Note ignored silently** → a priority-1 note has no change and no reason → no change summary → list every note as
  addressed or not, with why → `[PK; 02A C1.5]`.
- **Collateral rewrite** → lines nobody asked about changed → whole-scene regeneration of text → minimal diff, report
  what changed → `[P1:15 RQ-15]`.
- **Raw notes used** → contradictory changes in one draft → bypassed consolidation → work only from the consolidated
  set → `[VP; S-PR1-21:SE]`.
- **New story fact smuggled in** → a rewrite adds a backstory detail that contradicts the bible → no fact check →
  route to fcc-story-development as a bible delta → fcc-story-development BD checks.

## Adaptation and revision marking
- **Meaning changed by "clarification"** → proposal labelled `none` changes who knows what → meaning test skipped →
  reclassify; story-development review → RP-04.
- **Paraphrased original** → proposal's original cannot be found in the locked text → quoted from memory → quote
  verbatim → RP-03.
- **Unpriced change** → proposal accepted, then frames and clips silently invalid → impact list empty → list units and
  invalidated work → RP-08, fcc-wf-change-request.
- **Renumbered scenes after lock** → departments' records point at wrong scenes → numbering reset by software →
  restore numbers; A/B inserts → `[PK; 02A C1.14]`.
- **Unmarked revision** → changed lines without asterisks or set date → departments work from the wrong page →
  re-issue with marks → `[VP; S-P3-sdev-01]`.

## Downstream defects that start on the page
| Downstream symptom | Page origin | Correct here | Not here |
|---|---|---|---|
| Default expressions in generated performances | Emotion adjectives copied from action lines into specs | Performance spec translates to mechanics (fcc-performance); optional proposal to clarify the line | Do not regenerate from the same spec `[P1:15 §2]` |
| People missing from frames | Silent presence never stated | Ledger (fcc-script-supervision) first; proposal if the text is ambiguous | Not a camera fix |
| Wrong object or burner operated | Camera-relative object wording | Name objects by world id in the ledger; proposal for the line | Not a prompt tweak `[P1:15 RM-E5]` |
| Departments build different versions of a fixture | Script vs canon physical contradiction | Owner question with both texts `[P1:EXP OS-19]` | Not a silent pick |

Rule: if the scene plays correctly with the text unchanged, fix the interpretation downstream and leave the page.
