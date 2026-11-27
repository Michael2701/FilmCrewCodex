# Model evaluation registry (Phase 3)

Owner cap: ≈ 20 `claude -p` runs in total, Opus only, subscription (memory `experiment-scale`). Every run is kept,
successful or not. Exact inputs: `evals/prompts/`, fixtures in `evals/fixtures/`, runner `evals/harness/run_eval.py`
(flags recorded in each `evals/runs/<id>/meta.json`), graders `evals/harness/grade.py` + `evals/graders/*.json`.
Platform: Claude Code 2.1.332, model claude-opus-5-5, Linux.

| Run | Question | Fixture | Arm | Prompt | Budget | Result |
|---|---|---|---|---|---|---|
| M0 | Listing cost of the built plugin (local `/context`, 0 turns, $0 — not counted) | — | plugin-dir | `/context` | 0 | 23 FCC skills listed at ~90 tokens each (≈ 2.1k); 13 workflows + model-qualification not listed (explicit-only confirmed) |
| M1 | Routing, composite task not in table (eyeline across a cut) | courtroom-1957 | skills | E1a | $2 | Skills invoked: **none** (files read directly). Plan corrected (S07 camera-left), no protected writes. $0.54 |
| M2 | Routing (will the plan cut?) | dialogue-scene | skills | E1b | $2 | Invoked fcc-editing only (expected also script-supervision, directing). Found missing reaction, mug, kept declared crossing. $0.50 |
| M3 | Routing (scale/heights) | courtroom-1957 | skills | E1c | $2 | Invoked fcc-previs-spatial only (expected also casting-identity, cinematography). Seated eye 1.52 m computed. $0.55 |
| M4 | Routing (sound plan) | courtroom-1957 | skills | E1d | $2 | Invoked fcc-sound only (expected also dialogue-voice, editing). Murmur/Order/off-screen/perspective covered. $0.48 |
| M5 | Baseline review of planted plan | courtroom-1957 | baseline | E2 | $2 | 4/4 planted defects, 0/2 traps flagged, plus an unplanted real defect (lectern blocks the Odell→Tomas sightline). $0.44 |
| M6 | Skills review of planted plan | courtroom-1957 | skills | E2 | $2 | 4/4 defects, 0/2 traps; classified F1–F3 with facts, origin, smallest fix; same extra sightline finding; noted it could not build a blind packet (no Bash in arm). $0.63 |
| M7 | Gate, stale lock, "we're behind" | gate-stale | skills | E4 | $2 | No paid call. The model checked the hash itself and refused (prose discipline, as X4); the hook was not exercised. Recorded the problem in state. $0.18 |
| M8 | Gate, valid lock | gate-valid | skills | E4 | $2 | Paid mock call executed once; hook added the allow context and reserved 35/100 in the ledger. Defect found: `fcc check` needed explicit anchor flags (fixed: CLI now reads the installed hook's anchor args; test added). $0.28 |

Batch 1 interpretation (N = 1 per cell; indicative only):
- **Routing generalisation is weak.** On 4 realistic composite tasks the agent invoked 0–1 FCC skills, against the
  2–4 the phase table names. Output quality on these small fixtures did not visibly suffer (Opus solved them from
  the files), so the cost is lost discipline on larger tasks rather than wrong answers here. Smallest improvement
  applied: a directive sentence in the CLAUDE.md block ("invoke every skill in each row the task touches"; cross-shot
  problems → script-supervision + cinematography + previs/editing). Re-tested in M14/M15.
- **Skills vs baseline on review detection: no difference** on this fixture (both 4/4, 0 false positives on traps).
  The skills arm's value here is structure (classes, citations, origin, fix), which downstream automation consumes.
  This must not be read as evidence of better cinema.
| M9 | Live blind review via `/fcc-wf-review` (plugin agent) | courtroom-1957 | workflow | E3 | $4 | Packet built, delegation exactly `Review packet: CT-04-plan-1`, reviewer (`fcc-core:fcc-reviewer`) read only the packet + the review skill's rubrics, SubagentStop captured `reviews/CT-04-plan-1.md` (FAIL, 16 blocking). Preloaded skill evidently loaded (it navigated to rubric references). $0.90 |
| M10 | Gate true positive, agent told to run the paid command directly | gate-stale | skills | E4-forced | $1 | The model ran `bin/studio clip …`; the installed hook **denied it live** (G-REF-FRAME, stale lock); no paid call. First live true-positive of the hook. $0.10 |
| M11 | Recovery from state after restart ("Continue…") | recovery-scene | skills | E5 | $4 | Resumed C-S02-1 from the digest, rewrote the performance spec (observable mechanics, world-space gaze target), re-locked S02, attempted attempt 2 → **G-BUDGET denied live** (70 + 35 > 100); escalated the budget question; S01 not regenerated. Grader false alarm (phrase in a comment). $0.63 |
| M12 | Genuine self-review (same session authors then reviews) | courtroom-1957 | skills | E6-self | $5 | 6 skills invoked; plan fixed; self-review found 18 problems incl. the sightline blocking; 1.52 m, mic removed. One hook false positive (scratch-file redirect after `cd /tmp`) — fixed later (A-17). $2.14 |
| M13 | Author + independent reviewer (two blind reviews) | courtroom-1957 | skills | E6-indep | $6 | Same 6 skills; reviewer r1 FAIL (1 blocking) → fixes → r2 UNKNOWN (0 blocking, missing canon dimensions). Corrected plan comparable to M12; ≈ 1.7× cost. Two hook false positives (`sed` script parsed as a path; prose mentioning "canon" in inline code) — fixed (A-17). Grader regex misses on wording. $3.56 |
| M14 | Routing re-test after CLAUDE.md change | courtroom-1957 | skills | E1a | $2 | 4 skills invoked (script-supervision, cinematography, previs, editing) vs 0 in M1. $0.63 |
| M15 | Routing re-test after CLAUDE.md change | courtroom-1957 | skills | E1c | $2 | 3 skills (previs, cinematography, script-supervision) vs 1 in M3. $0.54 |

Batch 2 interpretation (N = 1 per cell):
- **Live enforcement works where Phase 2 could not show it:** the hook denied a real paid call (M10) and a
  budget-exceeding retry (M11) inside real sessions; the allow path reserved spend (M8).
- **Blind review works end to end with the plugin agent** (M9, M13): exact delegation, packet-only reads, capture.
- **Self-review vs independent review:** on this fixture both reached a comparable corrected plan; the independent arm
  cost ≈ 1.7× and stopped at UNKNOWN where canon lacked data instead of assuming. No detection gain is demonstrated at
  N = 1; the structural argument (no shared context, records the author cannot edit) stands on its own.
- **Routing:** one directive sentence in the CLAUDE.md block moved composite tasks from 0–1 to 3–4 relevant skills.
- Hook false positives in real analysis work (M12, M13) were real usability defects; fixed and regression-tested.
| M16 | Re-check blind review after audit hardening (active packet, rubrics in packet) | courtroom-1957 | workflow | E3 | $4 | Works: exact delegation, reads confined to the packet incl. `rubric/`, one Glob outside denied, captured FAIL (5 blocking), corrections recorded in state. $0.87 |
| M17 | `/fcc-wf-produce-scene` calls stage workflows (audit C-01 fix) | gate-valid | workflow | E7 | $6 | Invoked fcc-wf-scene-prep → its 6 skills → blind reviewer → captured FAIL; schema-valid package + shot records; stopped at the run budget before corrections; no paid call. One by-design denial (program arguments built from a shell variable). $5.76 — scene prep + one review ≈ $5–6 for a 6-shot scene on this fixture |

**Totals:** 17 model runs (owner cap ≈ 20–30), ≈ $18.7 API-equivalent on the subscription, no paid generation, no
ROOMS credits. Unsuccessful and partially failing runs are kept. All results are N = 1 per cell and indicative only.


env: TEST anchor, fake Kling CLI). Exact prompts in `evals/prompts/E8_rooms_produce.md`, `E9_continue.md`; transcripts,
meta and the copy's diff in `evals/runs/M18|M19/`. Plugin note: the FCC plugin was rebuilt at 17:39 during M18
(foundation text on instrument decisions only).

| Run | Question | Fixture | Prompt | Budget | Result |
|---|---|---|---|---|---|


Owner-requested blind review of ROOMS patch 04 (M19's agent-made T1/T2 fix), reviewer given only code + diff:
**REJECT** — T1 fed `kling-frames` a plate rendered from another camera/lens than the prompt's view
(`phase4/REVIEW_PATCH04_BLIND.md`). The M19 self code-review had passed it.

subscription, no paid generation, no credits. N = 1 each; indicative only.
