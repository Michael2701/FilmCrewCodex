# Look spec — <project> · v<N> · <date>
<!-- Owner: fcc-color (from look intent owned by fcc-cinematography). One file per project; one block per look state.
     FIXED = headings and field names. VARIABLE = values; derive them from approved look references, the lighting plan
     and canon colours; never invent an approval. Technical pipeline (part A) and creative look (part B) stay separate:
     normalisation never carries the look, and the look never repairs a technical error. -->

**Status:** draft | DoP-checked (review id) | owner-accepted (approval id) · **Supersedes:** v<N-1> (what changed)
**Look intent source:** cinematography look book / lighting plan refs (path + hash) · approved decisions (id, date)

## A. Colour pipeline
| Field | Value |
|---|---|
| Grading working space | e.g. ACEScct / a camera log space / display-referred Rec.709 (state which, and why) |
| Compositing working space | e.g. ACEScg linear |
| Look application point | before output transform; layer/node name |
| Look carriers | CDL (`.cc`, values below) · LUT (asset id + sha256) · grade project version |
| Output transforms | per deliverable: SDR BT.709 / BT.1886 · HDR PQ (peak) · web sRGB · trims |
| Mastering / review display | reference display, calibration date, conditions; review-only displays named as such |
| Config and versions | ACES version / OCIO config name + version + hash; tool versions |

### Source classes and normalisation
| Source class | Encoding as delivered | Tag (primaries / transfer / matrix / range) | Bit depth | Input transform or "normalise only" | Tested on (reference, date) | Known limits (grade range) |
|---|---|---|---|---|---|---|
| e.g. generated video, model X vN | display-referred | UNKNOWN → identified by test | 8-bit 4:2:0 | normalise only | grey/skin chart render, 2026-… | ~… before banding (project calibration) |
| e.g. CG render, linear EXR | scene-linear | … | 16-bit float | … | … | … |
| e.g. CG render, PNG through a view transform | display-referred, view look baked | … | 8-bit | … | … | … |

## B. Look states
### Look <id> — <name> (scenes: SC-…)
- **Story job:** what this look says about the world, time, character state; where it begins and ends (CK-35 arc).
- **Reference frames:** path + sha256 → what to take from each (contrast / palette / skin), not content.
- **Contrast and black:** black level, toe, contrast; **highlights:** roll-off, what may clip.
- **Temperature and tint:** relative to the motivated source (CK-34), e.g. "candle-warm key, neutral-cool fill side".
- **Saturation and palette:** overall saturation; dominant / accent colours (shared with production design).
- **Skin targets:** per principal, hue/saturation range under this light; how far the look may move skin.
- **Protected colours:** canon colours (costume, set, story props) with reference and tolerance.
- **Texture:** grain, sharpening, halation/diffusion, vignette.
- **Never:** e.g. "night never reads as day"; "no teal shadows".
- **CDL starting point (optional):** slope (r,g,b) · offset (r,g,b) · power (r,g,b) · saturation — and the space it applies in.

## C. Time-of-day map
| Scene | Story day / time | Motivated sources | Look state | Notes on cuts between zones (exposure/WB steps that are intended) |
|---|---|---|---|---|

## D. Sign-off record (pointers, not signatures)
DoP check: review record id/date · Owner acceptance: signed approval id/date · Open items.
