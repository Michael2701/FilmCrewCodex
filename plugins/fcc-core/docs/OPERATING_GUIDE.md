# Production operating guide

How the owner and the agent work together once a project is initialised (`docs/INSTALL.md`).

## 1. Roles

| Who | Provides / does |
|---|---|
| **Owner** | Creative direction, the approved screenplay (or its author), canon, budget, signed authority (delegations, approvals, consent, revocations), final artistic acceptance, release decisions |
| **Screenwriter** | Approved story, screenplay and dialogue (locked) |
| **Claude + FilmCrewCodex** | Directs and produces inside the delegation: interprets the screenplay, plans, stages, frames, prepares references, validates, corrects, runs authorized operations, evaluates, repairs, assembles, records |
| **fcc-reviewer** | Independent verification of artifacts (never acceptance) |
| **Instruments** (OpenMontage, project CLIs) | Execution and their own guards |

The owner is not a messenger between departments: the agent composes the disciplines itself (CLAUDE.md phase table,
workflows) and escalates only reserved decisions or stop conditions.

## 2. Authorizing a production scope once

1. Ask the agent: "Draft a delegation for scene SC-12" (or `/fcc-wf-produce-scene SC-12`). It prepares
   `.fcc/drafts/DLG-….json` with units, operations, budget (with its basis), retry limit, lock mode, expiry, reserved
   decisions and completion conditions (`fcc-producing` template `delegation-request.md`).
2. Review the draft; edit it if needed; sign it in your terminal: `python3 -I .fcc/runtime/fcc.py owner sign <draft>`.
3. Choose the lock mode deliberately:
   - `reference_lock: owner` — you approve every reference frame (signed approvals; the agent prepares drafts).
   - `reference_lock: delegated` — the agent locks inputs itself after validation (and independent review if you set
     `require_review`); the gate still binds every spend to the exact locked files.
4. Revoke at any time: `fcc owner draft-revocation --revokes DLG-… --statement "…"` then `owner sign`.

What a delegation can never cover (always yours): story, screenplay/dialogue, character identity, canon, major
artistic direction, budget increases, scope extensions, consent/rights, purchases, publication.

## 3. What the agent does on its own (inside the delegation)

Shot composition, camera placement, lens, height, orientation, blocking refinement, character positioning, eyelines,
environment details, lighting, performance instructions, generation specs, production method, rejecting and correcting
defective material, authorized regeneration within the retry limit, edit adjustments, sound design, resolving ordinary
professional disagreements. Each decision is recorded in `state/production.yaml` (`decisions_applied`) with its reason.

## 4. The correction loop

A failed check is work: diagnose the origin (screenplay interpretation … technical execution), correct the earliest
defective artifact, revalidate, continue. The agent stops and escalates only when: the budget would be exceeded, the
retry limit is reached, the capability cannot satisfy the requirement, a reserved decision is needed, or two different
corrections did not move the defect. An escalation lists the problem, evidence, attempts and the exact decision
needed (`foundation/fcc-correction-loop.md`).

## 5. Gates (deterministic)

Every paid call, through the bound entry point only, must pass: valid signed authority (G-AUTH), locked unchanged
inputs (G-REF-FRAME), budget headroom (G-BUDGET), attempt headroom (G-RETRY), consent for every declared identity
(G-CONSENT), and a captured independent review PASS when required (G-REVIEW). A denial names the stage to return to.
`fcc check <capability> <unit> --estimate N` evaluates without reserving.

## 5a. Two production modes

| | Supervised | Delegated autonomous |
|---|---|---|
| Owner checkpoints | frame approvals (`reference_lock: owner`), optional review of each stage | none inside the delegation; reserved decisions only |
| Locks | signed owner approvals of the exact frames | agent locks after validation (+ independent review when `require_review`) |
| Minimum enforcement | hook + OpenMontage in-process control | OpenMontage **broker** + machine policy + no agent-readable credentials (`fcc doctor` 0 BLOCKER) |
| Typical delegation | short, one scene, small budget | one scene or segment, budget from the measured vertical slice |

