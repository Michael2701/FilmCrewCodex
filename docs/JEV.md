# Jev: cheap structured checks for FilmCrewCodex (optional)

FilmCrewCodex (FCC) can call **Jev**, a decision model from [TypeSafe AI](https://typesafe.ai/), for small, bounded
questions that do not need a full Claude reasoning turn:

- Is this 5,000-line render log hiding an error?
- Which skill fits this task?
- Does this shot spec contradict its requirements?
- Is the person in this frame the same as in the approved reference?

Jev does not write text. It answers four kinds of question with typed values:

| Question type | Answer | Example |
|---|---|---|
| `noul` | Probability 0–1 that a statement is true | "Does the frame show more than two people?" → 0.93 |
| `choice` | One label of up to 255, with probabilities | "Which tile shows the face most clearly?" → `T07` |
| `score` | A position on an ordered scale of up to 10 levels | "How ready is this spec for generation?" → 2.6 of 3 |
| `box` | A normalised rectangle on an image | "Where is the actor's face?" → top 0.16, left 0.62 … |

**Jev is a helper, never an authority.** It never authorises spending, approves an artistic result, signs anything,
or changes canon, assets or security policy. Every answer is read by fixed FCC rules (thresholds in code), and any
failure falls back to ordinary FCC behaviour. **Jev is off by default.** A project without the `jev` settings
behaves exactly as before.

---

## 1. What you need
1. A **TypeSafe API key**, from [console.typesafe.ai/keys](https://console.typesafe.ai/keys). Pricing at the time of
   writing: $42 per billion input tokens, and output is free. A typical text check costs about $0.00002, and an
   image check about $0.0002–0.001.
2. An **instrument** that implements the `analysis.external` capability and holds the key. FCC itself never holds
   provider keys:
   - with OpenMontage, use the `typesafe_jev` tool of its FilmCrewCodex production-control integration, published
     as branch [`fcc-integration-public`](https://github.com/Michael2701/OpenMontage/tree/fcc-integration-public) of a
     fork of [upstream OpenMontage](https://github.com/OpenMontageInc/OpenMontage) (start with its
     `docs/FILMCREWCODEX.md`; TypeSafe section in `docs/PROVIDERS.md`);
   - with another tool layer, implement the small contract in [§ 6](#6-instrument-contract-for-tool-builders).
3. **FCC 0.9.0 or later** installed in the project (`fcc init`), and **ffmpeg / ffprobe** on `PATH` for the
   visual checks.

## 2. Where the key lives (and why not in FCC)

```
 FilmCrewCodex (this repo, public)       Instrument (e.g. OpenMontage)           TypeSafe API
 ───────────────────────────────────     ───────────────────────────────        ─────────────
 decides WHAT to ask Jev           ──▶   bin/om typesafe_jev                ──▶  POST /v1/systemone
 caps, cache, allowlist, ledger          reads TYPESAFE_API_KEY from its .env    (Bearer key)
 never sees the key                      checks owner authority + usd budget
```

- **The key goes into the instrument's credential store.** For OpenMontage that is `OpenMontage/.env`
  (`TYPESAFE_API_KEY=...`).
- **The FCC hook denies agents reading that file.** List it in the project's `credential_paths`.
- **Your film project holds no key**, only a binding: "`analysis.external` is run by `bin/om typesafe_jev`".

This is the same arrangement as for every paid provider (image, video, voice). Because the key never passes through
FCC, an agent can ask Jev questions but can neither read the key nor spend money outside the owner's signed budget.

## 3. Quick start
In a project already bound to OpenMontage:

1. **Key.** Add `TYPESAFE_API_KEY=<your key>` to `OpenMontage/.env`.
2. **Binding.** Add this capability to `.fcc/bindings.json` under `capabilities`:
   ```json
   "analysis.external": {
     "cost": {"fixed": 0.01, "resource": "usd"},
     "cost_class": "paid",
     "entries": [
       {"args": {"dry_run_flags": ["--dry-run"],
                 "value_flags": ["--unit", "--inputs", "--stage", "--skill", "--attempt"]},
        "entry": {"program": ["bin/om"], "subcommand": ["typesafe_jev"]}, "unit": "{--unit}"},
       {"entry": {"instrument": "openmontage"}}
     ],
     "instrument_enforced": true,
     "requires": ["authorization", "budget", "retry_limit"]
   }
   ```
   Also add `{"pattern": "mcp__.*typesafe.*", "reason": "provider MCP tools bypass the instrument boundary"}` to
   `forbidden_mcp_tools`. The `fixed: 0.01` is only the reservation per call; the real charge (input tokens)
   replaces it afterwards.
3. **Settings.** Add the `jev` block to `.fcc/project.json`. Start in shadow mode, which records and changes
   nothing:
   ```json
   "jev": {"mode": "shadow",
           "features": {"context": "shadow", "review": "shadow", "routing": "off", "visual": "off"},
           "send": ["tool_output", "production_spec"],
           "max_usd": 0.25, "max_requests": 100}
   ```
4. **Owner signatures, in one batch, in a terminal:**
   ```bash
   fcc owner draft-approval --unit CONFIG --kind config \
       --artifact .fcc/bindings.json --artifact .fcc/project.json --statement "Enable Jev (shadow)."
   fcc owner draft-delegation --units fcc/jev --operations analysis.external \
       --budget 0.25 usd analysis.external --retry-limit 100 --days 30 --statement "Jev checks."
   fcc owner sign .fcc/drafts/APR-….json
   fcc owner sign .fcc/drafts/DLG-….json
   ```
   The instrument counts every Jev call as one paid attempt on unit `fcc/jev`, so the delegation's retry limit
   must equal `max_requests`.
5. **Install the hooks and check:**
   ```bash
   fcc init .            # 0.9.0+ adds the PostToolUse hook used by the context feature
   fcc jev status        # modes, allowlist, caps, usage so far, and the bound command
   ```
6. **After a working day,** run `fcc jev report` and decide feature by feature whether to switch to `active`.

## 4. The four features

| Feature | Runs from | What it does | Data class it sends |
|---|---|---|---|
| `context` | PostToolUse hook on Bash · `fcc jev squeeze` | Shortens large command output before Claude reads it | `tool_output` |
| `routing` | UserPromptSubmit hook · `fcc jev route` | Adds one advisory line: skill, workflow, model tier, extra review | `task_text` |
| `review` | `fcc jev precheck` | Cheap screening of a spec before the professional reviewer | `production_spec` |
| `visual` | `fcc jev inspect` · `fcc jev faces` | Checks frames and clips: people, objects, defects, identity | `production_images` |

### 4.1 `context`: shorter tool output
Large Bash output (default ≥ 4,000 characters) is filtered before it enters Claude's context.
1. Deterministic rules run first, and cost nothing:
   - progress lines that a terminal overwrites (carriage return) are reduced to their final state;
   - runs of near-identical progress lines become `[… N similar lines …]`;
   - the first 40 and last 60 lines are kept;
   - every line that looks like an error, warning, exit status, test result, id, path, URL or budget figure is kept.
2. Jev is asked only about the remaining middle chunks: "does this chunk hold anything the agent still needs?"
   (feature `active`, and `tool_output` allowed in `send`).
3. The full original is saved, and the footer names it:
   `[fcc context economy: 119039 → 734 chars; … full output: /abs/path/.fcc/jev/outputs/….txt]`.

Some output is never touched:
- outputs the agent asked to read verbatim (`cat`, `sed -n`, `git diff`, `jq`, `grep`, … anywhere in a
  `&&`/`|` chain);
- JSON and diffs;
- secret-looking commands;
- anything that would shrink by less than 10%.

Try it by hand:
```bash
python3 tests_run.py 2>&1 | fcc jev squeeze --label "test run"
fcc jev squeeze --file render.log
```

### 4.2 `routing`: advisory skill and tier
For an owner prompt of 80 characters or more, Jev picks among compact catalog lines (skill name + one-line
description, never whole skills). The result is one line of context:
`Jev routing (advisory, your judgement decides): skill fcc-cinematography; tier opus.`
- A choice is shown only at confidence ≥ 0.8 with a margin ≥ 0.4 over the runner-up.
- A creative role is never advised down to a cheaper model.
- Slash commands and short prompts never call Jev.

### 4.3 `review`: precheck before the reviewer
`fcc jev precheck --packet <review-packet-id>`, or `--spec FILE … --requirements FILE …`, sends one batched request:
- is the spec complete;
- does it contradict itself, the canon or the continuity notes;
- how ready is it for generation;
- per requirement id, is that requirement violated;
- given `--failure "<what went wrong>"`, the failure class and a retry strategy.

Missing referenced files are found by code, not by Jev. Example finding:
```json
{"id": "contradiction", "decision": "contradictory instructions", "probability": 0.98,
 "evidence": "spec/shot.md", "escalation": "fix_before_review"}
```
**The precheck never passes anything** (`"verdict": null`, `"professional_review_required": true`). Its value is
catching a plainly broken input before you spend a professional review on it. Results go to
`.fcc/jev/prechecks/`, never into `reviews/`.

### 4.4 `visual`: frames, clips and faces
```bash
fcc jev inspect --media shots/12_3.mp4 --spec-json shots/12_3.check.json --ref Anna=refs/anna.png
fcc jev faces   --media shots/12_3.mp4 --t 2.25 --ref Anna=refs/anna.png
```
The spec file uses plain fields, all optional:
`{"expected_count": 2, "characters": [{"name": "Anna", "look": "grey wool coat, bun"}],
"required_objects": ["teapot"], "forbidden_objects": ["mobile phone"], "environment": "1970s kitchen, evening",
"composition": ["Anna screen left"], "requirements": ["no text on screen"]}`.

1. **Clips become a contact sheet.** The sheet has 6–24 tiles labelled `T01…`, at about 4 frames per second for
   short shots, and a map from tile to seconds.
2. **Batched questions.** All checks are asked together, at most 6 per image request (Jev's 64k-token context).
3. **Localisation and verification.**
   - Each problem question also asks *which tile* shows it.
   - Detail findings (defects, costume, unwanted object) are re-checked on that full frame at 1568 px.
   - Questions that span frames (continuity, people count) are not re-judged on a single frame.
4. **Identity is judged on face crops, not whole frames:**
   - Jev picks the tile with the clearest face;
   - Jev boxes the face in that frame and in the reference;
   - ffmpeg crops both faces with context and puts them side by side, labelled `SHOT | REFERENCE`;
   - Jev answers one question on that pair.
5. **Pairs for the human-quality check.** `fcc jev faces` writes the pairs under `.fcc/jev/visual/…/faces/`. Add
   them to a review packet (`fcc review packet --artifact <pair.png> …`) so the Claude reviewer compares faces, not
   whole frames. A Sonnet-class model is enough for that; keep Opus for disputed cases.
6. **Findings.** Each finding carries a probability, a status (`problem` / `ok` / `present` / `absent` /
   `uncertain`), a tile and a timestamp.

**Resolution.** Images are sent at 1024 px on the long side: a picture is billed again for every question, and
presence, count and setting questions need no more. Only re-checks go out at 1568 px, the API maximum.

**What it cannot judge:** motion, acting, timing, audio and lip sync, which stills cannot show. TypeSafe calls its
image mode "Dreamer-ready" rather than production-ready, so treat visual answers as signals. A metric identity check
(if your instrument has one) stays the first filter.

## 5. Settings reference (`.fcc/project.json` → `"jev"`)
The file is owner-approved: changing it needs a new owner `config` approval.

| Key | Default | Meaning |
|---|---|---|
| `mode` | `off` | Global mode: `off` (no requests), `shadow` (run and record, change nothing), `active` |
| `features` | `{}` | Per-feature mode (`context`, `routing`, `review`, `visual`); never above `mode`. An unlisted feature follows `mode` |
| `send` | `[]` | Data allowlist. Unlisted data classes are refused **before** anything leaves the machine. Classes: `tool_output`, `task_text`, `production_spec`, `production_images`, and `synthetic` (test projects only) |
| `max_usd`, `max_requests` | `0.25`, `100` | Local caps, checked atomically before every request. Parallel hooks cannot overrun them, and an interrupted call stays counted |
| `model` | `jev-latest` | TypeSafe model id |
| `unit` | `fcc/jev` | Production unit the instrument charges |
| `timeout_s`, `max_retries` | `90`, `1` | Hooks use at most 20 s and no retries; only HTTP 429/529/5xx and timeouts are retried |
| `context_min_chars`, `context_head`, `context_tail` | `4000`, `40`, `60` | Context filter thresholds |
| `visual_max_side`, `visual_detail_side` | `1024`, `1568` | Image sizes sent (see § 4.4) |

The environment variable `FCC_JEV=off` switches Jev off everywhere. It can only switch Jev off, never on.

Local state lives in `.fcc/jev/`, a protected path that agents cannot write:

| Path | Contents |
|---|---|
| `usage.jsonl` | Every call, cost and outcome |
| `cache/` | Decisions keyed by model, state, questions and image hashes |
| `outputs/` | Archived full tool outputs |
| `prechecks/`, `visual/` | Results |
| `context.jsonl`, `routing.jsonl` | Feature ledgers |

## 6. Instrument contract (for tool builders)
FCC runs the bound command as:
```
<program> <subcommand> --unit <unit> --inputs .fcc/jev/requests/<hash>.json --stage jev --attempt <n>
```
with the project root as the working directory.

**The request file:**
```json
{"model": "jev-latest", "state": {...}, "questions": {"name": {"type": "noul", "instructions": "..."}},
 "images": [{"key": "sheet", "path": ".fcc/jev/visual/…/sheet_1024.png"}],
 "output_path": ".fcc/jev/answers/<id>.json", "timeout_seconds": 90}
```

**The output.** The last stdout line is one JSON object:
```json
{"success": true, "data": {"answers": {"name": {"type": "noul", "noul": 0.12}},
 "usage": {"input_tokens": 406}, "model": "jev-1.14.0"}, "cost_usd": 0.00001705}
```

**Failures:**
- exit code `3` = refused by production control (never retried);
- `"data": {"provider_submitted": false}` = nothing was sent or billed.

The instrument must read the key itself, check authority and budget, and never print the key.

## 7. Troubleshooting

| You see | Meaning | Fix |
|---|---|---|
| `fcc jev status` → `binding: not bound` | No `analysis.external` binding | § 3 step 2 |
| `JevRefused … G-CONFIG` | Bindings or project.json changed after the owner's last config approval | Owner signs a new config approval |
| `JevRefused … G-AUTH` / `G-BUDGET` / `G-RETRY` | No delegation for `fcc/jev`, budget spent, or retry limit below `max_requests` | New delegation (§ 3 step 4) |
| `JevRefused … not in the owner's jev.send allowlist` | The feature's data class is not allowed | Add it to `send`, if the owner agrees to send that data |
| `JevBudgetExceeded` | Local `max_usd` / `max_requests` reached | Raise the caps (owner) |
| `TypeSafe refused the request (400): max_tokens_exceeded` | Request above Jev's 64k-token context | Fewer questions per image, or less state; not billed |
| `TypeSafe refused the request (401)` | Key missing or wrong in the instrument's `.env` | Fix the key; not billed |
| Context hook never shortens anything | Feature `off`, output below `context_min_chars`, or a verbatim read | `fcc jev status`; try `fcc jev squeeze --file` |

## 8. Turning it off
- **Immediately:** set the environment variable `FCC_JEV=off`, or set `"mode": "off"`.
- **Completely:** remove the `jev` block and the `analysis.external` binding, then have the owner re-approve the
  config.

While Jev is off, the hooks return nothing and FCC behaves as without Jev.

## 9. Analytics
`fcc jev report` aggregates the ledgers:
- calls by feature, cache hits, errors and fallbacks;
- reported cost and input tokens;
- latency;
- characters filtered (measured), and the same as a token estimate, labelled as such;
- routing recommendations.

The telemetry spool receives `jev.decision` and `jev.context` events with numbers only, never text
(see [TELEMETRY.md](TELEMETRY.md)). FCC cannot see Claude's own usage from a hook, so token estimates are never
presented as savings on a Claude plan.

**Measured on a reference production** (30 sessions, 3,886 Bash outputs):
- Outputs of 4,000 characters or more were the candidates; the filter shortened 45 of them by 30% on average and
  lost no error lines.
- That is about 2% of all Bash output.
- Render logs there were already short.

Measure your own project in shadow mode before expecting more.

## 10. Smoke test (real API, owner-signed test project, synthetic inputs)
The run made 8 paid calls and cost $0.00287 in total. The production-control store and the FCC ledger agree to the
cent. One over-size image request was refused by the provider and not billed.

| Check | Result |
|---|---|
| Text noul / choice / score | Answers as expected; repeat served from cache |
| `box` on a red rectangle | Edges within 0.01 of the truth |
| Context, 3,000-line upload log | 119,039 → 734 characters; the error line and the note kept |
| Routing, a camera-coverage task | Top skill fcc-cinematography (below the confidence threshold, so not asserted); tier opus |
| Precheck | Missing start frame found by code; planted contradiction found (0.98) |
| Visual, ffmpeg test clip | 20-tile sheet; a defect flag verified on the full frame at 4.25 s |

The face-crop identity path is covered by tests on synthetic images. It has not yet been run against real faces.

## 11. Credits
The patterns were adapted, not vendored, from these MIT-licensed repositories:

| Repository | Commit | Used for |
|---|---|---|
| [tamaratran/jev-pruner](https://github.com/tamaratran/jev-pruner) | `edbc602` | Context: skip rules, protected lines, archive + pointer |
| [jonathanavis96/jev-kit](https://github.com/jonathanavis96/jev-kit) | `93878d6` | Routing: confidence/margin thresholds, advisory mode |
| [devagrawal09/jev-review](https://github.com/devagrawal09/jev-review) | `31f8960` | Staged precheck |
| [DeepAleph/jevreel](https://github.com/DeepAleph/jevreel) | `6c89b26` | `fps=…:round=up` sampling, labelled tiles, locate-then-verify |

Official sources: [docs.typesafe.ai](https://docs.typesafe.ai/) and
[typesafe-ai/skills](https://github.com/typesafe-ai/skills).
