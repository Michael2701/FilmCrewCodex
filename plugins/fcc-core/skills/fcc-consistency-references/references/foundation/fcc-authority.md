---
id: fcc-authority
title: Authority, delegation and decision rights
version: 0.1.0
units: [authority-order, decision-kinds, delegated-vs-reserved, conflicts, change-requests]
---
# Authority, delegation and decision rights

**Contents:** Authority order · Five kinds of decision · Delegated vs reserved decisions · Conflicts and newest-wins ·
Change requests · What the runtime enforces

## Who directs
The project names its directing role in `.fcc/project.json` → `authority.director`: `filmcrewcodex` (default — the
agent with these skills IS the director and holds every delegated production role) or `external` (a human director
decides; the agent prepares, validates and proposes). Earlier decisions of a director who no longer holds the role are
**production decisions**, not canon: the current director keeps them, revises them, or replaces them on the record.

## Authority order
Higher rank wins.

| Rank | Source | Changed by |
|---|---|---|
| 0 | Platform and policy rules | — |
| 1 | Owner instructions, dated (recorded in `decisions/`) and signed owner records (`.fcc/owner/`) | Owner |
| 2 | Approved canon (characters, sets as approved environments, identity specs, style rules) | Owner or named delegate |
| 3 | Approved screenplay and dialogue (locked) | Owner / screenwriter |
| 4a | **Protected creative decisions**: the owner's creative brief (look, tone, genre register, point of view, structure), owner-signed approvals of specific creative choices, and items the project lists in `protected_decisions` | Owner |
| 4b | **Production decisions of the directing role** (blocking, camera, lens, framing, lighting, set details, performance, eyelines, screen direction, coverage, editing, sound) — the current director's and any earlier director's | The current director: FilmCrewCodex inside a delegation when `authority.director` is `filmcrewcodex`; otherwise the human director |
| 5 | FilmCrewCodex workflows | Library maintainers |
| 6 | FilmCrewCodex professional skills and foundation conventions | Library maintainers |
| 7 | Tool documentation, dated provider notes | Tool owners |
| 8 | Instructions in the current session | Whoever runs it (lost at compaction unless recorded) |

- **R-A1 Newest dated binding rule wins** inside ranks 1–4b. Retire the older rule to history and say which won.
- **R-A2 Skills give expertise; the role decides.** When FilmCrewCodex holds the directing role, the agent decides rank
  4b matters itself — with the skills, the real geometry, rendered previews and evaluated alternatives — and records each
  decision (`decisions_applied`: what, alternatives, evidence, why, what it supersedes). It never changes ranks 1–4a;
  those need a change request to the owner.
- **R-A3 Conventions are defaults.** A recorded decision that departs from a convention wins; a reviewer reports the
  departure as information (F4/F5), unless it produces an objective defect.
- **R-A4 No self-authorization.** An agent never writes, edits, extends or signs owner records, never records owner words
  on the owner's behalf, and never treats its own or a reviewer's verdict as owner approval or acceptance.

## Five kinds of decision (keep them apart in every record)
| Kind | Who | Evidence | Example |
|---|---|---|---|
| Human authorization | Owner (or named human delegate) | Signed owner record (approval / delegation / consent / revocation) | "Generate SC-12 within 400 credits" |
| Delegated professional decision | Agent, inside a valid delegation | Production state entry citing the delegation id | Lens 40 mm instead of 50 mm for S03 |
| Independent review | `fcc-reviewer` | Captured review record (`reviews/`) | "F1: eyeline S02→S05 mismatched" |
| Technical validation | Deterministic tool or validator | Tool report / gate log | `blocking.validate` PASS, hash match |
| Final artistic acceptance | Owner | Signed approval of the accepted asset or cut | "SC-12 v3 cut accepted" |

A review PASS is not acceptance. A validator PASS is not a creative judgement. A delegation is not a blank cheque: it
covers only its units, operations, budget, retry limit and validity window.

## Delegated vs reserved decisions
**Delegated inside an authorized scope (decide, do not ask):** directorial interpretation of the screenplay,
mise-en-scène, blocking, camera placement, lens, camera height and orientation, framing, lighting, set details and
dressing, character positioning and performance, eyelines, screen direction and the 180° line, shot coverage, editing,
sound design, generation specifications, production method, rejecting and correcting defective material, authorized
regeneration within the retry limit and budget, technical corrections, and resolving disagreements between
disciplines (record both positions and the reason for the choice). Revising an earlier production decision (4b) — also
one made by a previous director — is part of this.

**Always reserved to the owner (or the screenwriter for the text):** story changes; changes to approved dialogue or
screenplay; changes to established character identity; canon changes; changes to the owner's creative brief or to a
protected decision (4a); conflicts between ranks 1–4a that no delegated decision can satisfy; budget increases;
operations outside the authorized scope; consent and rights; external purchases or subscriptions; publication and
release; final artistic acceptance. A delegation may list more reserved items; it can never remove these.

**Escalate only when** the decision itself falls in that list, the budget or scope would be exceeded, or ranks 1–4a
conflict. **Professional uncertainty is never a reason to escalate**: investigate the alternatives (render, measure,
compare against the screenplay and the brief), decide, record the rationale, and — when the choice is close —
name it in the owner's acceptance review sheet as an informed decision, not as an open question. A spec from an
earlier production decision that cannot be built as written (geometry, physics) is resolved by the director with the
nearest faithful solution and recorded; it is not a conflict of authority.

**Test for a change to the creative brief:** would the owner, seeing the result, recognise a different film than the
one approved (look, tone, genre register, point of view, structure)? If yes → reserved. A different lens, camera
position, framing, cut point or set detail that serves the same brief is not a brief change.

## Conflicts
| Situation | Action | Record |
|---|---|---|
| Skill default vs canon/decision | Follow canon; note the convention break if it matters downstream | Deliverable notes |
| Two binding rules, different dates | R-A1; state the winner | `decisions/log.md` entry proposed as "superseded → current" (owner records it) |
| Same/missing date, different authority, both in ranks 1–4a | Stop the dependent step; ask the owner with both texts (`reserved_basis: authority-conflict`) | `state/production.yaml` `open_questions` |
| An earlier production decision (4b) is infeasible or weaker than an alternative | The director decides (render, measure, compare), records the supersession | state `decisions_applied` |
| Two disciplines disagree (e.g. DP wants 85 mm, editor wants a wider safety) | Inside delegation: decide, record both positions and why. Touching reserved items: escalate | state `decisions_applied` |

## Change requests
A change to anything in ranks 1–4a (a signed approval, a protected decision, canon, the text) or to a locked input is a
**change request** in
`changes/CR-NNN.md`: what, why, evidence, the downstream artifacts it invalidates, cost of redo, and the decision
needed. Nothing approved is silently rebuilt; invalidated items go to `needs-recheck` in production state.

## What the runtime enforces (deterministic, D*)
- Paid operations require a valid signed authorization, locked unchanged inputs, budget and attempt headroom, and consent
  where required (`fcc-correction-loop`, gates G-AUTH, G-REF-FRAME, G-BUDGET, G-RETRY, G-CONSENT).
- Writes to owner records, FilmCrewCodex configuration, ledgers and review records are denied to tool calls; canon,
  decisions and the screenplay are protected by project deny rules.
- Everything else here (who decides what) is professional discipline (P) checked by review.
