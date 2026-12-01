# Installing FilmCrewCodex

Version: see `VERSION`. Requirements: Claude Code ≥ 2.1.332 (tested), Python ≥ 3.10 (the gate, signing and ledgers are stdlib-only;
PyYAML is required to validate YAML specs and the state file — install the system package, e.g. `python3-yaml`, because
`python3 -I` ignores user/venv site-packages), OpenSSH ≥ 8.2 (`ssh-keygen -Y`), a POSIX system (Linux/macOS).

## 1. Claude Code plugin

From a local clone (or a git URL of this repository):
```bash
claude plugin marketplace add /path/to/filmcrewcodex        # adds the "filmcrewcodex" marketplace
claude plugin install fcc-core@filmcrewcodex --scope project  # or --scope user
```
For a single session without installing: `claude --plugin-dir /path/to/filmcrewcodex/plugins/fcc-core`.

The plugin contains 24 professional skills, 13 explicit workflows (`/fcc-init`, `/fcc-wf-…`), the `fcc-reviewer`
agent and the runtime. **It activates no hooks by itself** (ADR-0007): nothing changes in projects you have not
initialised.

## 2. Initialise a film project

In the project, type `/fcc-init` (or run it directly):
```bash
python3 -I ~/.claude/plugins/…/fcc-core/runtime/fcc.py init /path/to/project --project-id myfilm
```
The installer:
- copies the runtime to `.fcc/runtime/`, creates `.fcc/project.json`, `.fcc/bindings.json`, `.fcc/owner/…`,
  `state/production.yaml`, `state/locks/`, `reviews/`, `changes/` (existing files are left untouched);
- adds a FilmCrewCodex block to `CLAUDE.md` between markers (everything else is preserved);
- merges into `.claude/settings.json`: PreToolUse gate on every tool (exec form, `onFailure: block`), SessionStart
  digest, SubagentStop review capture, and deny rules on FCC control paths and the project's protected folders. Other
  keys, hooks and rules are preserved in content (the file is re-serialised, so key order may change); a backup goes to
  `.fcc/backup/`. `--project-json` / `--bindings` adopt drafted configuration.
- `--sandbox` additionally enables the Claude Code Bash sandbox with write-deny on the control paths (recommended
  when your instruments do not need unrestricted shell writes).

After installation the agent can no longer change `.fcc/` configuration or re-run `init`: the owner edits
`.fcc/project.json` / `.fcc/bindings.json` (see `docs/INTEGRATION.md`) and runs installer commands in a terminal (or
with `!` in the session). Restart the session.

## 3. Owner key setup (the owner, in a terminal — never through the agent)

```bash
python3 -I .fcc/runtime/fcc.py owner setup          # creates ~/.config/filmcrewcodex/owner_ed25519 with a passphrase
sudo install -D -m 0644 -o root -g root ~/.config/filmcrewcodex/allowed_signers /etc/filmcrewcodex/allowed_signers
python3 -I .fcc/runtime/fcc.py doctor               # trust anchor: OK (strict anchor)
```
Rules: use a real passphrase; never add this key to ssh-agent; keep the private key off shared machines. The trust
anchor must be root-owned: the gate refuses any anchor the agent's user account could modify (fail closed). Until the
anchor is installed, **no paid operation can be authorized** — by design.

Approve the exact binding configuration (paid operations require it; any later change locks the project to read-only
commands until you re-approve):
```bash
python3 -I .fcc/runtime/fcc.py owner draft-approval --unit CONFIG --kind config \
  --artifact .fcc/bindings.json --artifact .fcc/project.json --statement "binding configuration approved"
python3 -I .fcc/runtime/fcc.py owner sign .fcc/drafts/APR-<…>.json
```

Signing owner records (approvals, delegations, revocations, consent) — the agent prepares drafts, you sign:
```bash
python3 -I .fcc/runtime/fcc.py owner sign .fcc/drafts/DLG-20261125T120000.json
```
The command shows the record, asks you to type its id, then `ssh-keygen` asks for the passphrase.

## 4. Verify

```bash
python3 -I .fcc/runtime/fcc.py doctor
python3 -I .fcc/runtime/fcc.py capabilities
python3 -I .fcc/runtime/fcc.py records
```

## 4a. Connect OpenMontage as the execution authority (Phase 4)

What only the owner can do (needs human authority or root) — everything else is automated or checked by `doctor`:

1. **Merge the OpenMontage integration branch** in your OpenMontage checkout (it is a separate worktree today):
   merge the production-control branch (commit or stash your own uncommitted work first;
   the branch carries `blender.executable` from your working tree; your uncommitted `clip` registry category and the
   ComfyUI changes are not on it). Standalone OpenMontage behaviour is unchanged (3116 tests pass; the one failing
   `test_bmts_lite` test fails identically on `work`).
