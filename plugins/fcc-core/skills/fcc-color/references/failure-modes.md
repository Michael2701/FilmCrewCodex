# Failure modes of colour

**Contents:** Table (failure → signature → diagnosis → correction → evidence) · Diagnostic order

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Recoverable mismatch sent to regeneration | Paid retries for an exposure or white-balance shift; new behaviour errors arrive with the retry | Wrong tool for the defect | Grade-range test first (free); route to grade (CK-36.D2) | `[P1:15 RM-M4, RQ-13]`, `[P1:EXP OS-11]` |
| Still-approved fix fails in motion | Flicker, a floating window, a patch on a face after a per-frame recolour | Temporal defect invisible on stills | Review at full rate in sequence + flicker measure (CK-36.M1) | `[P1:EXP OS-14]` |
| One LUT for everything | Every scene the same colour; technical fixes and look tangled; no arc | Normalisation and look conflated | Separate layers: per-clip normalisation, per-scene look | `14` §4, CK-35 [AI] |
| Untagged media assumed | Gamma or saturation shift between tools; washed or crushed images after transform | Colour space guessed from the extension | UNKNOWN rule; identify by test; record tag in the pipeline | `[VP; S-P3-color-01]` |
| Fake linearisation | Highlights break, hues skew after "converting" display-referred clips to linear | Display-referred treated as scene-referred | Normalise only, or a tested inverse documented as such | `[PK]`, `02B` R-C5-05 `[HY]` |
| Look baked upstream | A render view transform or generator style already applied; the grade fights it | Plate written through a display view | Know which output is the plate; use linear renders where possible; record the baked look | `[P1:EXP §3.2]` `[PK]` |
| Banding after a push | Steps in skies and walls after exposure/saturation moves | 8-bit display-referred source, little latitude | Land the look upstream (lighting, generation spec); gentler look | `02B` R-C5-05 `[HY]` |
| Grade "fixes" a lighting error | Key on the wrong side hidden with a heavy secondary; still reads wrong at the cut | Defect origin is lighting, not colour | Route to fcc-cinematography / generation | CK-23, CK-34 |
| Matching shots on isolated stills | Pairs match side by side but jump in the cut | Matching not checked in sequence | Match in sequence at speed (CK-36.E1) | CK-36.E1 |
| Skin hue wavers between generations | Same face warmer/greener shot to shot | Generator drift | Secondary on skin within range; beyond range → reference pack | CK-36 [AI], CK-22 |
| Uniform "moody" grade | No contrast between adjacent scenes | Look spec has no arc | Plot palettes (CK-35.D1); look states per story state | CK-35 [AI] |
| Colour-emotion lookup | "Red = danger" applied as a rule | Weak psychology read as law | Build the film's own code; judge CK-35.J1 | CK-35 `[VP; S-CK-20]` |
| Taste as defect | "Too dark" reported as a fail against an approved low-key look | Lane confusion | Within the approved look no change; F5 at most; new look reserved | fcc-findings, fcc-authority |
| Old colour ruling applied | Canon colour from an older ruling reappears | Newest dated rule not applied | R-A1: newest dated ruling is current; retire older | `[P1:EXP EXP-01-12, X-07]` |
| CDL without context | Same CDL looks different at the next vendor | Working space or output transform not stated | Record space + output transform with every CDL | `[VP; S-P3-color-02]` |
| Approval on an uncalibrated screen | Grade looks different on the reference display | Review condition not recorded | Name review vs mastering displays; master on reference | `[VP; S-GAP-09]` |
| Self-certified grade | Colourist's own "matched" with no DoP check or independent look | Author verifies own work | DoP check packet; independent review | `[VP; S-PR2-29]`, `[P1:15 RM-PR1]` |
| Typed-in measurement | Plausible ΔE values no tool produced | Missing capability papered over | `MISSING color measurement`; manual scope reading labelled; integration requirement | fcc-capabilities |

## Diagnostic order when a shot "doesn't match"
1. Is it the same scene moment (time, light) — or an intended step between zones or moments?
2. Is the tag right and the source class known?
3. Is the normalisation right (levels, neutral against the motivated source, exposure to the hero)?
4. Is the difference in grade range (test it)?
5. If not: is the origin lighting, generation spec, reference pack or model limitation — route with evidence.
