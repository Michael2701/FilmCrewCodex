# Known limitations

Severity: **H** high (can cause spend, authority or quality failure in production), **M** medium, **L** low.
Audit reports: `docs/implementation/audit/`; resolution status: `docs/implementation/AUDIT_RESOLUTION.md`.

## Authority and gates (deterministic layer)

| # | Sev | Limitation | Impact | Evidence | Required resolution |
|---|---|---|---|---|---|
| L-01 | M | Hooks are D\*: skipped under `--bare`, `--safe-mode`, `disableAllHooks`, before workspace trust | **Mitigated (Phase 4):** OpenMontage production control enforces paid calls independently of hooks | OM `test_authorization.py` | — |
| L-02 | M | Script-internal calls and renamed copies are invisible to the hook | **Mitigated (Phase 4):** every route through OpenMontage code passes `BaseTool.execute` control; direct provider calls by agent-written code are stopped only by the credential boundary (L-P4-02) | OM `test_python_subprocess_route_is_controlled` | broker install |
| L-03 | M | (Phase 3 wording) An agent running as the owner's OS user can delete owner records (tool writes are denied, but an unguarded script could): deleting a *revocation* revives the revoked delegation, deleting a newer narrower delegation or approval revives an older broader one, deleting the config approval leaves config unverified (paid calls then deny) | Authority can be widened by deletion until expiry | ADR-0004, audit A-19 | **Phase 4:** the instrument remembers every valid record (revocation/supersession permanent, newest covering record decides, no fallback); protected in broker mode, tamper-evident in-process |
| L-04 | M | Strict trust anchor needs a root-owned file (one `sudo install`); in `user` policy (fixtures) the anchor is agent-writable | Fixture mode is not tamper-proof | `tests/runtime/test_approval_integrity.py::test_strict_anchor_rejects_user_writable_trust_anchor` | Use strict in production (default) |
| L-05 | M | Owner key security depends on a strong passphrase and on never loading the key into ssh-agent | Agent could sign via a loaded agent | ADR-0004 | Operating rule in INSTALL §3 |
| L-06 | L | (hook-only projects) The hook's budget is its own reservations of binding estimates; with `instrument_enforced` bindings the instrument's store is the authoritative budget and the hook keeps no reservations | — | ADR-0010, ADR-0023 | Use instrument-enforced bindings |
| L-07 | L | (hook-only projects) The hook ledger's hash chain has no secret key; a script can rewrite it. With an instrument the OpenMontage control store is authoritative (protected only in broker mode) | Freed hook budget | audit A-06 | Instrument-enforced bindings + broker |
| L-08 | L | Bash protected-write detection is heuristic (redirects, common write commands, inline code mentioning a protected path) | A determined script can still write canon | ADR-0009 | Permission deny rules + sandbox; canon is git-tracked |
| L-09 | L | `consent` relies on the lock/approval declaring identities; an omitted identity is caught only by review | Consent check skipped for undeclared likeness | gate G-CONSENT | Reviewer identity dimension; OM-side provenance |

| L-32 | L | Locked-input hashes are checked when the call is made; a background process could swap a file between the check and the tool's read (TOCTOU) | Unlocked input used | audit A-18 | Instrument-side hash check (OM-1/OM-3) |
| L-33 | L | The gate denies some legitimate commands by design (dynamic program names, code piped into shells, `python -c` mentioning a gated tool) | Agent must rewrite the command literally | ADR-0016 | — |
| L-34 | H | Hosted MCP providers: (a) an MCP tool that is neither bound nor forbidden passes the hook with no check (allow-by-default); (b) `evaluate_operation` and `owner.draft_delegation` read the capability-level `cost` and `instrument_enforced`, never the matched entry's, so an MCP entry added to an instrument-enforced capability books the wrong resource and skips the hook budget and retry; (c) units and estimates come from top-level input keys only, so a nested `params.duration`/`count`/`model` cannot be checked and only `cost.fixed` works | A new provider's paid tools are ungated until a project binds or forbids each; a mis-bound tool spends with no budget check | `tests/runtime/test_mcp_hosted_binding.py` (a pinned, (b) strict xfail); first seen binding a hosted video model, 2026-11-29 | **Proposed FCC change:** (1) `mcp_policy: allowlist` in bindings (default for new projects): any `mcp__*` tool that is not bound, not forbidden and not listed in `free_mcp_tools` is denied; (2) the gate and the delegation draft use the matched entry's `cost`, `retry_limit` and `instrument_enforced` when the entry carries them; (3) dotted keys (`{params.duration}`, `cost.per: params.duration`) and an optional `match: {params.model: [...], params.count: [1]}` deny on mismatch. Until then: one capability per hosted tool, `cost.fixed`, `instrument_enforced: false`, and a negative-lookahead `forbidden_mcp_tools` pattern with `(?s)`/`\Z` plus a catch-all for other server prefixes |

