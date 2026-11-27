# The capability card (T4)

**Contents:** What a card is · Fields · Verdict vocabulary · Writing a limitation · Expiry and re-qualification ·
Supersession and retraction · How cards are consumed · Where cards live

## What a card is
A dated, scoped record of what one model (provider + model + version, as the project names them) did on this
project's fixtures. It is tier **T4** (fcc-production-records): project data, volatile, never promoted into a craft
rule `[AR; 06 §6]`. It is not canon and not an approval. Model-specific observations live only here, never in skills
or foundation.

## Fields (schema `capability_card`)
| Field | Content |
|---|---|
| `card_id`, `project_id`, `status` | `CC-<slug>-<YYYYMMDD>`; `current / superseded / expired / retracted` |
| `provider`, `model`, `model_version` | opaque strings supplied by the project's binding; version as reported (`unreported` allowed and itself a risk) |
| `capability`, `operations` | FilmCrewCodex capability name (`generation.video.submit`) and the operation ids tested (`video.from-key`) |
| `as_of`, `expires`, `trigger` | test date; expiry (default ≤ 90 days `[HY]`); why this qualification ran |
| `authorization`, `budget` | delegation id; cap, unit, estimated, actual spent |
| `fixtures` | id, role, path, sha256 |
| `tests[]` | `id, class (D/M/J), capability, setup, n, passes, result, evidence[], cost, scored_by, confidence, notes` |
| `verdicts[]` | per capability: `verdict`, `scope`, `tests[]` |
| `limitations[]` | `id, observation, scope, evidence[], confidence, expires, requalify_trigger, workaround?` |
| `requalify_triggers[]` | conditions that invalidate the card |
| `observed_costs[]` | rate, per, unit, date (volatile) |
| `supersedes` | previous card id or null |

## Verdict vocabulary
| Verdict | Meaning | Shot design may |
|---|---|---|
| `qualified` | all n passed for the stated scope | plan the shot class with the normal retry limit |
| `qualified-with-limits` | passes inside a narrower scope (shot size, people, duration, move) | plan inside the scope; outside it treat as `untested` |
| `not-qualified` | failed with a correct, complete spec | re-cover, split, composite or change operation; do not plan retries |
| `untested` | no valid run | treat as risk: vertical slice or qualify before committing budget |

A verdict never spreads to neighbouring capabilities ("identity holds" does not imply "identity holds at small faces").

## Writing a limitation
- Observation, not imperative: *"As of 2026-11-20, video.from-key at 5 s with three people on marks: a fourth person
  appeared or two merged in 2 of 2 runs (QT-MCS-3P)."*
- Scope fields: operation, people in frame, shot size, duration, camera move, reference roles, other conditions.
- Confidence state and test ids.
- `expires` and `requalify_trigger` (version change, provider notice, new reference method).
- Optional `workaround` describing the *production method* that avoided it (singles instead of a three-shot); if the
  workaround lowers the cinematic bar, it is a creative compromise the owner approves and records — the card only
  points to that decision `[AR; 06 §6 rule 3]`.
- Forbidden on a card: craft rules ("avoid two-shots", "keep the camera static", "full body or out of frame"). The
  director's correction in the evidence case: do not turn a constraint on unintended partial secondary figures into a
  universal full-body framing requirement `[P1:15 RM-PR5]`.

## Expiry and re-qualification
- Default expiry ≤ 90 days `[HY; 06 §6]`; shorter for hosted models known to update silently.
- On expiry the card is `expired`: shot design falls back to method-level guidance and treats capabilities as
  `untested` until a sentinel re-run (`06` §6 rule 5).
- Re-qualification triggers are listed in `running-a-qualification.md`.

## Supersession and retraction
- A new card for the same provider/model/version scope supersedes the old one; set `supersedes` and mark the old card
  `superseded`. The newest dated card wins (R-A1); the old stays as history, never deleted.
- A limitation contradicted by later evidence is retracted on a new card version with the evidence; keep the
  retracted line.
- Two cards with the same date and conflicting verdicts → do not choose; ask the owner (R-A1 escalation case).

## How cards are consumed
- fcc-generation-planning reads the current card at shot design, before budgeting, and records the card id in the
  generation spec `[P1:15 RQ-11]`; for `not-qualified` it re-covers instead of retrying `[P1:15 RM-E4, RM-ED3]`.
- The gate's G3 checkpoint ("provider capability verified for this shot class") points to a current card
  (`research/07` §3.1).
- fcc-review treats a card as information about method risk, never as a reason to accept a defect.

## Where cards live
In the project, as T4 records: the project role `capability_cards` if `.fcc/project.json` defines one, otherwise under
the plans role (e.g. `prep/capability-cards/<card_id>.yaml`). Instruments may hold their own provider notes; the
project card is what FilmCrewCodex skills read.
