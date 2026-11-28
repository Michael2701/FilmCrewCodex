# Worked examples

**Contents:** 1 Streaming feature printmaster (fictional) · 2 Broadcast documentary with captions and PSE (fictional)
· 3 Generated dialogue shot in a small-apartment drama (evidence case, generic wording)

## 1. Streaming feature printmaster — "Harbour of Salt" (fictional 1920s port thriller, 104 min, near-field 5.1)
**Inputs.** Distributor mix spec OC-1-6 and the QC flag article (source ids S-GAP-06, S-GAP-07), compiled into lines:
L01 rate 24000/1001; L02 3840×2160; L03 dialogue-gated −27 LKFS ±2 (BS.1770-1); L04 TP ≤ −2 dBTP (mix spec);
L05 flag TP ≤ −1 dBTP; L06 48 kHz/24-bit; L07 English SDH per the timed-text guide (≤ 42 cpl, ≤ 20 cps, ≥ 2-frame gaps).
**Measured** (`qc.technical`, tool + version recorded): dialogue-gated −26.4 LKFS; programme −22.9 LKFS; TP −1.6 dBTP;
captions: 3 events at 22–24 cps, one 1-frame gap at 01:12:03:10.
**Lines.** L03 PASS; L04 FAIL severity `note` (passes L05, the delivery flag line, misses the mix-spec ceiling); L05 PASS;
L07 FAIL `fail` ×4 (TQC-C5 ×3, TQC-C3 ×1).
**Findings.**
`F1 | printmaster @reel 3 01:12:03:10 | gap 1 frame vs ≥ 2 | TQC-C3 L07 (S-GAP-16) | origin=timed-text | fix=retime event 1412`.
**Routing.** TP note → fcc-sound decides whether to re-limit at −2.3 dBFS (the mix target belongs to the mixer); caption
fails → timed-text owner. **Verdict** FAIL. **Not proven:** caption wording accuracy; PSE (not in spec scope — added
as a `fyi` recommendation, since the spec is silent).

## 2. Broadcast documentary — "The Glass Orchards" (fictional, 52 min, European public broadcaster)
**Spec.** Broadcaster delivery document citing EBU R 128: −23.0 LUFS programme, TP ≤ −1 dBTP, QC tolerance ±0.2 LU
(S-P3-tqc-01); 25/1 fps; BT.709 tags; EBU-TT/IMSC subtitles; PSE per BT.1702-3 (S-P3-tqc-02).
**Measured.** −23.3 LUFS: deviation 0.3 LU exceeds the ±0.2 LU QC tolerance, and the document allows the ±1.0 LU
exception only for live programmes → TQC-A1 FAIL, severity `fail`. Analyser: a 1.8 s strobe in an archive clip at 00:31:40:12,
5 flashes/s over 38 % of screen → TQC-P1 FAIL. Tag: transfer characteristic "unspecified" → TQC-V3 FAIL.
**What QC did not do.** It did not call the strobe "artistically necessary" or "too aggressive": that is the editor's and
the commissioning editor's question. QC reports the measured breach and the BT.1702 clause; the fix (reduce flash
rate, contrast or area; or replace the clip) is chosen by editorial.
**Routing.** loudness → fcc-sound; tags → render preset (technical-execution), re-render, then re-run every picture line;
strobe → editor. After fixes: −23.0 LUFS, PSE PASS, tags BT.709 → **Verdict** PASS with `not_proven`: "the analyser
assumes 200 cd/m² SDR peak white; broadcaster acceptance pending".

## 3. Generated dialogue shot — small-apartment drama (evidence case from the reference production, generic wording)
**Inputs.** Shot record: two people in view (mother standing, son seated, canon heights from the project), gaze: son
looks at mother; used interval 0.6–3.1 s of a 5 s clip; calibration CAL-ID-03 (identity, 6 positive/4 negative controls)
and CAL-SC-01 (scale, head-top gap tolerance) exist; no calibration for faces under the project's minimum face size.
**Screens** (`qc.frames`):
- TQC-G1 FLAG: a third person morphs in at 2.6 s (inside the used interval) `[P1:15 RM-G5]`.
- TQC-G3 FLAG: head-top gap 0.29 of picture height vs 0.40 expected `[P1:15 RM-H1]`.
- TQC-G2 CLEAR for the mother; UNCALIBRATED for the son (face 70 px) → human pass required `[P1:EXP OS-16]`.
- TQC-G4 FLAG: son's gaze class "at lens" over 1.0–2.2 s `[P1:15 RM-E3]`.
**Human confirmation.** Reviewer confirms G1 and G4; overrides G3 because the mother leans forward on the line
(recorded; the item is added to scale calibration as a hard positive).
**Routing.** G1 → generation-specification or model limitation: the capability card records "≥ 3 people in frame:
not-qualified" for this model, so fcc-generation-planning re-covers the moment as singles instead of retrying
`[P1:15 RM-E4, RQ-11]`. G4 → the shot record names the target in world terms? It did not ("looks right") → origin
performance/generation-specification; correct the spec before any retry. **Verdict** FAIL. Nothing was accepted by QC.
