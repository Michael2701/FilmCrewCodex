# Continuity report — <scene> · <stage: plan | previs | frames | clips | cut> · <date>

<!-- Owner: fcc-script-supervision. One report per scene and stage. FIXED = headings and line formats; VARIABLE = content.
     Findings use the fcc-findings line format with check ids. Record, verify, flag: this report never resolves a
     contradiction and never edits screenplay, canon or decisions. -->

**Inputs reviewed:** ledger `<path>` v<n> (sha256 `<…>`), screenplay `<path>` (sha256 `<…>`), frames/clips `<paths>`
(whole frames, full resolution, used interval), camera.verify / continuity.check_cuts reports `<paths>`.
**Script check:** `check_ledger.py` VERDICT `<PASS|FAIL|UNKNOWN>` (<n> blocking, <n> unknown).

## 1. Lined script (coverage per line)
<!-- Paste `check_ledger.py --lined` output. | = speaker on screen, ~ = heard only, . = not covered. -->

## 2. Findings
<!-- One line per defect. Rank by salience (centre of interest, story-relevant objects, identity cues, text). -->
```
F1 | SC-07/S03 PR-cup.location | S02 out counter.left_end → S03 in counter.right_end | SS-D1 (CK-22.D1) | origin=continuity | fix=…
```

## 3. Generative continuity (frames and clips only)
| Unit | Class | Evidence (time, whole-frame region) | Ledger expectation | Salience | Route |
|---|---|---|---|---|---|
| | identity swap / extra or missing person / prop swap / state teleport / prop reset / object permanence / mirrored frame / time-of-day or light drift | | | hero/story/background | regenerate (stochastic) / spec / ledger / references / accept-for-performance (decision id) |

## 4. Cut pairs (eyelines, screen direction, match on action)
| Cut | Eyelines meet? | Direction / exit–entry | Action phase at cut | Finding |
|---|---|---|---|---|

## 4a. Instrument departures (scripted vs planned vs executed)
| Beat | Turn beat? | Scripted | Planned | Executed (measured) | Departure | Substitute or acceptance (decision id; card id only if beyond the craft defaults) | Finding |
|---|---|---|---|---|---|---|---|
<!-- A lost CU/insert/two-shot/move/person on a turn beat without a substitute or acceptance is F3 → fcc-directing. -->

## 5. Declared departures honoured (information, not defects)
<!-- id, what, decision id + date; confirm the departure's "still required" condition holds. -->

## 6. Open questions (contradictions not resolvable by date)
<!-- Q-id · both texts quoted with dates and authority rank · what it blocks · the decision needed. -->

## 7. Handoff
**Exit state** of this scene = ledger `exit_state` (sha256 `<…>`); next scene `<id>` starts from it.
**Notes for the editor:** <which set-ups cover which lines/actions; preferred matches; accepted mismatches with decision ids>.
**What this report does not establish:** owner acceptance, geometric feasibility beyond the cited reports, sync quality.