2. **Name the instrument** in `.fcc/project.json`: `"instrument": {"name": "openmontage", "root": "<path>",
   "python": "<path>/.venv/bin/python"}` (relative paths are relative to the project; the example: `../..`), and use
   bindings with `instrument_enforced` paid capabilities (`runtime/templates/bindings.examples/`). Re-sign the
   `config` approval (§3).
3. **Install the broker** (root, once): `sudo <OpenMontage>/scripts/production_control/install_broker.sh --om
   <OpenMontage> --env-from <OpenMontage>/.env --kling-from ~/.kling`. It creates the `om-broker` user, a root-owned
   snapshot of the committed OpenMontage tree and virtualenv, the root-owned machine policy and a systemd unit.
4. **Remove provider credentials from your own account** (`rm ~/.kling/.credentials`; delete the `*_API_KEY` lines from
   `<OpenMontage>/.env`) — otherwise agent-written code can still reach providers directly.
5. **Make sudo ask for a password** for the account that runs the agent (no NOPASSWD rule, `sudo -k`).
6. `python3 -I .fcc/runtime/fcc.py doctor` — must show **0 BLOCKER**. It includes OpenMontage's own checks
   (`python -m lib.production_control doctor`): machine policy, broker reachable under another uid, credentials not
   readable, trust anchor, owner-approved configuration, delegation, unreconciled operations.

Without steps 3–5 OpenMontage still enforces owner authority, locks and budgets for every call that goes through its
code (in-process mode), which is adequate for **supervised** sessions; it is not a boundary against a hostile agent
(KNOWN_LIMITATIONS L-P4-01…03). Rollback: `sudo <OpenMontage>/scripts/production_control/uninstall_broker.sh` (keeps
the spend/authority history unless `--purge`), then `git -C <OpenMontage> revert`/reset the merge; FCC projects then
run with the hook layer only.

## 4b. Bringing an existing production under FilmCrewCodex

A series workspace keeps everything that belongs to its own production: the project's `.fcc/project.json` and
`bindings.json` (start from `runtime/templates/bindings.examples/example-project.json` and `example-instrument.json`),
its patches to the instrument and the project's own CLIs, the tooling that makes an isolated copy for a trial, and its
run reports. Do not keep them in the harness. Typical steps: try the migration on an isolated copy of the workspace
(previs working layer, instrument wrappers, per-scope state, `fcc init` with the project's configuration); apply the
workspace's patch series to the live workspace in order with `git am`; run `fcc init`; sign the `config` approval with
your key; sign a delegation per segment. Rollback: `fcc init --uninstall` and `git revert` of the patch commits.

## 4c. Professional telemetry (ADR-0030)
`fcc init` installs the telemetry hooks (incl. UserPromptSubmit) and the skills manifest; events go to
`.fcc/telemetry/events.jsonl` (`docs/TELEMETRY.md`). Projects initialised before this version: re-run
`python3 -I <FilmCrewCodex>/runtime/fcc.py init <project>` once (records, state and configuration are kept; the config
approval stays valid). OpenMontage reads the events with its analytics sync (`docs/FCC_ANALYTICS.md` there).

## 4d. Optional: Jev checks
Jev (TypeSafe AI) is off by default. To use it:
1. put the key in the instrument's credential store;
2. add the `analysis.external` binding and a `jev` block;
3. have the owner sign a config approval and a small `usd` delegation;
4. re-run `fcc init` (0.9.0+ installs the PostToolUse hook).

Step by step: [JEV.md](JEV.md) § 3.

## 5. Uninstall

```bash
python3 -I .fcc/runtime/fcc.py init /path/to/project --uninstall   # removes the CLAUDE.md block, FCC hooks/deny rules, .fcc/runtime
claude plugin uninstall fcc-core@filmcrewcodex
```
Records, state, reviews and ledgers are kept (they are project history). Remove `.fcc/` manually if you want them gone.

## 6. Portable Agent Skills (other clients)

`python3 build/build.py` writes `dist/agent-skills/skills/*` (spec-valid skills with the foundation vendored). Copy
them into the client's skills directory. Gates, signing and reviewer isolation are Claude Code integrations and are
not included; in other clients authorization and budget rules are advisory.

## 7. Building from source

```bash
uv venv .venv && uv pip install --python .venv/bin/python pyyaml pytest
.venv/bin/python build/lint.py && .venv/bin/python build/build.py && .venv/bin/python -m pytest -q
claude plugin validate plugins/fcc-core
```
