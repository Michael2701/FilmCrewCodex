# The director's correction routes

**Contents:** Principle · Observation first · Route table · Worked diagnosis · Choosing the correction · Re-covering vs
retrying · When to escalate · Recording

## Principle
When a shot, cut or review finding fails, the director's question is: *which upstream decision was wrong?* The
correction loop (fcc-correction-loop) is followed in order; this file adds the directing side: how to tell an
interpretation, staging, coverage or brief defect from a downstream one. Correct the earliest defective artifact;
never regenerate from the same spec, and never adjust a downstream spec to match a wrong upstream one.

## Observation first
Write the observation in neutral terms with evidence ("in S05 she looks at the lens from 1.2 s"; "after the cut both
characters look toward the same side"). Then list hypotheses, earliest origin first. Keep them apart: an observation is
not a cause `[P1:15 RM-M3]`.

## Route table
| Observation | Ask first (earliest) | Typical directing origin | Correct here |
|---|---|---|---|
| The scene plays but means something else | Does the beat sheet state this beat's event and what the audience must understand? | interpretation | §1 beats; if the text itself fails → change request (reserved) |
| The scene is coherent but flat; nothing turns | Is the turn stated and does a correlate carry it? | interpretation / intent | §1 turn and correlate |
| Generic expression, wrong reaction timing | Did the brief give intention + stimulus, or a result adjective? | brief | §1/§3 intention; then fcc-performance |
| Look goes to the lens or past the partner | Is the target named in world terms? Is it near the lens axis? | staging / brief (screen-term gaze) or camera placement | §2 target; fcc-cinematography moves the camera if the angle is small (CK-18.D2) |
| Eyelines do not meet across the cut | Was the cut pair designed, or each shot solved alone? | coverage | §7a set-up pair; fcc-script-supervision eyeline map |
| Body through furniture, actor inside a door sweep | Was staging handed as data and validated? | staging → previs | §2 re-stage with the same motive; §4 revalidate |
| Required person or object not visible | Was it a must-see requirement with priority? Does presence ≠ visibility apply? | staging / required content | §2 priorities, §5 required content |
| Extra or missing people | Is everyone in the ledger? Did the brief require too many people in one frame for the method? | staging / coverage | §2 presence vs visibility; re-cover as singles |
| Jump cut, repeated image | Do two set-ups serve the same beat from near-identical views? | coverage | §7a merge or differentiate by beat, not by variety |
| Scene cannot be cut, no air | Durations from evidence? Reaction available? | coverage | §7a/§7b durations, add reaction set-up |
| Unmotivated angle or height | Is there a stated motive? | camera motivation (brief) | §9 cinematography brief; default to eye line |
| Shot right, sequence wrong | Was an animatic reviewed? | coverage / interpretation | sequence-level revision before spend |
| Same defect after a correct, complete spec, twice | — | model limitation (not directing) | method change: re-cover, split, insert; record scope |
| A planned instrument lost in execution (close-up became medium, insert or move dropped, two-shot split, a scripted person removed) | Which beat did the instrument carry, and what carries it now? | visual strategy (§1a) | §1a re-plan the beat with a substitute inside the craft defaults (fcc-cinematography `shot-design.md` §3); a scripted person covered off screen stays in the ledger as present, not seen; removing them from the story is reserved; never accept it as a per-shot change |

## Worked diagnosis
A two-person exchange: in the reverse, the listener looks into the lens. Observation: gaze within a few degrees of the
lens axis. Earliest question: the brief said "she looks at him, off-screen right" — screen-term gaze, and the
partner's mark is almost behind camera. Origin: staging/brief (§2) plus camera placement. Correction: name the target
(his eyes at his mark), ask cinematography to move the camera so the gaze-to-lens angle is above the project
threshold, revalidate CK-18.D1/D2 for both shots of the pair. Do not regenerate the clip with "do not look at the
camera" added — that leaves the cause in place `[P1:15 RM-C3, RM-E3]`.

## Choosing the correction
- Change one declared variable per attempt when the cause is uncertain; write the hypothesis first.
- Fix on the defect's axis: a vertical crop is a tilt or height change, not a pan `[P1:15 RQ-33; P1:EXP OS-22]`.
- Prefer a staging or coverage change that keeps the beat over a change that weakens it; if every option weakens a
  must requirement, decide by priority and record it.
- A correction to a locked package is a change request; list what it invalidates (§11).

## Re-covering vs retrying
Retry only when the failure class is one a new attempt can plausibly fix (stochastic artefact). Planning defects go
upstream. A set-up that fails repeatedly with a correct spec is re-covered (split into singles, insert, different
size) `[P1:15 RQ-11, RM-ED3]`; the reference production re-covered a two-face eyeline exchange as singles and each was accepted at the
first attempt `[P1:EXP EXP-06-08]`.

## When to escalate
Only on the stop conditions of fcc-correction-loop: budget, retry limit, missing capability, a reserved decision (the
fix needs a story, dialogue, canon or creative-brief change), or no credible improvement path. Send the escalation
packet; continue with unaffected units.

## Recording
Each turn: `open_corrections` entry with the finding line, origin, artifact, correction, tried list and result. A
lesson that might generalise goes to a lesson record, not into this skill.
