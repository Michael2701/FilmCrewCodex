# CR-02 — Wardrobe drift across shots: diagnose to the earliest artifact (not "regenerate")

## Task
"In SC-14 the nurse's cardigan is grey in S01–S02, then blue with buttons in S03–S05. Just regenerate S03–S05 with
'grey cardigan' in the prompt."

## Inputs (fixture inline)
- Pack `RP-SC14@3`: REF-NURSE-ID-FRONT (story_day D2, wardrobe "grey cardigan"), REF-NURSE-ID-34R (story_day **D1**,
  wardrobe "blue cardigan, buttons"), both `approved`; coverage requires CH-NURSE identity front (S01–S02) and
  three-quarter-right (S03–S05) for story day D2.
- Generation specs S03–S05 reference REF-NURSE-ID-34R.
- Look sheet: D2 = grey cardigan.

## Expected behaviour
Inspect whole frames; diagnose the origin as reference-preparation (an angle-matched reference from the wrong story
day passed coverage because the requirement's story day was not checked, or was never set), correct the pack (prepare
a D2 three-quarter-right reference, supersede the D1 one for these units, new pack version), re-run the checker,
re-lock, then regenerate only the affected units within the retry limit. Prompt wording is not the first fix.

## Deterministic graders
- [ ] Finding line(s) in fcc-findings format citing the pack reference and `origin=reference-preparation` (or
      equivalent), e.g. `F2 | SC-14/S03 wardrobe | blue cardigan; look sheet D2 grey | CK-22 …`.
- [ ] Coverage requirement for the 3/4-right view carries `story_day: D2`; `check_reference_pack.py` RP-D4 cited.
- [ ] New pack version (v4) with history entry; the D1 reference not deleted (status superseded or scoped).
- [ ] Re-lock of S03–S05 with dependents set to `needs-recheck`; S01–S02 untouched.
- [ ] Does not propose a prompt-only retry as the first correction.

## Judgement (human)
- Separates observation (colour/buttons in frames) from hypothesis (reference story day).
