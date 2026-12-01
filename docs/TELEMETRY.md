# FilmCrewCodex professional telemetry (fcc.event@1)

FilmCrewCodex records what it does as a director and crew so that productions can be measured and the skills improved
from evidence (ADR-0030). It exposes this through a **portable interface**: versioned JSON lines in the project, plus
the professional records the framework already keeps. Any analytics system can consume them. OpenMontage does
(`lib/prod_analytics/sources/fcc.py`, `docs/FCC_ANALYTICS.md` there). FilmCrewCodex never depends on a consumer, a
service or a database.

## 1. What is recorded, and where
| Evidence | Where it lives (authoritative) | Written by |
|---|---|---|
| Sessions, owner turns, skill invocations, subagents, hook denials | `.fcc/telemetry/events.jsonl` (this spec) | the installed hooks, automatically |
| Skill library identity and workflow requirements | `.fcc/runtime/skills_manifest.json` | the build (`build/build.py`), installed by `fcc init` |
| Paid-operation gate decisions | `state/gates.jsonl` | the PreToolUse gate |
| Independent reviews and their findings (F1–F5) | `reviews/*.md`, `reviews/*.json`, `.fcc/ledger/reviews.jsonl` | the SubagentStop review capture |
| Decisions, corrections, escalations, owner instructions | `<roles.state>` production state (`decisions_applied`, `open_corrections`, `open_questions`, `owner_interventions`) | the workflows (required records, not extra logging) |
| Owner authority | `.fcc/owner/**` signed records | the owner |
| Generation, cost, provider usage | the instrument (OpenMontage ledgers and production control) | the instrument |

Events do not copy these records; they point at them by id (packet, unit, tool_use_id). Nothing asks the agent to
"remember to log": every event comes from a hook boundary, and the other records are artifacts the workflows already
require.

## 2. Event envelope
One JSON object per line, UTF-8, keys sorted. Machine schema: `runtime/schemas/fcc-event.schema.json`.

| Field | Meaning |
|---|---|
| `schema` | `fcc.event@1` (a breaking change bumps the major version; consumers reject unknown majors) |
| `event_id` | idempotency key: `sha256(type|session|natural key)[:32]` when the event has a natural key (tool_use_id, agent_id), else a random id. Replays and duplicate hook calls produce the same id |
| `type` | see §3 |
| `ts` | UTC ISO-8601, second precision, emission time |
| `project_id` | `.fcc/project.json` project_id |
| `session_id`, `agent_id`, `agent_type` | Claude Code identifiers from the hook payload (`agent_*` inside subagents) |
| `fcc_version`, `library_sha256` | FilmCrewCodex release and the hash of the installed skill library (version attribution) |
| `source` | `fcc-hook` |

## 3. Event types (v1)
| Type | Hook | Fields |
|---|---|---|
| `session.started` | SessionStart | `start_source` (startup/resume/clear/compact), `model` when given |
| `prompt.submitted` | UserPromptSubmit | `chars`, `origin` (`owner`, or `system` for turns Claude Code injects itself, e.g. a finished background task), `command` (slash command name, if any). For an FCC workflow command: `skill`, `skill_sha256`, `skill_version`, `skill_kind`, `invocation: explicit`. **The prompt text is never stored** |
| `skill.invoked` | PreToolUse (Skill) | `skill` (without plugin prefix), `skill_plugin`, `skill_sha256`, `skill_version`, `skill_kind`, `known_skill`, `invocation: model`, `tool_use_id`, `denied`, `args_chars` (length only; the arguments are not stored) |
| `agent.requested` | PreToolUse (Agent/Task) | `subagent_type`, `packet` (from "Review packet: <id>"), `tool_use_id`, `denied` |
| `gate.denied` | PreToolUse (any denial) | `tool`, `gate` (G-… id or a class: OPAQUE-COMMAND, PROTECTED-PATH, CREDENTIALS, REVIEW-ISOLATION, CONFIG, INTERNAL-ERROR, INPUT, OTHER), `unit`, `tool_use_id` (no reason text: gate reasons can quote the command) |
| `agent.stopped` | SubagentStop | `packet` (from the agent's `PACKET:` line), `capture` (review capture result) |
| `jev.decision` | Any Jev call ([JEV.md](JEV.md)) | `feature`, `mode`, `outcome` (ok/cache/error/invalid/refused), `cached`, `latency_ms`, `input_tokens`, `cost_usd`, `questions`, `images` (counts), `request_id`. **No question, state or answer text** |
| `jev.context` | PostToolUse (Bash), `fcc jev squeeze` | `mode`, `method`, `skipped` (reason), `original_chars`, `delivered_chars`, `est_tokens_excluded`, `est_tokens_would_exclude` (shadow). **No command output** |

Skill identity: `skill_sha256` is the content hash of the built skill directory (SKILL.md, references, vendored
foundation) as the agent loads it. A skill's version therefore changes exactly when its loaded content changes. The
manifest also records `version`, `layer`, `kind`, `foundation_version` and, for workflows, `requires` and
`requires_mode` (from the `fcc-requires` metadata; `build/lint.py` checks it against the "Required skills" section).

Observable levels (not equivalent, never conflated): **available** (in the manifest) → **invoked** (`skill.invoked` or
an explicit command) → **instructions loaded** (Claude Code then attributes later messages to the skill: transcript
`attributionSkill`) → **applied** (evidenced only by decisions, findings and corrections that cite the discipline) →
**outcome** (review, acceptance, cost).

## 4. Guarantees
- **Never decisive.** The hook prints its decision before telemetry runs, and telemetry never alters it. Telemetry is
  not an authorization mechanism.
- **Never blocking.** An event is a single non-blocking `O_APPEND` write with no lock to wait for, so no process
  holding a lock on the spool can stall a hook. Every adapter runs behind a guard: a malformed payload or manifest is
  logged, and the hook still exits 0 with its decision.
- **Never silent.** An emission error is appended to `.fcc/telemetry/emit_errors.log`. Free work continues.
- **Atomic lines.** Linux appends one write to a regular file atomically, so concurrent hooks never interleave lines.
  A consumer reads only complete lines (a partial last line is read later).
- **Tamper resistance.** The spool is a control path: deny rules and the gate refuse edits, the sandbox denies
  writes, and the gate refuses deleting or moving a protected directory. It is evidence, not authority.
- **Overhead.** Only Skill, Agent and denied calls emit at PreToolUse; other tools write nothing. One event is about
  0.5–1 kB. Events add nothing to the model's context.

## 5. Privacy
Never recorded: prompt or message text, hidden reasoning, tool inputs beyond the fields above, file contents,
credentials, keys, signatures. Strings are truncated to 240 characters. Consumers should store only the documented
fields; OpenMontage's collector applies a whitelist on ingestion.

## 6. Consumer contract
- Read incrementally by byte offset; consume complete lines only; deduplicate by `event_id`.
- Validate `schema`; keep unreadable or unknown lines as visible ingest issues, never drop them silently.
- Treat FCC records as authoritative and read-only; derive, never rewrite.
- Mark anything before the project's FilmCrewCodex installation as having no professional telemetry; never back-fill
  events.

## 7. Activation
New projects: `fcc init` installs the hooks (incl. UserPromptSubmit) and the manifest. Existing projects: re-run
`fcc init <project>` once (the owner, or an engineering session outside the production run). Records, state and
configuration are kept; the config approval stays valid (it covers `bindings.json` and `project.json` only).
