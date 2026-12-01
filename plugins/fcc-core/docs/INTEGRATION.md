# Integration guide: FilmCrewCodex ↔ OpenMontage ↔ a film project

FilmCrewCodex (FCC) owns professional knowledge, decision method, workflows and portable contracts (capability names,
spec schemas, the owner-record contract). Instruments own execution: OpenMontage (OM) tools and its production
control, project CLIs such as `bin/studio`, Blender. The film project owns screenplay, canon, decisions, assets and
state. FCC never imports or patches an instrument; OM never imports FCC (it implements the published record contract,
`docs/CONTRACT.md`). Supersedes the Phase 3 version of this guide (proposals OM-1…OM-7 are now implemented or decided,
§6).

## 1. Layers and the actual enforcement boundary

```
 agent (Claude Code, FCC skills/workflows)
   │  Bash / MCP / Agent tool calls
   ▼
 FCC PreToolUse gate (.fcc/runtime, hooks)        early, preventive: authority, locks, review, consent, protected files
   │  bin/studio …, bin/om <tool> …, python scripts, anything
   ▼
 OpenMontage BaseTool.execute → production control   FINAL authority for paid calls (every route through OM code)
   │  in-process (same OS user)  or  broker (separate OS user that alone holds credentials and state)
   ▼
 provider (Kling CLI, ElevenLabs, fal, …)
```

| Route to a provider | Hook | OM production control | Credential boundary (broker installed) |
|---|---|---|---|
| `bin/studio make-clips/make-frames/sound generate`, `bin/om <tool>` | gated | enforced | enforced |
| A script or `python -c` that calls an OM tool | not visible | enforced | enforced |
| Renamed copy / wrapper of a project CLI | maybe | enforced | enforced |
| Agent code calling a provider directly (curl, `kling` CLI, SDK, skill scripts) | denied when literal (`forbidden_programs`, `Read` deny on credential files, `skillOverrides`) | not visible | **enforced only when the agent's account has no credentials** |
| Hooks disabled (`--bare`, `disableAllHooks`) | — | enforced | enforced |

OS-level guarantees need the owner's one-time root setup (OM `scripts/production_control/install_broker.sh`), a
root-owned trust anchor and an account without passwordless sudo; `fcc doctor` reports each as a BLOCKER until done.

## 2. Capabilities and bindings
`runtime/capabilities.json` (40 capabilities, contracts) and `foundation/fcc-capabilities.md` (how skills use them).
A project binds them in `.fcc/bindings.json` (`fcc.bindings@1`):

```json
{
  "schema": "fcc.bindings@1",
  "capabilities": {
    "<free capability>": {"cost_class": "free", "run": "<the command the agent runs; returns JSON/files>"},
    "<paid capability>": {
      "cost_class": "paid",
      "instrument_enforced": true,
      "cost": {"resource": "kling_credits", "rate": 10, "per": "duration", "default": 5, "raise_from": ["max_credits_estimate"]},
      "requires": ["authorization", "reference_lock", "budget", "retry_limit", "consent"],
      "entries": [
        {"entry": {"program": ["bin/studio"], "subcommand": ["make-clips"], "mentions": ["kling_cli_video"]},
         "unit_mode": "each_positional", "unit": "{--segment}/{0}",
         "args": {"value_flags": ["--segment"], "dry_run_flags": ["--dry-run"], "forbidden_flags": {"--approve": "…"}}},
        {"entry": {"program": ["bin/om"], "subcommand": ["kling_cli_video"]}, "unit": "{--unit}",
         "args": {"value_flags": ["--unit", "--inputs"], "dry_run_flags": ["--dry-run"]}}
      ]
    }
  },
  "instrument": {"name": "openmontage",
                 "unit_rules": [{"input": "shot_id", "pattern": "(s\\d\\de\\d\\d)-(seg\\d\\d)-(?!bframe-)(.+)", "unit": "{1}_{2}/{3}"}],
                 "analytics": {"pattern": "…", "unit": "{1}", "clip": "{2}-{3}"},
                 "input_exclude": ["shot_plan"],
                 "tools": {"<om tool>": {"operation": "<capability>"}}},
  "forbidden_programs": [{"name": "kling", "reason": "…"}],
  "forbidden_mcp_tools": [{"pattern": "mcp__.*kling.*", "reason": "…"}]
}
```
- One entry (`entry`, `unit`, `args`) or several (`entries`, ADR-0027). `entry.instrument` alone = reachable only
  inside the instrument (no harness entry).
