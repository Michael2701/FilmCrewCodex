# Shot-match notes — <scene> · grade v<N> · EDL <id> v<M> · <date>
<!-- Owner: fcc-color. One file per scene per grade version; consumed by the DoP check (fcc-cinematography), the
     independent review and fcc-technical-qc. Findings use the fcc-findings line format. Measurements without a bound
     tool are recorded as manual scope readings, labelled as such. -->

**Look state:** <look id> (look spec v<N>) · **Time of day:** <tag> · **Reference display:** <name, calibration date>

## Scene moments and hero shots
| Moment | Events (EDL track:seq) | Hero shot | Why this hero (exposure, skin, source visible) |
|---|---|---|---|

## Per shot
| Event | Asset (id, sha256) | Source class / tag | Normalisation (CDL or values) | Match change vs hero | Measured (method) | Motion/flicker review | Status |
|---|---|---|---|---|---|---|---|
| V1:3 | A-… / … | gen video, 8-bit | slope … offset … | −0.3 stop, warmer 2 steps | skin ΔE to hero … (tool / manual) | full rate, in sequence: clean | matched |

## Findings and routing
`F<n> | <scene>/<event> | <evidence: measurement or observation, timecode> | <check id: CK-36.D1/D2/M1, CK-23.D1/E1, look spec item> | origin=<…> | fix=<…>`

| Finding | Grade attempt (what, result) | In grade range? | Route (grade / lighting / generation / references / VFX / QC) | Status |
|---|---|---|---|---|

## Between moments and scenes
- Intended steps (zone changes, time jumps): which, and kept as the lighting plan states.
- Adjacent-scene contrast (CK-35.E1): note.

## Not proven by these notes
That the look serves the story (judgement, DoP check and owner); deliverable compliance (fcc-technical-qc); that
measured differences are invisible at the cut (CK-36.E1 is judged in the cut).
