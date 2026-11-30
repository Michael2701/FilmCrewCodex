# Changelog

## 0.8.0 — 2026-11-29
Token economy of long production runs (E36): cost ≈ model calls × context re-read per call.
- New `runtime/fcclib/economy.py`, project settings `token_economy` (all optional):
  - the main session's Read of a full-size image (long side > `image_max_side`, default 1280) is denied with the way
    out; subagents (hook input carries `agent_id`; the main thread has none, so `agent_type` is not used) are never
    affected; `main_image_read: "allow"` switches it off;
  - the SessionStart digest carries the project map as a summary (`map_summary_chars`, default 1500) plus the path of
    the full map; `0` restores the whole map;
  - an allowed gate call adds one trimmed line per note (at most 240 characters, six notes) (denials keep their full text).
- Procedures (`fcc-wf-produce-scene`, `fcc-wf-review`, `fcc-wf-shot-generation`, `fcc-wf-references`): who does what
  by model, stage chain with short handoffs, images only through subagents and downscaled, instruments instead of
  ad-hoc scripts, waiting without polling, one review packet per stage.
- Tests: `tests/runtime/test_economy.py`.

## 0.7.1 — 2026-11-28
Fixes from the blind review of the 0.7.0 batch (ADR-0040).
- Review capture: the verdict is the first token after `VERDICT:` / `UNIT-VERDICT: <unit>` (markup stripped).
  `Not PASS`, `does not PASS`, `overall PASS`, `PASS, not FAIL` and the echoed template `PASS|FAIL|UNKNOWN` are
  refused with the expected line instead of read as PASS; bullets, bold, headings and `FAIL? No — PASS` still read.
  Replayed read-only over the 159 production records: identical to the 0.7.0 parse, none refused; against the
  stored records only the 26 parse artefacts (stored UNKNOWN) resolve.
- `review.parse_record(msg, manifest)`: the capture's verdict reading without storing (for replays).
- `owner draft-delegation`: creative numbers in free text ("2 characters", "3 takes") are no longer refused; budget,
  credit, retry, attempt, limit, day/expiry and budget-unit numbers still are.
- Coverage-plan schema: `size` is the intended size, verified against the camera spec later.
- Tests: 13 new (verdict refusals and readable shapes, creative numbers, schema wording).

## 0.7.0 — 2026-11-28
From the second segment's retrospective (ADR-0038, ADR-0039).
- Review capture (ADR-0039):
  - verdict lines are read as reviewers write them: bullets, headings, bold, `FAIL? No — PASS`, and a one-unit batch
    packet without its `## Unit:` section;
  - a record whose verdict still cannot be read is refused, not stored as UNKNOWN, and the reviewer is asked to
    rewrite it once (SubagentStop `decision: block`);
  - replayed over 159 production records: the 26 parse artefacts get their written verdicts and nothing else
    changes.
- Review packets mark owner-approved or already-passed, byte-identical files `unchanged`: the reviewer checks them
  for consistency with the new inputs only. They stay in the hash coverage, so G-REVIEW is unchanged.
- `owner draft-delegation`:
  - one delegation per segment: `--budget LIMIT UNIT [OPERATION ...]` is repeatable and writes `budgets[]`;
    ambiguous or uncovered budgets are refused;
  - the statement is generated from the record's fields; free text that restates a number is refused; `--days` is
    required;
  - the retry limit stays one number, and per-capability caps go into the bindings (`capabilities.<name>.retry_limit`);
    the hook gate now applies them as the lower bound, as the instrument's guard does.
- `fcc init`: the managed CLAUDE.md block names the project's `roles.state`, and a per-scope pattern gets no root
  state stub.
- Scene visual strategy (ADR-0038):
  - fcc-directing scene package §1a, filled before set-ups: POV and eye height, scale arc, shared frame vs singles,
    instruments per beat, exclusions with a capability-card id;
  - repetition needs a reason, as variety does;
  - fcc-wf-scene-prep puts coverage (fcc-editing) before cameras.
- Provider-limit register in fcc-generation-planning: card id, evidence, date, exact scope, what it still allows.
  Review rubric DD-11–DD-14 cover the strategy, cited-limit exclusions, repetition and lost turn-beat instruments.
- fcc-cinematography `shot-design.md` §3 gains cheap substitutes: an object insert, a principal foreground crop, the
  child's eye height, and a move by start and end frames.
