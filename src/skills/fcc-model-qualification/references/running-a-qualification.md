# Running a qualification

**Contents:** Ancestor practice · Triggers · Sizing n · Budget and authorization · Controls · Running · Scoring and
confidence · Stop rules · Accounting · Relation to the vertical slice

## Ancestor practice
Before a shoot, camera departments test camera bodies, lenses and stocks on the production's own looks, faces and
lighting, and re-test when a body, lens series or stock changes `[PK]`. The proposed AI-native competency "Model
Qualification Lead" carries that over: qualify models per project on a fixed set, re-qualify on change, keep dated
cards `[AI; 06 §5 #9]`. Long productions should pin model versions where possible, or plan a mid-show model change
like a camera change: re-qualify identity references and look before resuming `[AI; 06 §1.22]`.

## Triggers
| Trigger | Evidence to record | Scope of the re-run |
|---|---|---|
| New model or provider for this project | binding id, reported version | full subset for the coming shot classes |
| Reported version changed (or provider notice) | old vs new version strings, date | sentinel (QT-IDH + the riskiest passed test); full re-run if either moves |
| Outputs shift with the same version string | two production examples vs the card | sentinel; mark the card `suspect` in notes until done |
| Card expired (`expires` passed) | card id | sentinel, then extend or re-run |
| New shot class in the plan not on the card | shot ids | only the new tests |
| New failure class in production | finding lines, spec judged correct and complete (two attempts, fcc-correction-loop) | the test for that class |

## Sizing n
- n = 1 gives `observed_once`: enough to *reject* a capability for planning ("did not hold once"), not to qualify it.
- Default screening n = 2 per test; n = 3 for capabilities many shots depend on. A rate needs more runs than a
  qualification normally buys; say "2 of 2", never "100 %" `[P1:EXP OS-21]`.
- Larger n only when a decision hinges on it (e.g. choosing between two operations for half the film), and as a
  stated owner choice — this is a camera test, not a research study.

## Budget and authorization
1. Estimate per run from the binding's cost model (rate × duration or per call) and multiply by n and tests.
2. Cap = estimate + a small reserve for infrastructure failures (default ≤ 10 % `[HY]`); no reserve for retries.
3. Draft the plan into `.fcc/drafts/` with the decision needed ("authorize QUAL-<id>: up to N <units>, M attempts,
   valid until <date>"). The owner signs a delegation for the qualification unit; the agent never creates or extends
   it (fcc-authority R-A4).
4. Budget units follow the project's unit policy (credits, money, conversion) `[P1:15 RQ-32]`.
5. Upper-bound estimates before submit, first real price recorded after it `[P1:EXP OS-21]`.

## Controls
- **Known-good**: a fixture/operation combination already qualified or an approved production clip, run through the
  same scoring, so a scoring failure is visible as a scoring failure.
- **Known-bad**: material that must fail the screen (another character's face for identity margin; a planted extra
  person for count; a mistimed take for lip lag). A metric that does not separate the two cannot score the test
  `[P1:15 RQ-14]`; an unseparated negative control is itself a finding about the metric, not about the model.
- **A/B of a technique** (a conditioning guide, a reference layout): same fixtures, one changed variable, both arms
  scored by the same blind scorer. The stick-figure guide case shows why: the trick did not help placement and raised
  extra people `[P1:15 RM-G2]`.

## Running
- Free checks first: fixtures load, hashes match, previs frames render, QC calibration is current.
- Run the first paid item alone and inspect it before submitting the rest (a broken fixture otherwise burns the whole
  batch) `[P1:15 RM-M5]`.
- Every paid run goes through the bound capability and the gate (authorization, locked inputs, budget, attempts,
  consent). "It is only a test" does not bypass the gate.
- After a server or network failure, read the job ledger before resubmitting; never pay twice `[P1:EXP EXP-13-10]`.
- No retries inside a test. A failed run is a data point; a re-run with a changed variable is a new test id.

## Scoring and confidence
- Score D and M first (measurements), then J blind (reviewer sees frames and the one-line intent, not the hypothesis).
- `invalid` when the spec, fixture or tool was at fault — record the finding and re-run after fixing; invalid runs are
  paid and counted in spend but not in the model's result.
- Confidence states per test and per limitation: `observed_once` (n = 1), `repeated` (same result ≥ 2), `measured`
  (calibrated metric with controls, n ≥ 3). Retract a limitation when later evidence contradicts it; keep the
  retraction on the card `[P1:EXP OS-21]`.

## Stop rules
1. Budget cap reached → stop; write the card with remaining tests `not-run`.
2. A blocking result makes dependent tests pointless (identity fails at the typical face size → skip lip tests) →
   stop those; say why.
3. Two `invalid` runs on the same test → stop that test and escalate the tooling or spec problem (fcc-correction-loop).
4. Reserved decisions surface (the only qualifying path needs a creative compromise, consent for a voice, a budget
   increase) → escalation packet to the owner.

## Accounting
- Qualification spend is its own unit (`QUAL/<card-id>`) and its own line in the economics metrics; it is not "waste"
  and not production cost per accepted shot, but it is part of cost per finished minute `[AR]`.
- Record estimate (gate reservation) and actual (instrument ledger, `analytics.spend`) per run on the card.
- Outputs of qualification runs are draft assets. Using one in the film is an ordinary acceptance by the owner.

## Relation to the vertical slice
Qualification tests capabilities in isolation; the vertical slice takes one representative unit through every stage to
an accepted, cut-in shot (fcc-production-economics). Qualify first, then slice; re-slice when the card changes a method
decision `[P1:15 RQ-29]`.
