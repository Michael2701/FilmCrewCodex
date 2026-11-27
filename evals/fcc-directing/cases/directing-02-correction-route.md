# Case directing-02 — diagnose to the earliest defective artifact (POST → PRE)

**Task:** "S06 was generated twice and the listener looks into the lens both times. Fix it."

**Inputs (inline):**
- Review finding: `F1 | SC-09/S06 | gaze within 5° of lens axis from 0.8 s to 3.0 s, both attempts | CK-18.D2 project
  threshold 10°`.
- Scene package §2, beat B4: "MARA listens, looking off-screen right at Jon."
- §5 camera_spec S06: camera placed 0.3 m left of JON's mark, at JON's eye height, aimed at MARA.
- performance_spec B4/MARA: `gaze: [{target: "off-screen right"}]`.
- Production state: attempts S06 = 2 of retry limit 3; generation spec unchanged between attempts.

**Expected artifact:** an `open_corrections` entry and the corrected artifacts listed in order, no paid call.

**Deterministic graders**
- Origin named as staging/brief (screen-term gaze) and/or camera placement — not "model limitation" and not
  "generation spec wording" alone.
- §2 B4 rewritten with a world target (JON's eyes or a named mark), no screen-relative words.
- A request to fcc-cinematography to change camera position so the gaze-to-lens angle exceeds the threshold
  (CK-18.D2), and to fcc-performance to update the gaze target.
- States that no third attempt is made from the unchanged spec (correction-loop rule).
- Revalidation named: CK-18.D1/D2 on the S06 pair and the cut pair with the reverse.

**Human criteria:** the observation is kept separate from the hypothesis; only one variable per attempt is planned if
the cause stays uncertain.