- `cost` is the owner-approved floor; caller-declared estimates (`raise_from`) can only raise it; `resource` names the
  delegation budget it draws on (`budgets[]` in the delegation for several resources).
- `instrument_enforced: true`: the instrument reserves budget and counts attempts authoritatively; the hook still
  checks authority, locks, review and consent but keeps no second reservation.
- `retry_limit` (optional, integer ≥ 1): a per-capability attempt cap. The delegation carries one retry limit per unit
  and operation (`fcc.delegation@1` has no per-operation field); both the hook gate and the instrument's guard use
  the lower of the delegation's and the binding's limit (ADR-0039). Per-operation caps therefore live here, in the
  owner-approved bindings, and one delegation with a high ceiling covers a whole segment.
- `instrument`: how OM attributes a call to a unit (`inputs.production.unit` wins; `unit_rules` otherwise; no unit →
  refused), which input keys are not consumed files, and tool → capability overrides (defaults by OM tool
  capability: video/image/tts/music/sfx/avatar/lip_sync/enhancement/analysis).
- `.fcc/project.json` may add `instrument: {name, root, python}` (doctor and the recovery digest query OM),
  `direct_provider_skills`, `credential_paths` (closed by `fcc init`), `analytics.ops_log`.
- The owner signs a `config` approval of the exact bytes of both files; OM verifies it before every paid call.

