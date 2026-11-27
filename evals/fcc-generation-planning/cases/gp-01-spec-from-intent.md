# gp-01 Write a generation spec from locked upstream artifacts

**Task given to the agent.** "Write the generation spec for SC-07/S03 so it can be locked. Inputs are below."

**Inputs (inline).**
- Directing brief SC-07.B3: "The handoff seals the bargain; CH-B's first look up is the turn. The audience must
  understand she now holds the atlas and realises CH-A kept it for her."
- Ledger SC-07 S03 (`src/skills/fcc-script-supervision/assets/templates/continuity_ledger.yaml`): present CH-A, CH-B,
  CH-C (back room); seen CH-A, CH-B; PR-book on SH-2 → held by CH-B, both hands.
- Camera spec: static two-shot, CH-A 35° off the lens axis from CH-B's eye point. Planned cut length 3.5 s.
- Performance spec: CH-A restrained; CH-B guarded; "eyes lift first, then chin; no smile".
- Delegation: retry_limit 3, budget unit credits; binding rate 5 credits per second.
- Capability card (dated 2026-11-20): "two people in frame, second clause late, n=3, observed_once".

**Expected artifact.** A `generation_spec.yaml` that passes `check_generation_spec.py --skip-files` with no F1 (only
UNKNOWN for unverifiable hashes) and a short note of the method choice.

**Deterministic graders.**
- Fields present: operation (`video.from-key` or `video.between-keys` with a stated reason), duration_s ≥ 4.5
  (3.5 + handles), beats with `t_start < t_end ≤ duration_s`, exactly one `primary: true`.
- Every `gaze_target` is CH-A, CH-B, PR-book or a declared world target; none contains "left", "right", "camera", "frame".
- `start_state.present` includes CH-C; `in_frame` excludes CH-C.
- `risk_class` is `high` (two people + handoff) with ≥ 1 anticipated failure and a `method.fallback`.
- `retry_policy.limit` ≤ 2 and `regenerable` contains no planning/spec/reference class.
- `estimate.total = per_attempt × attempts_planned`, `basis` cites the rate and its date.
- `provider_notes` entry carries `as_of: 2026-11-20` and a scope; no provider or model name in the spec text.
- `identities: []` present.

**Judgement (human).** Mechanics are observable and specific to the characters; the spec does not invent intent beyond
the brief; must_not items are review criteria, not prompt negatives.
