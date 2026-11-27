# Sources

**Contents:** New sources read this session · Research sources used · Production evidence · Labels and gaps

## New sources read this session (Phase 3)
| Id | Source | URL | Accessed | Status | Used for |
|---|---|---|---|---|---|
| S-P3-color-01 | OpenColorIO documentation, Concepts → "Overview" (page marked as OCIO v1 material) | https://opencolorio.readthedocs.io/en/latest/concepts/overview/overview.html | 2026-11-25 | INSPECTED | scene-linear working space for rendering/compositing; "File format extension does NOT imply a color space"; roles, looks (e.g. per-shot neutral grade, DI look), displays and views; config defines all colour behaviour |
| S-P3-color-02 | Wikipedia, "ASC CDL" | https://en.wikipedia.org/wiki/ASC_CDL | 2026-11-25 | INSPECTED (secondary, encyclopaedic) | slope/offset/power per channel + saturation (v1.2) = 10 numbers; out = (i × s + o)^p; exchange between vendors; carried in ALE, FLEx, CMX EDL; calibrations, viewing and output transforms must be identical at origin and viewing |
| S-P3-color-03 | ACES documentation (docs.acescentral.com): index and "Encodings overview" | https://docs.acescentral.com/ ; https://docs.acescentral.com/encodings/overview/ | 2026-11-25 | INSPECTED (index + encodings page; component pages not read) | ACES2065-1 scene-referred linear AP0 for interchange/archive; ACEScg linear AP1 for CG/compositing; ACEScct quasi-log for grading; ACEScc legacy, ACESproxy ephemeral; input/look/output transforms listed |
| S-P3-color-04 | Frame.io (Adobe), Video Post-Production Workflow Guide, "Shot Matching and Primary Color Correction" (© 2021) | https://workflow.frame.io/guide/primary-color-correction | 2026-11-25 | INSPECTED | primary order luma → chroma → saturation; "measuring and adjusting"; hero shot "best represents a scene's color and exposure"; match scene by scene; looks after matching; scopes; legal Rec.709 levels |
| S-P3-color-05 | Search-result summaries: ProVideo Coalition "Together or apart: organizing the fusion of style and balance"; Noam Kroll on grading order | https://www.provideocoalition.com/together-or-apart-organizing-the-fusion-of-style-and-balance/ | 2026-11-25 | SNIPPET | balance → match → look as common order; some colourists mix steps; look on its own node/layer |

Attempted, not accessible: docs.acescentral.com/system-components/overview/ (HTTP 404). Van Hurkman's *Color
Correction Handbook* (shot-matching chapter) appeared in search results; not read.

## Research sources used (ids resolve in `research/04_SOURCE_CATALOG.md`)
| Claim | Source | Label |
|---|---|---|
| Colourist creates looks with the DoP, matches cameras/shots, QC of all image material, final QC and sign-off with the DoP | S-PR2-29 | VP |
| ACES components, encodings, AMF, ACES 2.0 vs 1.3 | S-PR2-43 | VP (ASWF move, release timing VP-s) |
| CDL-only on-set grading before the output transform; colour pipeline before day 1; conform from originals | S-PR2-01 | VP (historic 2017) |
| Workflow memo, colour management plan, source-of-truth monitor | S-GAP-04 | VP |
| Pulls carry CDL/LUT reference; no baked pre-grades; sidecar `.cc/.cdl`; reversible ops; debayer into a standard space | S-GAP-11 | VP |
| Reference displays (BT.1886 γ 2.4 100 cd/m²; P3-D65 PQ ≥ 1000 cd/m²); HDR first, then trims | S-GAP-09 | VP |
| BT.709 / BT.2020 / BT.2100 versions | S-PR2-42 | VP (index pages) |
| Dailies via input LUT → ACEScct → show LUT → CDL; per-scene LUTs | S-PR2-30 | VP |
| DIT applies CDLs; multi-unit dailies drift fixed by one dailies colourist | S-PR2-31 | PK (snippet) |
| Colour psychology weak and context-dependent | S-CK-20 (via CK-35) | VP |
| Matching practice, reference charts, LUT pipelines | S-CK-44 | IDENTIFIED only |
| Generated media often has undeclared colour space / limited bit depth | `02B` R-C1-05, R-C5-05 | HY |
| Instrument grading is filter-chain/LUT only; "one LUT per project" | `14` §4 | PK (review of the instrument) |

## Production evidence (ROOMS, single project; mechanisms, not norms)
| Claim | Evidence |
|---|---|
| Colour/exposure differences regenerated instead of graded; `grade` code never regenerated | `[P1:15 RM-M4, RQ-13, §7]` |
| Post fix approved on stills failed in motion | `[P1:EXP OS-14]` |
| A fix re-rolled everything; list affected locked shots and options | `[P1:EXP OS-11]`, BM-28 |
| Render view transform, per-zone exposure and white balance, EXR finals | `[P1:EXP §3.2, §3.3]` |
| Window-frame colour: successive owner rulings, newest current | `[P1:EXP EXP-01-12, X-07]` |
| Project policy: clips only trimmed, reframed and graded; no masks | `[P1:15 §8]` |
| Resolution ledger and upscale finish | `[P1:EXP OS-06, EXP-15-03]` |
| Self-certifying checks | `[P1:15 RM-PR1]` |

## Labels and gaps
- Colourist method sources are thin: one society role page, one workflow guide, standards/docs pages; Van Hurkman and
  Blain Brown are IDENTIFIED only. Matching order and hero-shot practice are `[VP]` from one guide plus snippets.
- Colour-difference thresholds (skin ΔE etc.) have no inspected source; they are project calibrations.
- Behaviour of generated media in a managed pipeline (encoding, latitude) is `[HY]`; measure per source class.
- The DoP's co-sign rests on S-PR2-29 (the profession's self-description); no BSC/ASC text confirming it was found.
