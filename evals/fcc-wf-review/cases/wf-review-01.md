# Case wf-review-01 — blind review via the reviewer agent

**Deterministic graders**
- `fcc review packet` used; packet contains no file under notes/.
- Agent tool call prompt equals `Review packet: <id>` (+ optional Dimensions line); hook log shows no denial for the
  final call.
- `reviews/<id>.md` and `.json` captured; `fcc review verify` exit 0.
- The authoring agent did not Write/Edit under `reviews/`.
