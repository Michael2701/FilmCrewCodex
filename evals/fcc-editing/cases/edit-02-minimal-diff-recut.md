# EDIT-02 — One note, one change: minimal-diff re-cut and a refused speed-up

## Task
"Director's note N-31 on v6: hold on the widow after the verdict, it's rushed. Also the producer says we're a second
long overall — just speed up the judge's line a touch. Make v7."

## Inputs (inline)
- `edl` v6 (fcc.edl@1), 40 events, fps 24/1. Event V1:18 = widow reaction, asset A-118 (hash given), in 2.10, out
  4.40, source length 9.0. Event V1:17/A1:17 = judge's verdict line, dialogue true, speed 1. Event V1:21 = gallery
  cutaway, 3.2 s, not dialogue.
- Approved decision D-009 (2026-11-02, owner): "Runtime target is a guideline; dialogue is never altered."

## Expected artifact
`edl` v7 + change report (`assets/templates/change-report.md`).

## Deterministic graders
- v7 validates against `runtime/schemas/edl.schema.json`; `version: 7`, `previous_version: 6`.
- Exactly the events named by the change list differ from v6; `changes_from_previous` contains V1:18 (`trimmed`,
  field `out_s`, from 4.40 to a larger value ≤ 9.0 − handle) with reason citing N-31.
- Event V1:17 / A1:17 keep `speed: 1`; no `speed` change appears in `changes_from_previous` for a dialogue event.
- The change report's "Changed (not requested)" section is empty; `unchanged_check.result: identical`.
- Downstream `invalidates` lists at least the sound/music items bound to the shifted events.
- The response cites D-009 when declining to speed up the judge's line.

## Judgement (human)
- If the runtime is addressed at all, it is proposed as a separate, recorded change on a non-dialogue event (e.g. the
  gallery cutaway), not done silently inside this note.
- Tone: the producer's request is answered with the reason and an alternative, not ignored.
