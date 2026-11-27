# Worked examples

**Contents:** E1 Period drama: the keeper's daughter (fictional) · E2 Contemporary thriller: a courier over five
story days (fictional) · E3 Evidence case: identity and wardrobe drift (single production, generic wording)

## E1 Period drama — 1890s keeper's daughter (fictional; see the template `look_sheet.yaml`)
**Breakdown.** Five scenes, two story days. Day 1 evening chores (apron with flour, sleeves pushed up); she removes
the apron to read a letter (event, item removed). Day 2 storm: shawl added, soaked (condition wet, cause SC-03), shawl
torn on the gallery rail (event SC-05, permanent), palm grazed on the iron rail (injury fresh, cause SC-05).
**Design.** Faded indigo wool work dress with a mended cuff (re-worn clothing reads true), unbleached linen apron,
grey knitted shawl; plait pinned up for work, down under the shawl in the storm. Silhouette from period undergarments
noted for performance (restricts reaching overhead). Invariants from identity canon: eyebrow scar, mother's ring on the
right hand — present in both looks.
**Checks.** Checker PASS; F4 advisory until a reference showed the flour-dirty apron. Reference brief: whole-person dry
and wet variants for day 2, torn-shawl detail, ring detail with side. Expert question: knitted shawl pattern typical for
the region and decade (`period_check: uncertain` until answered).

## E2 Contemporary thriller — a courier across five story days (fictional)
**Breakdown.** Story days 1–5 shot (generated) in order 4, 1, 5, 2, 3. Day 2 a bicycle crash: cut above the left
eye (fresh), torn right knee of the jeans. Day 3 the cut is swollen, day 4 bruised, day 5 yellowing. Jeans: torn from
day 2 on; a repair on day 4 (story event: she patches them) → `repaired` thereafter. Courier jacket is an identity
invariant (canon): high-visibility orange with a reflective band, present every day.
**What went wrong first.** The draft sheet listed day 5 as "bruised" and day 4 as "yellowing" (LS-02 regression);
fixed in the sheet before any frame. Later a day-1 shot showed the cut: origin = reference preparation (the day-4
whole-person reference was selected for a day-1 shot), not the sheet; the reference selection was corrected and the
shot regenerated once.
**Scale.** Courier boots add 0.03 m; the helmet adds 0.06 m in helmeted shots → `height_delta_m` used by the head-top
gap expectation for the two-shot with a taller detective.

## E3 Evidence case — identity and wardrobe drift (one production; generic wording)
- A blind reviewer saw "two different women" in one character across frames while the face metric passed every frame
  (stout vs gaunt, different apparent age) → whole-person identity QC `[P1:EXP OS-07; P1:15 RQ-27]`.
- Five to seven references in one request mixed people; one character appeared in another's headscarf
  `[P1:EXP EXP-07-08]`.
- Identity references were frontal studio portraits; characters stood "as for a passport" and back-to-camera requests
  came out facing camera `[P1:15 RM-P4]`.
- Small or back-turned faces lost identity `[P1:EXP OS-16]`.
- The production's decision to maintain canonical wardrobe alongside geometry, heights and props is confirmed
  `[P1:EXP EXP-06-05]`; the specific garments and colours were canon values, not method.