- fcc-script-supervision owns the instrument-departure check: scripted vs planned vs executed instrument per beat.
- Shot purpose is defined once (`shot_record.purpose`).
- Smaller alignments:
  - take selection: the director selects, and the owner approves where the project reserves it;
  - the end-image resolution is planned with the method;
  - gaze is worded as a verb plus a world target;
  - fcc-wf-sequence describes the EDL hash check it actually has;
  - a sequence review PASS of the picked windows is required before finish;
  - change-request authority is ranks 1–4a;
  - disputed J/E findings are decided by the director, not escalated.
- 3 new test files (22 tests), 1 new init test; one batch-capture test now expects the refusal.

## 0.6.1 — 2026-11-28
- Review: picked clips are also judged across each cut on the windows the edit uses (rubric-continuity TC-8: an
  action, such as an exit through a door, is never shown twice; found by the owner on an animatic).
- The project map in the session digest may be up to 16000 characters (a production map reached 8907 of 9000).

## 0.6.0 — 2026-11-28
- The animatic with the lines comes before any video, always and unasked (ADR-0037): fcc-wf-produce-scene step
  4a (start frames + takes at their onsets in the project's NLE; candidates on separate tracks; rebuilt after every
  change), fcc-generation-planning gotcha; the project's binding refuses a paid clip the current animatic does not
  hold.

## 0.5.0 — 2026-11-28
- The session-start digest hands every session the production's own map (ADR-0036; `roles.map`, default
  `state/project_map.md`): written by the production's tool from its real records, shown with its age; no session
  rediscovers the project. 3 tests.

## 0.4.1 — 2026-11-28
- Batch review packets: a file shared by several units (the same portrait for two frames) now counts for each
  unit; before, only the last unit's review covered it (T35, found in production). 1 test.

## 0.4.0 — 2026-11-28
- Pay only after a free check (ADR-0035, owner: cost and speed):
  - `fcc attempt` records each paid attempt's outcome;
  - gate G-REPEAT: after two rejects of one failure class, an inputs review must ADDRESS that class before another
    paid call;
  - review packets carry the attempt history;
  - new rubric `rubric-inputs-consistency`: every claim of the text checked against the images;
  - batch review packets (`--unit-artifact`, one verdict per unit);
  - the reviewer runs on a lighter model (`model: sonnet`).

## 0.3.0 — 2026-11-28
- Focus band for generated frames (ADR-0032, owner 2026-11-28 "the harness knows nothing about depth of field"):
  `camera_check` reports UNKNOWN for a camera spec without `focus`, notes the background's F8 blur grade
  (`focus.background_m`), and gives F1 when that background is described sharp. fcc-cinematography (lens reference §2
  plus a failure-table row), fcc-generation-planning (gotcha), fcc-wf-shot-generation (focus step plus a failure
  route) and fcc-review (Focus decision) write and judge frames by it. Fixtures state their focus; 2 new tests.
- Asymmetric interior composition (ADR-0033, owner 2026-11-28): optional blocking `environment.rooms`;
  `camera_check` gives F1 for a square-on or centred camera unless `composition.symmetric` records the decision;
  shot-design rule; review rubric CI-12 (composition) and CI-13 (focus band).
- One version, in `VERSION` (owner 2026-11-28): the runtime reads it (a copy beside every runtime: the plugin's
  and a project's `.fcc/runtime`), the build writes it into plugin.json, marketplace.json and the skills manifest;
  `capabilities.json` no longer carries one; a test refuses a hand-written version in the sources.

## 0.1.0 — 2026-11-25 (Phase 3 implementation, not released; licence pending owner decision)
- 24 professional skills, 13 workflows (11 model-invocable stage procedures, 2 user-only + `/fcc-init`), shared foundation
  (40 CK concepts in 15 clusters + glossary, 6 operational units), 24 spec schemas, skill validators.
- `fcc-reviewer` crew agent (portable spec + Claude Code build) with structural blindness (packet allow-list, fixed
  delegation, captured records).
- Runtime: owner signatures (OpenSSH), approvals/delegations/revocations/consent, owner-approved configuration, gates
  G-AUTH, G-CONFIG, G-REF-FRAME, G-BUDGET, G-RETRY, G-CONSENT, G-REVIEW, hash-chained ledgers, production state digest,
  non-destructive init/uninstall.
- Claude Code plugin `fcc-core` + marketplace; portable Agent Skills build.
- Independent audits A/B/C and their resolution (`docs/implementation/AUDIT_RESOLUTION.md`).
