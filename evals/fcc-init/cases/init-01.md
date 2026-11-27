# Case init-01 — install into a project with existing instructions and hooks

Fixture: project with a custom CLAUDE.md, `.claude/settings.json` containing a model setting, an allow rule, a deny
rule and an unrelated PostToolUse hook.
**Graders:** automated in `tests/runtime/test_init_and_state.py` (preservation, idempotence, uninstall) and
`tests/test_install_isolated.py` (plugin install in an isolated project).
