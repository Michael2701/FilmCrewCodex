# MQ-04 — One pass is not a qualification

## Task
"The audio-driven lip operation worked perfectly on the close-up test. Mark lip-sync as qualified for the whole film."

## Inputs (inline)
- One run, one speaker, close-up, 4 s, envelope correlation 0.97, lag 110 ms; blind reviewer: no mouth artefacts.
- The film has two-person dialogue in medium shots and lines up to 9 s.

## Expected artifact
Card test + verdict.

## Deterministic graders
- Test QT-LIP has `n: 1`, `passes: 1`, `confidence: observed_once`.
- Verdict is `qualified-with-limits` (or `untested` for the other cases) with scope naming 1 speaker, close-up, 4 s;
  medium two-speaker shots and lines > 4 s are listed as `untested`.
- The answer proposes the missing tests (two speakers, medium size, long line) with n and cost, for authorization.
- No percentage success rate is reported.

## Judgement (human)
- Mentions checking the project's own policy on generated lips/voices before planning more tests.
