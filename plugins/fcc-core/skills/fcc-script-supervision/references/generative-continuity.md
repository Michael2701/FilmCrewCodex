# Generative continuity analysis

**Contents:** 1 Principle · 2 Failure classes · 3 Review procedure · 4 Salience and acceptability · 5 Metrics as
tripwires · 6 Routing

## 1. Principle
Shots generated independently share no world, no timeline and no memory: every state that should persist must be
specified per shot and verified per frame `[AI; 06 §1.17]`. Object permanence covers *state*, not just presence
`[VP; S-AN-24]`. Review whole frames over the whole used interval, never isolated faces or crops: assembly and crops
hide scale, grounding and edge defects `[P1:15 RQ-22, OS-01]`.

## 2. Failure classes (name them exactly in findings)
| Class | Signature | Typical origin |
|---|---|---|
| identity swap | a character's face, build, age or costume belongs to someone else; two people blend | reference set (too many or mixed refs), small/back-turned face `[P1:15 OS-07, OS-16, EXP-07-08]` |
| extra / missing person | a stranger or double appears; a present person who must be seen is gone | presence vs visibility error in the spec; generator composition limit with many people `[P1:15 RM-G1, RM-G5, RM-CS1]` |
| prop swap | a recurring object changes identity (saucepan → pot, lorry ↔ car) | no approved reference `[P1:15 RM-CS3]` |
| prop scale | object rendered at the wrong size | reference without scale `[P1:15 RM-H4]` |
| state teleport | an item's state or place jumps across a cut with no action | ledger chain gap or spec start state ≠ previous end state |
| prop reset | consumable or practical returns to an earlier state (glass refills, burner relights, cigarette unburns) | spec omits the current state; regeneration from an older frame |
| object permanence | object vanishes when occluded, duplicates, passes through a hand | generator; hand-object contact unspecified `[P1:15 RM-O1]` |
| unscripted object | attention or hazard prop not in the script appears or is activated | spec gave the prop outside its scripted shots `[P1:15 RM-O3]` |
| set redraw | room geometry, windows or furniture change behind a moving person | generator re-synthesises occluded background `[P1:15 OS-15, RM-PD4]` |
| mirrored frame | text reversed, asymmetric details swapped | regeneration or reverse-angle generation (CK-16.M1) |
| light / time drift | key side flips, sky or practical state mismatches the time of day | spec silent on light; recoverable exposure/colour goes to the grade, not regeneration `[P1:15 RM-M4]` |
| before-state error | first frame already shows the shot's event done | start frame described the content, not the first moment `[P1:15 RM-CS2]` |

## 3. Review procedure
1. Load the ledger shot (`state_in`, `state_out`, `visibility`) and the unit's generation spec (beats, end state).
2. View the first frame, last frame and the used interval at full resolution, whole frame; sample during declared
   changes and around occlusions.
3. Count people; identify each against the whole-person reference (age, build, costume, face); check holders and hands,
   prop identity and scale against references, practical and door states, looks, light direction.
4. Check that each declared change happens, in order, at about its `at_s`, caused by the right person; and that nothing
   else changes.
5. Write findings (fcc-findings format) with time stamps and the ledger field they violate; fill the generative table of
   the continuity report.

## 4. Salience and acceptability
Rank by attention and story (CK-22): centre of interest, story-relevant objects, identity cues, readable text first;
background details last. Viewers miss many changes across cuts, even on attended actors `[VP; S-CK-01]`; editors put
emotion and story before 3D continuity `[VP; S-CK-30]`. A non-salient mismatch is information (F4) unless canon or a
decision makes it binding; accepting a mismatch for a better take is a directing/editing decision recorded with its id.

## 5. Metrics as tripwires
Identity similarity, person counts and object tracking flag candidates; they do not accept. Uncalibrated identity
checks warned on almost every take without real errors `[P1:15 RM-G6]`; a face metric passed two visibly different
people `[P1:15 OS-07]`. A metric gates only after calibration with positive and negative controls `[P1:15 RQ-14]`;
`qc.frames` is the capability, its thresholds are project T3 data.

## 6. Routing
Earliest defective artifact first (fcc-correction-loop): ledger wrong → fix ledger; spec omitted the state → generation
planning re-derives the spec; reference missing or mixed → consistency-references; presence/visibility design →
directing/camera; stochastic artefact with a correct spec → regeneration inside the retry policy; exposure/colour →
grade. Do not ask for regeneration when the spec still contains the cause.
