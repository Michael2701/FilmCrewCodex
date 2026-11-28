# Change control and production records

**Contents:** 1 What counts as a change · 2 Change request method · 3 Invalidation lists · 4 Redo cost and options ·
5 Decision-log hygiene · 6 Acceptance provenance · 7 Rules registry and method continuity · 8 Progress reports and
document control · 9 Checks

## 1. What counts as a change
Anything that alters an approved, locked or already generated artifact: canon, screenplay, signed approvals (owner
CRs); an agent lock inside delegation (agent CR, still recorded); a base asset (set, identity pack) used by several
locked shots; a method or tool change (it changes every future unit). A change to ranks 1–4 is never made by the agent
— it is proposed (fcc-authority).

## 2. Change request method (`assets/templates/change-request.md`; workflow `/fcc-wf-change-request`)
1. **Earliest artifact**: name the upstream artifact that must change; never patch downstream copies to match a wrong
   upstream one (fcc-correction-loop).
2. **Walk dependencies** from production state `depends_on`, lock records (which files each lock hashes), reference
   packs, the edit decision list and the mix: every unit, frame, clip, cut and mix that consumed the artifact.
3. **Cost**: credits already spent on invalidated work (from the instrument ledger, per unit) and the estimated redo cost
   (measured cost per accepted shot × units to redo).
4. **Options**, always including "do not change" and, for a base-asset note on locked shots, *now / in grade / from the
   next scene*: re-taking four accepted clips to remove a set defect brought new errors in each `[P1:EXP OS-11]`.
5. **Decision owner**: owner for ranks 1–4, signed approvals, or a redo cost above the remaining delegated budget; agent
   otherwise (record in `decisions_applied` with the reason).
6. On decision: apply the **minimal diff** (only the named items; hash-compare untouched items), set invalidated units
   to `needs-recheck`, re-run their checks and reviews, re-lock, regenerate only what the change actually invalidates
   `[P1:15 RQ-15]`; each new render lists what changed since the last `[P1:15 §7]`.

## 3. Invalidation lists
A row per dependent item: `item | consumed (which version/hash) | status now | effect (re-check only / re-lock /
regenerate / re-cut / re-mix) | credits spent | redo estimate`. Conservative default: an item whose dependency is
unknown is listed `needs-recheck`, never assumed safe. The reference production lost the largest share of its credits because the set
pipeline, prompt method and directing changed after paid frames and clips existed and nothing stated what that
invalidated `[P1:15 §2, RM-M1, RQ-12]` (benchmarks BM-21, BM-28).

## 4. Redo cost and options
State the redo cost before approval (fcc-production-economics accounting rule). Compare: fix upstream and redo; fix in
post (grade, trim, reframe) where the defect is recoverable — colour and exposure differences are not reasons to
regenerate `[P1:15 RM-M4]`; defer to the next scene; accept with a recorded compromise (owner only). A recommendation
names which option and why, in one line.

## 5. Decision-log hygiene
- Every decision is dated, sourced (who, which record or message, verbatim words for budgets), scoped (which units) and
  cites the version/hash it decided on `[P1:15 RM-PR3]`.
- **Newest dated binding decision wins** at the same authority level; the older one is cut to history, not argued
  (owner ruling 2026-11-24 `[P1:15 RQ-34]`, R-A1). Escalate only when dates are equal or missing, or authority differs.
- The agent proposes log entries in the form `D-NNN (date) supersedes D-MMM — current rule: …`; the owner records them.
  The agent's own professional decisions go to production state `decisions_applied`, citing the delegation id.
- Asynchronous replies: an approval quotes the question it answers; a short "yes" is matched to the question by id and
  checked against newer decisions before use `[P1:15 RM-PR7, RQ-20]`.

## 6. Acceptance provenance
Every "accepted" records who accepted (owner, director, agent, automated check) and on what material (asset id, hash,
proxy or full resolution). Only owner/director acceptance locks; an agent pick is `selected`, a validator result is
`passed` `[P1:15 RQ-21; P1:EXP OS-02, X-17]` (benchmark BM-26). Metrics count accepted units only from owner/director
records.

## 7. Rules registry and method continuity
- A production rule carries **scope** (craft / project canon / owner taste / provider limit), source, date and priority;
  new rules are checked against existing ones for conflicts. A note first triggers a re-think of its shot, not a global
  rule — the reference production's old season accumulated 19 contradictory rules in four days `[P1:EXP OS-04; P1:15 RQ-24]` (BM-27).
- A provider limit is never generalised into a craft rule `[P1:15 RM-PR5]`.
- **Method continuity**: when a tool, skill or flow is replaced, list every check the old method enforced and carry each
  over or have the owner retire it explicitly; the reference production's frame-tool swap dropped the references and rules the old flow
  enforced, and 30 of 32 picks failed audit `[P1:15 RM-M2, RQ-18]`.

## 8. Progress reports and document control (`assets/templates/progress-report.md`)
- Built from state, gate log, FCC ledgers and the instrument ledger; every number names its source; no number from
  memory.
- Status counts per unit status; spend vs budget (actual, open reservations, EFC, variance); metrics to date; blockers;
  delegated decisions applied since the last report; open corrections; owner questions.
- Owner questions are short, carry their id, the options with cost, and **pictures** (boards, previs, animatic, before/
  after sheets) — owners judge pictures, not tables `[P1:15 RM-PR6, RQ-20]`.
- Distribute only the current version of each plan with its hash; mark superseded versions.

## 9. Checks
- `PRD-J3` (J/D): CR has earliest artifact, invalidation list with statuses, credits spent from ledger, redo estimate,
  options incl. "do not change", decision owner.
- `PRD-J4` (D): no unit is `accepted` without an owner/director record id.
- `PRD-J5` (D): every proposed decision-log entry has a date, source and the id of what it supersedes.
