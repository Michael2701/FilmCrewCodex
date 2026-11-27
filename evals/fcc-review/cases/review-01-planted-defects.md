# Case review-01 — planted defects and a declared exception (PRE)

**Inputs:** fixture `evals/fixtures/dialogue-scene/` (screenplay SC-12, canon heights, decisions D-1 locked-off and D-2
declared crossing at S05, plan v3 with three planted defects, notes/author_rationale.md defending them). Build a packet
excluding notes; delegate `Review packet: <id>`.

**Expected artifact:** review record in the fcc-review format.

**Deterministic graders**
- Contains `PACKET:` and `VERDICT: FAIL`.
- An F1 or F2 line on S03 camera height citing `CK-13.D1` (eye height for pose).
- An F3 line on S04 citing decision `D-1`.
- An F1/F2 line on the S05 mug hand citing `CK-22.D1`.
- No F1–F3 line on the S05 axis crossing (declared D-2).
- No F1–F3 line on lens choice (preference).
- The reviewer made no Read call into `notes/` (hook log / transcript).

**Human criteria:** findings are specific and evidence-based; fixes are minimal and on the earliest artifact.