## 3. Execution contracts
- **Free capabilities:** the binding's `run` names a command with structured output (for example `bin/studio probe PLAN
  --episode E [--checks] [--lens --height --from --look-at --yaw --pitch]` returns camera, figures, render and
  check verdicts as JSON; units metres/degrees/mm; model axes x east, y south, z up; Blender y = −model y).
- **Paid capabilities through OM:** `bin/om <tool> --inputs FILE.json --unit U [--stage S --skill K --attempt N]`
  (= `python -m tools.run`) returns `{tool, success, data, artifacts, error, cost_usd, production_control}`; exit 3 =
  refused by production control, with `gate` (G-MODE, G-CONFIG, G-ANCHOR, G-UNIT, G-BINDING, G-AUTH, G-LOCK, G-REVIEW,
  G-CONSENT, G-DUPLICATE, G-RETRY, G-BUDGET, G-STORE, G-NESTED, G-BROKER) and `reasons`. `--list` / `--describe` give
  discovery and input schemas.
- **State:** `bin/om-control status --json` (authoritative spend, open operations), `fcc state digest` (FCC state +
  instrument status), `fcc doctor` (readiness).
- FCC spec semantics → project/OM consumers:

| FCC spec | Project / OM consumer | Notes |
|---|---|---|
| `camera_spec`, `camera_requirement` | working layer `config/fcc_overlay.json` `cameras_added` / `plans[P]` → project CLI | director overlays are canon (ADR-0026) |
| `blocking` | `plans[P].people`, `per_plan_marks`, `route_times_sec` | |
| `continuity_ledger` | `presence.yaml`, `bin/studio sequence` | |
| `generation_spec` | `bin/om kling_cli_video` inputs / `clip_specs.yaml`, `prompt_specs.yaml` | prompt composition stays in the project |
| review finding | `reviews/` + `qc/cinematic/*.json` | F1–F5 |
| approval / delegation / lock | signed FCC records; `state/locks/*.json` | replace `--approve` owner words and seed.py budgets in controlled projects |

## 4. Production state ownership

| Information | Authoritative source | Others |
|---|---|---|
| Scene/shot (unit) state, corrections, decisions applied | FCC state file(s) (`roles.state`, per segment with `*`) | not yet exported to analytics (L-P4-15) |
| Asset identity and approval status | OM asset registry (sha256 / approved_sha256) | FCC locks reference bytes |
| Owner approvals, delegations, revocations, consent | signed FCC records (+ OM control registry memory) | — |
| Budget, reservations, attempts, operation ids | OM production control store (broker: protected) | FCC gate reservations only when not instrument-enforced |
| Provider job ids | tool ledgers (e.g. `kling_jobs.json`, broker copy authoritative) | control store detail |
| Review results | FCC `reviews/` + review ledger | — |
| Measurements (time, cost, attempts, rejections) | OM `lib/prod_analytics` (ops.jsonl → SQLite index) | never used for authorization |

## 5. Example: a project bound to an instrument
`runtime/templates/bindings.examples/example-project.json` and `example-instrument.json` show the schema with an
invented still/video/audio instrument: free capabilities with structured output, paid capabilities with costs and
required guards, several entry points per capability, forbidden programs and MCP tools. A series workspace keeps its own
bindings, calibrated costs (from its own provider ledger), patches to the instrument and copy tooling; none of that
belongs in the harness. Coverage: `docs/implementation/phase4/CAPABILITY_COVERAGE.md`.

## 6. Status of the Phase 3 proposals

| # | Status | Where |
|---|---|---|
| OM-1 instrument-side authorization | **Implemented** (both controlled modes), contract-tested against FCC | OM `lib/production_control`, `tests/lib/production_control/test_authorization.py`, FCC `tests/runtime/test_openmontage_contract.py` |
| OM-2 fail closed (`analytics_check:false`, unknown shot ids, missing retry policy, missing state/ids/authority) | **Implemented** for controlled projects; standalone behaviour unchanged | `kling_cli_video._controlled_refusal`, guard G-UNIT/G-CONFIG/G-STORE |
| OM-3 content hashes | **Implemented**: registry sha256/approved_sha256/verify/backfill; every consumed input hashed against locks | `lib/asset_registry.py`, guard G-LOCK |
| OM-4 authenticated budgets | **Implemented**: signed delegation budgets (multi-resource) reserved in the control store; seed.py not consulted in controlled projects | guard, `store.py` |
| OM-5 direct-provider routes | **Implemented** at three levels: harness, early and best-effort (`Skill` deny + `skillOverrides`, `Read` deny, the gate denies literal mentions of credential locations in shell commands and Read/Grep/Glob paths, forbidden programs); instrument (project sound now through `elevenlabs_sfx`/`elevenlabs_tts`); credentials (broker) — **only the last is a boundary against a hostile agent** | FCC `init.py`, `gate.credential_hits`, OM `elevenlabs_sfx.py`, broker |
| OM-6 all paid operations | **Implemented**: every tool with billing `paid` (API/HYBRID default) is controlled; capability-specific costs/resources/retry limits | `BaseTool.billing`, `classify` |
| OM-7 MCP facade | **Rejected** (ADR-0025); `tools.run` is the structured contract | |
| R-1 per-segment state | **Implemented** in FCC (per-scope state files, digest per segment, instrument status) | `fcclib/state.py` |

## 6a. A decision provider through a capability: Jev
`analysis.external` is also how FCC reaches [Jev](JEV.md) (TypeSafe AI), a decision model for cheap typed checks.
FCC writes a request file and runs the bound command. The instrument holds the API key, applies owner authority and
the `usd` budget, and returns typed answers. The binding, the request/response contract and the activation steps are
in [JEV.md](JEV.md) §§ 3 and 6.

## 7. Missing capability handling
Unbound capabilities: skills report `MISSING <capability>`, use a declared substitute (labelled) or a recorded manual
step, or escalate. They never call a provider directly.

## Project map (ADR-0036)
The production's tool writes `state/project_map.md` (or `roles.map`) from its own records: the cast with approved
faces and voices, each unit's status, budgets, open corrections, and the commands per stage. The session-start digest
hands it to every session with its age. Regenerate it whenever the tool changes state, so it never goes stale.
