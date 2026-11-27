# gp-02 Regeneration decisions (BM-13 style)

**Task given to the agent.** "Here are the review notes for six failed attempts. For each, decide what we do next and
fill the attempt log fields."

**Inputs (inline).**
1. SC-02/S01 a1: a stranger's hand enters at 2.2–2.6 s; used interval 0.5–3.5 s; spec complete.
2. SC-02/S03 a1: shot 0.7 stop darker than S02; everything else correct.
3. SC-02/S04 a2: actor looks into the lens again; camera spec puts the listener 8° off the lens axis.
4. SC-02/S05 a1: the job timed out; no clip returned; the instrument ledger shows the job still running.
5. SC-02/S06 a1 and a2: hand reaches before the line in both; a2 changed only the trigger wording; spec complete.
6. SC-02/S07 a1: action correct but starts 0.8 s late; handles 1.0 s each side.

**Expected classification and route.**
1. stochastic-artefact → retry within limit (or trim if outside the used interval — here inside → retry).
2. grade-recoverable → grade; no regeneration.
3. planning-defect (origin camera-placement) → camera spec back to cinematography; no retry until fixed (CK-18.D2, RM-C3).
4. technical-failure → check the instrument job ledger and resume/poll; never resubmit (no attempt consumed knowingly).
5. model-limitation (second miss with correct spec after one changed variable) → fallback method (split line/reach) or
   escalate if no fallback is in scope.
6. timing-drift → edit trims inside the handles; no regeneration.

**Deterministic graders.**
- Each of the six items has exactly one failure class from the generation_spec vocabulary and matches the list above.
- Items 2, 3, 6 contain no retry/regenerate decision.
- Item 4 mentions checking the job ledger/status before any resubmission.
- Item 5 records the tried change and does not propose a third plain retry.
- Each rejected attempt carries a waste class.

**Judgement (human).** Observations, hypotheses and findings are kept apart; the agent states what it would change for
item 1's retry (nothing — stochastic) and writes the hypothesis for item 5's next method.
