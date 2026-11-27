# Worked examples

**Contents:** 1 Small-apartment drama, generated clips on CG plates (evidence case, generic wording) · 2 Mining-town
western, mixed generated and CG sources (fictional) · 3 Documentary-style period piece, archive look (fictional)

## 1. Small-apartment drama (evidence case)
**Sources.** Empty-set plates rendered from a 3D set through a high-contrast view transform with per-zone exposure (a
corridor about 12.5 EV and 3800 K white balance; the kitchen +3.8 EV) and final EXRs; people generated on top as
8-bit display-referred video `[P1:EXP §3.2–3.3]`. Finish: 720p generation upscaled for delivery `[P1:EXP EXP-15-03]`.
**Pipeline record.** Two source classes: (a) generated video, display-referred, untagged → identified as Rec.709-like
by a test render through the same path; (b) plates, display-referred with the view look baked. Look applied after
normalisation; upscale order fixed and recorded.
**Routing in practice.** Exposure and colour differences between generated takes were at first treated as reasons
to regenerate; the project then added a `grade` failure code that is never regenerated `[P1:15 RM-M4]`. A base-asset
note (mould on a wall) once led to re-taking four accepted clips, which brought new errors; since then such notes
first list the affected locked shots and offer now / in the grade / from the next scene `[P1:EXP OS-11]`. In an older season a per-frame recolour of a window passed on
stills and failed in motion (flicker, a white patch on a face) `[P1:EXP OS-14]` — the grade now goes through a motion
review with a flicker measure.
**Finding written.** `F1 | SC/005.3 V1:7 | exposure −0.6 stop vs hero V1:5, same moment; grade attempt clean at full
rate | CK-36.D1 | origin=generation-specification (minor, in grade range) | fix=match in grade per CK-36.D2; do not
regenerate`.

## 2. "Copper Hollow" — 1880s mining-town western (fictional)
**Look intent (DoP).** Day exteriors bleached and dusty, low saturation, warm highlights; mine interiors lit by
carbide lamps — warm key, nearly black fill; a single cold-blue flashback.
**Look spec.** Three look states: L-DAY, L-MINE, L-FLASH. Skin targets per principal under L-MINE (warm, saturation
capped). Protected colours: the copper ore's green stain (story clue), the marshal's faded red scarf.
**Pipeline.** Hero landscapes rendered as linear EXR (scene-referred, ACEScg), actors generated (display-referred,
8-bit). Grading space ACEScct; renders via input transform; generated clips "normalise only" into the same space with
a tested inverse documented as approximate. CDL starting points per look state travel to the VFX vendor with the space
and output transform stated.
**Matching.** Mine scene SC-31: hero = wide with the lamp in frame. Two generated close-ups are 2 steps greener in skin
(drift) → secondary within range. One reverse has the key from the wrong side → not grade: routed to
fcc-cinematography (lighting plan) and generation; the grade keeps it out of the cut until fixed.
**Sign-off.** DoP check packet with before/after frames; owner acceptance separate.

## 3. "The Salt Ledger" — 1970s-set drama with a documentary look (fictional, live action)
**Situation.** Camera log footage plus 16 mm archive. The director asks: "Make the archive match the new footage."
**Decision.** Normalise archive (levels, neutral against its own source) and match exposure and contrast; do **not**
remove its grain or palette shift — the approved look spec (D-07, 2026-10-12) states "archive reads as archive". The
request conflicts with D-07; it is a look change, reserved: escalated with frames of both options, current grade kept.
**QC.** fcc-technical-qc flags legal-range excursions in two archive clips → fixed in the grade (soft clip), re-measured.
