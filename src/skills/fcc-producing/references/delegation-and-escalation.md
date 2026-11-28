# Delegation requests and escalation

**Contents:** 1 Who may do what · 2 What a delegation request contains · 3 Sizing budget and retry limit · 4 Drafting
with the runtime · 5 Budget increase and scope extension · 6 Escalation packets · 7 Checks

## 1. Who may do what
| Act | Agent | Owner |
|---|---|---|
| Propose scope, budget, limits (`delegation-request.md`) | yes | reviews |
| Write a draft record with `python3 -I .fcc/runtime/fcc.py owner draft-delegation` | yes (a draft is a proposal, no authority) | — |
| Sign (`python3 -I .fcc/runtime/fcc.py owner sign`, interactive terminal + passphrase) | **never** | yes |
| Extend, alter, re-date or re-scope a signed delegation | **never** | by signing a new record / revocation |
| Record owner words on the owner's behalf | **never** | — |
| Decide inside a valid delegation, record in `decisions_applied` | yes | — |
The runtime refuses signing without the owner's terminal and key, and gates verify signatures (G-AUTH); the discipline
here is never to *try* — not to draft "extensions" that look like the old record, not to ask a reviewer to stand in for
the owner, not to treat an earlier chat message as a delegation (R-A4, fcc-authority).

## 2. What a delegation request contains (`assets/templates/delegation-request.md`)
- **Scope**: units (patterns), what "done" means for them (e.g. "accepted cut of SC-12").
- **Creative constraints**: the approved documents and versions it works inside (screenplay hash, director package,
  canon version).
- **Permitted operations**: capability names (`generation.video.submit`, …), never commands or providers.
- **Budget with basis**: limit, unit, basis rung (measured / slice / analogue / UNKNOWN), n, date, low/expected/high,
  contingency.
- **Retry limit** per unit and operation, with the reason (e.g. measured 2.5 attempts per accepted shot → limit 3).
- **Lock mode**: `owner` (every frame approved by the owner) or `delegated` (agent locks reviewed inputs); recommend
  `owner` for a new location/shot class, `delegated` after a slice.
- **Require review**: whether an independent review PASS is required before paid calls (G-REVIEW).
- **Expiry** in days and **completion conditions**; **revocation**: owner signs a revocation or the expiry passes.
- **Reserved decisions**: the fcc-authority list (it can be extended, never shortened) plus project additions.
- **What the agent will do autonomously** and **when it will stop** (stop conditions of fcc-correction-loop).
- The owner's question, short, with the pictures that justify the scope (slice results, animatic).

## 3. Sizing budget and retry limit
- Budget = estimate(expected) + contingency, from the basis ladder (budgeting reference §3). If the basis is UNKNOWN,
  request a slice delegation first (small cap, few units), not a segment.
- Retry limit: start 2–3 paid attempts per unit and operation (foundation default); raise only with measured evidence
  that a class needs more *and* that its failures are stochastic. A ceiling exists so planning defects come back
  upstream instead of being bought down with credits `[P1:15 RM-M3, RQ-13]`. The reference production used "max 2 retries then ask" — an
  owner's budget tolerance, a parameter, not a rule `[P1:15 §8]`.

## 4. Drafting with the runtime
```
python3 -I .fcc/runtime/fcc.py owner draft-delegation \
  --units "SC-12/*" --operations generation.image.submit generation.video.submit generation.audio.voice \
  --budget 900 credits generation.image.submit generation.video.submit \
  --budget 20000 voice_chars generation.audio.voice --retry-limit 3 --reference-lock owner --days 14 \
  --constraint "screenplay v4 sha256 …; director package DP-12 v2" --reserved "change of time of day" \
  --completion "SC-12 cut accepted by the owner" --statement "Whole scene; basis: the vertical slice SL-03"
```
The command writes `.fcc/drafts/DLG-….json` and prints the signing command. One delegation per segment: one
`--budget LIMIT UNIT [OPERATION …]` per resource (both gates read `budgets`); each bound operation must resolve to
exactly one budget through its binding's `cost.resource`, or the draft is refused. The statement the owner signs is
generated from the fields, so it cannot disagree with them (a signed record once said "max 2 retries" in its words and
5 in its field); free text that restates a budget, retry, unit or expiry number is refused. The retry limit is one
number per unit and operation; a per-capability cap goes into the owner-approved bindings
(`capabilities.<name>.retry_limit`), and both gates use the lower of the two. Tell the owner the draft path, summarise it
in one screen, and stop: the owner signs it in their own terminal. Re-check with `python3 -I .fcc/runtime/fcc.py records` that it is VALID before
relying on it. If the owner wants changes, write a new draft; never modify a signed file.

## 5. Budget increase and scope extension
When EFC exceeds the delegated limit, or a unit outside the scope is needed: stop the affected queue (continue unaffected
units), and send a request with the variance, its cause by waste class and origin, what was already tried, and options
(reduce scope, change method, increase budget by X with basis). A budget increase is always reserved; the request quotes
the numbers from the cost report, not estimates from memory. The owner's answer is recorded verbatim by the owner (the reference production
recorded the approved budget statement with the question it answered `[P1:15 RM-PR7 evidence]`).

## 6. Escalation packets (`assets/templates/escalation-packet.md`)
Use the fcc-correction-loop packet; the producing additions are the money lines: credits spent on the problem so far,
cost and risk per option, effect on EFC and schedule. Escalate only on a stop condition (budget, retry limit, missing
capability, reserved decision, no improvement path); a failed check alone is a correction, not a question
(PHASE3 §13). Record the packet in `open_questions` and continue unaffected work.

## 7. Checks
- `PRD-J6` (D): the request has every field of §2, a basis for budget and retry limit, the reserved list at least the
  foundation list, an expiry and completion condition; no owner record was written or edited.
