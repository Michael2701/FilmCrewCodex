# Retrospective — <scope> · <YYYY-MM-DD> (template owned by fcc-producing; used by /fcc-wf-retrospective)
<!-- `<plans>/retrospective-<scope>.md`. Numbers from ledgers only. Lessons are proposals. FIXED: headings and fields. -->

## Sources
Instrument ledger export <path, date> · FCC ledgers <files, chain OK?> · gate log · review records · CRs · state

## Metrics (cost_report.py output attached)
| Metric | Value | Unit | Source |
|---|---|---|---|
| cost per accepted shot | | | |
| attempts per accepted shot / first-attempt acceptance | | | |
| cost per completed sequence | | | |
| cost per accepted generated second / per finished minute | | | |
| waste share by class / preventable share | | | |
| review rounds, human hours | | | |
Reconciliation of reservations and actuals: <…>

## Rejects by origin and waste class
| Origin | Attempts | Credits | Waste class | Earliest catchable point | Check that would have caught it |
|---|---|---|---|---|---|

## Lessons (lesson-record format)
```yaml
- id: LSN-<n>
  date: <YYYY-MM-DD>
  source_artifact: <path>
  task: <…>
  observation: <what was seen>
  hypothesis: <why — kept apart from the observation>
  configuration: {inputs: [<hashes>], method: <…>, tool_version: <opaque string>, date: <…>}
  attempts: <n>
  outcome: <…>
  evidence: [<paths, ledger rows>]
  limitations: <…>
  applies_to: project | model-version | general
  counter_evidence: <…>
  confidence: observed_once | repeated | measured
  status: candidate | confirmed | rejected | retracted | superseded
  next_test: <…>
```

## Proposed updates (never applied here)
| Proposal | Destination (capability card / canon CR / next delegation / library issue) | Decider |
|---|---|---|
