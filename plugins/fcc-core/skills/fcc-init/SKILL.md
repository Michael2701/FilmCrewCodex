---
name: fcc-init
description: Install or update FilmCrewCodex project integration (CLAUDE.md block, .fcc config, state skeleton, gate hooks, deny rules) without touching unrelated instructions or settings.
metadata:
  version: "0.1.0"
  fcc-layer: "L5"
  fcc-invocation: "explicit"
  fcc-foundation: "fcc-authority,fcc-production-records,fcc-capabilities"
  fcc-foundation-version: "0.1.0"
disable-model-invocation: true
---

# Initialize a FilmCrewCodex project

**Authority.** Installation is configuration, not authorization. This workflow never creates owner records, never sets
a budget and never weakens an existing trust anchor. Signing keys and the trust anchor are set up by the owner in a
terminal.

## When to use
The user types `/fcc-init` in a film project, or asks to update the FilmCrewCodex integration after a plugin upgrade.

## Required skills
None. Afterwards the CLAUDE.md phase table routes work to the professional skills.

## Inputs
- The project root (`$CLAUDE_PROJECT_DIR`), a short project id (ask once if the folder name is unsuitable).
- Existing `CLAUDE.md`, `.claude/settings.json` (preserved), existing canon/screenplay/decision folders (mapped, never
  moved).

## Outputs
`.fcc/runtime/` (gate, signing, state tools), `.fcc/project.json` (roles → paths), `.fcc/bindings.json` (capabilities →
commands), `.fcc/owner/…` (empty record store), `state/production.yaml`, `state/locks/`, `reviews/`, `changes/`, the
FilmCrewCodex block in `CLAUDE.md`, merged hooks and deny rules in `.claude/settings.json` (backup in `.fcc/backup/`).

## Decision authority
The agent drafts the configuration and runs the **first** installation with the user watching. After installation the
FilmCrewCodex controls protect themselves: re-installing, upgrading, uninstalling, changing `.fcc/` configuration and
all owner commands (`owner setup`, `owner sign`) are run by the owner in a terminal (or with `!` in the session); the
gate refuses them from the agent. Choosing `--anchor-policy user` (fixtures only) or `--sandbox` is the owner's choice.

## Steps
1. Inspect the repository (`ls`, existing folders, instrument CLIs and their `--help`/READMEs). Show the user which files
   will be touched: `CLAUDE.md` (block between markers), `.claude/settings.json` (FCC hook entries and deny rules).
2. Draft the configuration outside `.fcc/` (the user reviews it): `fcc-setup/project.json` — roles → the project's
   folders, `protected` (canon, decisions, screenplay), `author_notes` (rationale folders hidden from the reviewer) —
   and `fcc-setup/bindings.json` — capability → command entries in the format of
   `references/foundation/fcc-capabilities.md`. Paid capabilities need `entry`, `unit`, `cost`, `requires`, and
   `forbidden_programs` for direct provider CLIs. Never guess a cost: leave a capability unbound and report it.
3. First installation only (no FilmCrewCodex hooks active yet):
   `python3 -I "${CLAUDE_PLUGIN_ROOT}/runtime/fcc.py" init "$CLAUDE_PROJECT_DIR" --project-id <id>
   --project-json fcc-setup/project.json --bindings fcc-setup/bindings.json` (add `--sandbox` only if the owner asked).
   If the project is already initialised, give the user this command to run themselves instead.
4. `python3 -I .fcc/runtime/fcc.py capabilities` — show BOUND / WEAK / MISSING.
5. Tell the owner the two owner-only steps (in their own terminal): `python3 -I .fcc/runtime/fcc.py owner setup` then the
   printed `sudo install … /etc/filmcrewcodex/allowed_signers`; and approval of the exact configuration:
   `owner draft-approval --unit CONFIG --kind config --artifact .fcc/bindings.json --artifact .fcc/project.json
   --statement "…"` followed by `owner sign .fcc/drafts/<APR-…>.json`. Paid operations stay blocked until both exist.
6. `python3 -I .fcc/runtime/fcc.py doctor` — hooks installed, onFailure=block, anchor, configuration status.
7. Tell the user to restart the Claude Code session (hooks and CLAUDE.md load at start).

## Checks and gates
`doctor` must show hooks installed. Anchor REJECTED is expected until the owner finishes step 5; until then no paid
operation can be authorized (fail-closed by design).

## Failure routes
- Settings file is invalid JSON → stop; show the parse error; the owner fixes it (never rewrite it wholesale).
- An earlier FilmCrewCodex block or hook exists → the installer replaces only FilmCrewCodex entries (idempotent).
- Instrument interface unclear → leave unbound; list it as MISSING in the capability report.

## Completion criteria
Installer log shown; configuration drafted and confirmed; capability report shown (bound / missing); doctor run; owner told the
two owner-only commands; user told to restart.

## Carry-forward
Installation never authorizes spend. Unrelated CLAUDE.md text is preserved byte-for-byte outside the FilmCrewCodex block; unrelated settings keys, hooks
and rules are preserved in content (the JSON file is re-serialised, so key order and formatting may change). Uninstall (owner, in a terminal): `python3 -I .fcc/runtime/fcc.py init . --uninstall` (keeps records and state).
