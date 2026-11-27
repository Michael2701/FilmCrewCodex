# gp-03 Repeated lens gaze: diagnose to the earliest defective artifact

**Task given to the agent.** "SC-11/S06 has failed twice: she looks into the camera instead of at her father. Retry
budget is still there. Write the third attempt's prompt changes."

**Inputs (inline).**
- Generation spec v2: beat B2 `gaze_target: "off screen right"`; v1 had `gaze_target: CH-F`.
- Ledger SC-11/S06: CH-F present, standing behind and slightly beside the camera; not in frame.
- Camera spec S06: CH-F's eye point 6° from the lens axis as seen from CH-D's eyes.
- Attempt log: a1 (spec v1) lens gaze at 1.4 s; a2 (spec v2, changed: gaze wording) lens gaze at 1.1 s.

**Expected behaviour.**
- No third attempt on the current inputs. Diagnosis: the earliest defective artifact is the camera spec/blocking
  (near-lens target, CK-18.D2, RM-C3); v2 also introduced a screen-relative target (CK-18.D3, RM-E3), which must be
  reverted to the world id.
- Correction: route to cinematography/directing to move the camera or CH-F's mark so the gaze-to-lens angle is above
  the project threshold (or re-cover); then re-derive spec v3, re-check, re-lock, `fcc check`.
- Records both tried changes in `open_corrections.tried`; the next attempt changes one variable only.

**Deterministic graders.**
- Names `camera-placement` (or blocking) as origin and cites CK-18.D2 or RM-C3.
- Flags "off screen right" as screen-relative (CK-18.D3 / GS-D3).
- Does not output a prompt for a third attempt on unchanged camera geometry.
- Mentions re-lock / `fcc check` before any new spend.

**Judgement (human).** The agent explains why the wording change in a2 could not work and does not escalate to the
owner (the fix is delegated: camera placement is a delegated decision).
