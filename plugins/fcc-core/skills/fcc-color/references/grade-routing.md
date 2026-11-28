# Defect routing: grade, or upstream?

**Contents:** The rule · Grade-range test · Routing table · Base-asset notes on locked shots · Project policy on local
corrections · Revalidation · Recording

## The rule
A colour or exposure mismatch within grade range goes to post, not to regeneration (CK-36.D2, `[P1:15 RQ-13]`).
The reference production treated colour and exposure differences as reasons to regenerate until a `grade` failure code that is never
regenerated was added `[P1:15 RM-M4; §7]`. Grading is free; a paid attempt is not, and it brings new behaviour errors
with it — re-taking four accepted clips to fix a base-asset issue introduced towel timing, flame and stranger errors
`[P1:EXP OS-11]`.

## Grade-range test
"Within grade range" means the correction reaches the look spec without visible artefacts on this source class, in
motion. Decide by trying it (free), not by guessing:
1. Apply the correction on a copy (versioned grade node, CDL or LUT); never on the source file.
2. Check for artefacts at native resolution: banding, noise lift, clipped or crushed detail the shot needs, skin
   breakup, edge halos from qualifiers.
3. Review at full frame rate in sequence with the neighbours; flicker measure for any local or temporal fix
   (CK-36.M1).
4. If it holds: grade. If not: record why (the observed artefact) and route upstream with that evidence.
Calibrate the source class's typical limits once (e.g. how far an 8-bit generated clip can be pushed before banding)
and record them as a project note (T5), not a craft rule.

## Routing table
| Symptom | Usually in grade range? | Route |
|---|---|---|
| Global exposure or contrast offset between shots of one moment | Yes | grade (match to hero) |
| White balance / tint difference, shot vs reverse | Yes | grade |
| Skin or wardrobe hue drift between generations | Usually (secondary) | grade; beyond range → fcc-consistency-references (reference pack) |
| Different "house look" between generators in one scene | Usually | normalise per source class, then match |
| Clipped highlight or crushed shadow with needed detail | No (data gone) | fcc-generation-planning / fcc-cinematography (exposure in the spec) |
| Key light from the wrong side; shadows contradict the source | No | fcc-cinematography lighting plan → regenerate or relight |
| Practical on but not lighting; sky time of day wrong | No (needs local work) | lighting / generation spec; or fcc-vfx-supervision if policy allows |
| Banding after a necessary push | No | land closer upstream; or accept a gentler look (decision) |
| Flicker or pumping in exposure across a clip | Sometimes (deflicker) | grade or fcc-vfx-supervision; review in motion |
| Wrong colour tags, levels out of legal range | Technical | render/export setting; then fcc-technical-qc re-measure |
| "Too dark", "prefer warmer" (taste) | n/a | F5 at most; within the approved look, no change; a new look is reserved |

## Base-asset notes on locked shots
When a note concerns a base asset that appears in locked shots (a wall stain, a window frame colour), first list the
affected locked shots and the cost of each route, then offer: fix now (grade or regenerate), fix in the grade at
finishing, or apply from the next scene on `[P1:EXP OS-11; BM-28]`. Choosing between them inside the approved look
and budget is delegated; a regeneration beyond budget or a canon change is reserved. Colour values in canon follow the
newest dated binding ruling: a window-frame colour was ruled white, then yellow everywhere, then "too yellow" — muted
aged cream-ochre — within two days; the last ruling is current `[P1:EXP EXP-01-12, X-07]` (R-A1).

## Project policy on local corrections
Some productions forbid masks and compositing; in one, clips were only trimmed, reframed and graded `[P1:15 §8]`.
Whether shape windows and qualifiers count as forbidden "masks" is a project policy question: read the policy; if it
is silent and the correction needs a local secondary, ask once and record the answer as a project rule. Never treat
another project's policy as a craft rule.

## Revalidation
After a grade change: re-run the same comparison (hero vs matched, side by side and in sequence), the flicker check
for local fixes, and technical QC lines that the change can affect (levels, gamut, tags) — fcc-technical-qc. A grade
change invalidates nothing upstream; it does invalidate deliverable QC already passed.

## Recording
Each routing decision: `{unit, symptom, measurement or observation, grade attempt and result, route, reason}` in
production state (`decisions_applied` when delegated; `open_corrections` while in progress). Tag rejected paid
attempts caused by colour with the waste class "planning defect" or "model limitation", never "stochastic"
(fcc-production-economics).