## Reviewer independence

| # | Sev | Limitation | Evidence |
|---|---|---|---|
| L-10 | M | Blindness covers files and the delegation message; rationale written *into the artifact itself* (comments, "why" fields) reaches the reviewer | ADR-0008 |
| L-11 | M | The reviewer reads the project CLAUDE.md (harness behaviour) — keep rationale out of it | Phase 2 `11` §1 |
| L-13 | M | Reviewer confinement and capture rely on the hook payload's `agent_type` and on `SubagentStop`; verified live once (M9, plugin agent `fcc-core:fcc-reviewer`), not across Claude Code versions | evals M9 |
| L-12 | L | Review capture depends on the SubagentStop hook (non-blocking event); a failed capture leaves no record (the workflow re-runs the reviewer) | `runtime/fcclib/review.py` |

## Knowledge and judgement (probabilistic layer)

| # | Sev | Limitation |
|---|---|---|
| L-20 | H | Skill selection, adherence to authority text and quality of professional judgement are probabilistic; FCC makes failures cheaper and visible, not impossible |
| L-21 | M | Craft evidence is thin in places (no inspected textbooks for directing, editing, VFX, music, screenwriting; see each skill's `sources.md` gaps). Claims are labelled `[PK]` where unverified |
| L-22 | M | No validated metric exists for acting quality or cross-shot spatial consistency in generated video; final acceptance stays human |
| L-23 | M | Model evaluations were few (owner cap ≈ 20 runs) and are indicative, not statistical (`evals/REGISTRY.md`) |
| L-24 | M | Implementation completeness ≠ production effectiveness: nothing here proves FCC produces good cinema; that needs real scenes |

## Integration

| # | Sev | Limitation |
|---|---|---|
| L-30 | L | (Phase 3) OM-1…OM-7, R-1, R-2 — implemented or decided in Phase 4 (INTEGRATION §6); OpenMontage changes are on the production-control branch and the production changes are a patch series, both awaiting the owner's merge |
| L-31 | L | The reference production binding costs calibrated from the first segment's ledger (Phase 4); paid entries exercised only with the fake Kling CLI |

## Phase 4 (OpenMontage integration)

| # | Sev | Limitation | Required resolution |
|---|---|---|---|
| L-P4-01 | H | **In-process mode is not a security boundary against a hostile agent:** code running as the same OS user can delete `.fcc/` entirely (call becomes standalone), delete/recreate the control store (accounting resets; store identity changes, so it is detectable only), or edit OpenMontage itself. | Root machine policy (`/etc/openmontage/production-control.json`) makes unattributed paid calls fail; broker mode keeps the store and credentials out of reach |
| L-P4-02 | H | **Credential boundary not installed:** `~/.kling/.credentials` and `OpenMontage/.env` provider keys are readable by the agent's account, so agent-written code could call providers directly. The broker install (root) was written and tested in same-user mode only; the OS separation itself is unverified in this phase. | Owner runs `install_broker.sh`, removes credentials from their account; `doctor` must show no BLOCKER |
| L-P4-03 | H | **Passwordless sudo** for the agent's account on this machine (`sudo -n true` = 0): any OS protection can be undone. | Owner removes NOPASSWD / cached sudo for the account that runs the agent |
| L-P4-04 | M | Review records (G-REVIEW) are produced inside the agent's session and are integrity-chained, not signed: a script can forge a PASS. G-REVIEW is a process control, not an authority control. | A future reviewer service under another principal, or owner countersignature for high-stakes units |
| L-P4-05 | M | Real providers were never called: Kling via a fake CLI (`file://` results), ElevenLabs via unit tests. Actual-cost reporting: Kling `creditsConsumed` (verified format), ElevenLabs `character-cost` header (unverified; otherwise the estimate is charged). | First real vertical slice under a short-lived owner delegation |
| L-P4-06 | M | Module-level provider helpers (`tools/_kling/client.py`, `atlas_client.submit`, `video/_shared.generate_heygen_video`, …) are callable without `execute`; only the credential boundary covers them. Free-API tools (stock search) are declared free; `image_gen` (local or API) is treated as paid always. | Broker; classification test keeps every API tool classified |
| L-P4-07 | L | In-process mode hashes inputs just before execution (TOCTOU window until the provider upload); broker mode stages copies (no window). | Broker |
| L-P4-08 | L | Broker outbox (generated media) is readable by local users. | Single-user workstation assumption; group-restricted outbox if needed |
| L-P4-10 | L | Analytics records from production control go to the project's own series (active series = project root, or `analytics.ops_log`); otherwise none. | — |
| L-P4-11 | M | The live validation was one bounded scene with a seeded defect and a fake provider (N = 1); it shows the tools are driven and the gates hold, not that films get better or cheaper. | Real production evidence |
| L-P4-12 | L | Per-unit retry limits rely on the unit the caller declares; under `reference_lock: delegated` an agent could relabel work to another in-scope unit to get fresh attempts (each relabelled unit still needs its own lock, and the budget caps total spend) | Narrow delegation scopes; owner lock mode for critical units |
| L-P4-13 | M | In the live run the agent worked directly from bindings and only `fcc-wf-review` was invoked as a skill; stage workflows (scene-prep, previs, references) were not loaded as skills, so their checklists applied only through the agent's own judgement (routing weakness, as in Phase 3) | More runs; consider having `fcc-wf-produce-scene` require explicit stage-skill invocation |
| L-P4-15 | M | FilmCrewCodex's professional records (defects, origins, corrections, review findings, owner interventions) stay in the per-segment state files and `reviews/`; only paid operations reach OpenMontage analytics. "Defects caught before paid generation" and "preventable waste" can therefore be counted from FCC files but not yet compared inside the analytics database with the historical data of the reference production | A small exporter from FCC state/reviews into the analytics decision/knowledge tables (planned; not built) |
| L-P4-16 | M | Free capabilities have prose `run` contracts; outputs are JSON from the project tools but without published schemas (the probe now labels units/axes and canon overrides) | Output schema ids on free bindings |
| L-P4-17 | M | The FCC working layer overrides director canon for the values it sets; the project's `probe` reports `overrides_canon`, but no gate refuses paid work on units with canon overrides unless the review catches it | Gate rule: paid units with non-empty `overrides_canon` need an owner/director approval listing the override |
| L-P4-20 | M | Owner lock mode takes the newest owner approval of a unit whatever its kind: while the newest approval of 006.2 is the start-frame *inputs* approval (plate + references), a clip made directly from the approved plate passes both gates. `the project CLI: kling-clips` uses only registry-approved start frames and the delegation states the rule, so the gap needs a deliberate deviation | Lock kinds per operation (video needs `reference_frame`) in the FCC gate and OpenMontage guard, with blind review, before delegated production |
| L-P4-21 | H (delegated mode) | Membership in the `docker` group is root-equivalent; `fcc doctor` checks passwordless sudo but not docker/lxd group membership, so 0 BLOCKER would not mean an OS boundary on this machine | doctor check; rootless Docker or leaving the group before delegated production (`PRODUCTION_VALIDATION_006_2.md` §4) |
| L-P4-22 | M | The broker's machine policy is machine-wide: on a machine with `/etc/openmontage/production-control.json` every paid OpenMontage tool outside a controlled project is refused, and OpenMontage's own test suite reads the real policy (simulated: 437 failures vs 1) | Tests patch `MACHINE_POLICY`; owner decides machine-wide vs per-project control before installing the broker |
| L-AN-02 | M | Workflow completion and stage durations are not emitted (only invocations); routing windows end at the next workflow invocation. Required-skill coverage counts skills loaded earlier in the session as covered | Stage-boundary events when a workflow defines machine-readable stages |
| L-AN-03 | M | Defect deduplication is conservative (rule + first title words): two reviewers wording one item differently stay two defects; author-found defects carry the first-observation time, not the detection time | Defect ids in review findings and corrections |
| L-AN-04 | L | Token attribution per skill uses Claude Code's `attributionSkill` (the skill active at the message); several skills share one context, so it is an attribution, not exclusive use; API-equivalent cost needs Anthropic pricing rows | — |
| L-AN-05 | M | A routing window is complete only when a later workflow closes it or the session has been idle for an hour (no SessionEnd event); a session resumed after a longer pause reopens nothing already counted | SessionEnd telemetry |
| L-AN-06 | M | The FCC state validator is not run when production state is written: the E2E run left two correction origins outside the taxonomy and a correction without a `correction` field; analytics flags them as data-quality issues | Validate state in the hook on writes to state files |

## Jev decision provider (0.9.0)

| # | Sev | Limitation | Next step |
|---|---|---|---|
| L-JEV-01 | M | TypeSafe labels its image mode "Dreamer-ready" (not production-ready); visual answers are signals, and identity on face pairs is tested only on synthetic images | Shadow-mode comparison with reviewer verdicts on real frames (owner allows `production_images`) |
| L-JEV-02 | L | Measured context saving on a reference production is about 2% of Bash output (its logs were already short); savings elsewhere are unmeasured | Measure in shadow mode per project |
| L-JEV-03 | L | Image tokens are billed once per question; an image request carries at most 6 questions (64k-token context); token prices and limits are as documented on 2026-12-01 | Re-check docs.typesafe.ai on model updates |
| L-JEV-04 | L | Routing advice depends on skill descriptions; the first live test gave the right top skill below the 0.8 confidence threshold, so it was not shown | Tune thresholds from shadow-mode logs |
| L-JEV-05 | L | The production-control instrument counts every Jev call as one paid attempt on the Jev unit, so the delegation's retry limit must equal `max_requests` | Per-call units in the instrument |