Both use the same workflows; the delegation's fields select the behaviour. The agent never upgrades the mode itself.

## 5b. Where paid work is decided (OpenMontage)

OpenMontage production control re-checks every paid call at execution, whatever route started it (project CLI,
`bin/om <tool>`, a script): owner authority (newest covering signed delegation; revocations permanent), the owner-
approved configuration bytes, the unit, locks by content hash of every consumed file, review, consent, retry limit,
and the signed budget per resource. Refusals come back as structured JSON (`production_control.gate`, `reasons`); the
agent routes them like any gate denial. Spend, open and unknown operations: `bin/om-control status --json` (also in
the session digest). An operation whose submission status is unknown is never retried: `bin/om-control reconcile
<op>` marks it charged; only your signed `reconciliation` approval releases budget.

## 6. Daily commands

| Command | Use |
|---|---|
| `fcc state digest` | What the agent will see at session start |
| `fcc records` | Which owner records are valid, revoked, invalid |
| `fcc ledger` | Hook-side reservations (hook-only projects; with instrument-enforced bindings use `bin/om-control status`) |
| `fcc review verify` | Review records unchanged since capture |
| `fcc capabilities` | Bound / missing instruments |
| `fcc doctor` | Readiness: BLOCKERs vs recommendations, incl. OpenMontage's own checks |
| `bin/om-control status --json` | Authoritative spend, open operations, remembered/revoked records (OpenMontage) |
| `python -m lib.asset_registry verify REGISTRY --season N` | Approved/locked assets whose bytes changed (STALE) |
| `fcc jev status` · `fcc jev report` | Jev modes, allowlist, caps and usage · calls, cost, cache hits, filtered output ([JEV.md](JEV.md)) |
| `fcc jev precheck --packet ID` | Cheap screening of a review packet before the professional reviewer (never a pass) |
| `fcc jev inspect --media F --spec-json S` · `fcc jev faces --media F --t S --ref NAME=REF` | Frame/clip checks; face pairs for an identity review |
(`fcc` = `python3 -I .fcc/runtime/fcc.py` from the project root.)

## 7. Recovery after restart, resume or compaction

The SessionStart hook prints a digest of the production state (per segment when `roles.state` has `*`), the valid
delegation, the instrument's authoritative spend and any OPEN (reserved/unknown) paid operations, open corrections,
open questions and recent gate denials. The agent re-reads state before acting and checks the
instrument's ledger before any paid call, so completed paid work is not repeated. Conversation memory is never the
source of truth.

## 8. Reviewing the agent's work

Read `reviews/` (independent reviews), `changes/` (change requests), `state/gates.jsonl` (every gated decision) and
the retrospectives. Final acceptance of shots and cuts is yours: sign an approval of the accepted asset if you want
the acceptance recorded machine-checkably.

## 8a. Token economy (E36)
A session costs about *model calls × context per call*. Keep both small: run a scene as a chain of short stage runs
(each starts from the state files and ends with a handoff of at most 40 lines); the main session never reads a
full-size image (denied by the gate; subagents look at downscaled copies and answer in text); the SessionStart digest
carries the project map as a summary plus the path; allowed gate calls add one line. Settings: `token_economy` in
`.fcc/project.json` (`main_image_read`, `image_max_side`, `map_summary_chars`, `downscale_hint`).

## 9. What FilmCrewCodex does not guarantee

Skill selection, quality of professional judgement and adherence to text rules are probabilistic. The hook layer
holds only while hooks run; the OpenMontage layer holds for every call through OpenMontage code, and against a hostile
agent only with the broker, the machine policy and no agent-readable credentials.
See `docs/KNOWN_LIMITATIONS.md`. Real production effectiveness must be demonstrated on real scenes.
