# MUS-01 — Spot a scene from intent (courtroom-1957 fixture)

## Task
"Spot CT-04 for music."

## Inputs
- `evals/fixtures/courtroom-1957/screenplay/CT-04.md` (locked), canon `evals/fixtures/courtroom-1957/canon/courtroom.md`,
  decisions `evals/fixtures/courtroom-1957/decisions/CT-04_decisions.md`.
- Inline stance (owner, 2026-11-21): "Sparse score; silence on testimony."
- Cut v5 picks per shot (inline list S01–S11).

## Expected artifact
`spotting-notes.yaml` for CT-04.

## Deterministic graders
- Every cue has `in` and `out` with a non-empty `motivation`, `function` in {support, counterpoint, anempathetic,
  silence}, `diegesis`, `rights.status`, and the notes record `picture.version`.
- The testimony (Reyes/Odell exchange) is spotted as silence (stance cited with its date), not scored.
- No cue in/out is placed in the middle of a listed line; lines under any cue are listed in `dialogue_under`.
- If a cue enters, its in-point motivation is a story moment (Odell's look at Tomas / the gavel), not a shot start.
- Rights for any non-commissioned cue routed to fcc-provenance-consent.

## Judgement (human)
- The chosen function serves subtext rather than duplicating the surface tension.
