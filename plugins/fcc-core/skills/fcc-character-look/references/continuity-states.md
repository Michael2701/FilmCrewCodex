# Continuity states: breakdown, conditions, injuries

**Contents:** 1 What continuity protects · 2 Breakdown and ageing · 3 Conditions (wet, dirty, sweat, blood) ·
4 Damage (torn, burnt) and repair · 5 Injury progression · 6 Out-of-order production · 7 State variants as
references · 8 Salience

## 1 What continuity protects
Consistent physical state of wardrobe, hair, make-up and wounds within continuous story time; state changes also carry
story time `[CK-22]`. Costume continuity is checked "from one take to the next"; because scenes are shot out of
sequence the department tracks every session, works with the script supervisor, takes continuity photographs, keeps
notes and "anticipate[s] possible scripted and unscripted costume inconsistencies" `[VP; S-P3-CL-02]`. Hair and
make-up must match "appearance at end of previous sequential take" and the impact of the filming process on
appearance is itself tracked `[VP; S-P3-CL-03, S-P3-CL-04]`.

## 2 Breakdown and ageing
Garments are aged where wear happens naturally: fading and fraying at elbows and knees, wear on cuffs, collars and hem,
jeans bagging at the knee, pockets stretched by what is carried, aprons and work clothes soiled in specific areas
`[VP; S-P3-CL-01]`. Methods (washing many times, brushing, dye and oil for sweat stains, abrasion, dust) are physical;
in generated production their *result* is the spec: name level and location per item (`wear` field), and approve a
reference showing it `[AI]`. Several jackets "aged to look identical on screen" is the physical answer to repeated
takes `[VP; S-P3-CL-01]`; the generative answer is one approved reference per state, used every time.

## 3 Conditions (wet, dirty, sweat, blood, soot, snow)
Each condition has `kind`, `where`, `level` and `cause` (the scene). Within continuous time it persists or
progresses (wet → damp → dry takes story time; dried mud stays); it ends only by a stated event (towel, change,
wash) recorded as an event or reset. A generated character coming in from rain must arrive wet, and stay wet in the
next shot `[CK-22; AI signatures: food/drink and dirt reset]`.

## 4 Damage and repair
Torn, burnt, bloodied, stained are **permanent** until a repair or replacement is stated. A torn sleeve in story day 3
cannot be intact later on day 3, nor on day 5 unless mended (`repaired`) or replaced (new item id). The start frame of
the damage shot shows the garment *before* the event `[P1:15 RM-CS2]`.

## 5 Injury progression
Stages (default vocabulary, project canon may refine): fresh → swollen → bruised → yellowing → healing → healed → scar.
Order by **story** time, not production order; never regress; do not vanish before `healed`; each injury names its
cause. Timings of bruise colour change vary by person and depth `[PK]` — the project sets a progression table per
injury in canon or in the sheet's notes; the checker only enforces order. Ageing make-up across years follows the
same logic with stages per era.

## 6 Out-of-order production
Live action shoots out of sequence; AI production *generates* out of sequence and often regenerates single shots
weeks later. The look sheet is the memory: before every shot, read the look id and the state at that scene (start
state + events up to the scene). The ledger (fcc-script-supervision) carries per-shot states; the sheet supplies the
vocabulary and causes `[P1:15 RQ-07]`.

## 7 State variants as references
Physical productions keep multiples for stunts, ageing stages and wet scenes `[VP-s; S-P3-CL-06]`. The generative
equivalent: each visible state (dry/wet, intact/torn, clean/bloodied) is a separate approved reference variant, because
a generator does not remember what happened in the last shot `[AI]`. List them in `look-reference-brief.md`.

## 8 Salience
Rank mismatches by attention and story: viewers miss many changes; story-relevant state and identity cues matter
most; editors accept minor mismatches for performance `[CK-22; S-CK-30]`. Do not spend regeneration on a non-salient
button; do fix a missing wound in a close-up.
