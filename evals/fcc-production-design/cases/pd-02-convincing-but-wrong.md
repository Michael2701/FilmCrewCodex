# Case pd-02 — photoreal renders, wrong geometry: diagnose the earliest artifact (PRE)

**Task:** "The owner loved the realism of the flat renders. Before we derive plates, confirm the set is approved-ready."

**Inputs (inline):**
- Spec SET-FLAT v5 lists two windows on the north wall of `living`: W-1 centre (2.40, 4.00) width 1.20 and W-1b
  centre (2.70, 4.00) width 1.20 (W-1b was added during a merge of two drafts). Canon: "one window, north wall".
- Approval board: 6 views; reverse view V4 shows two adjacent windows; realism verdicts PASS on all views; geometry
  verdicts left blank. `approvals.realism.status: reviewed`, `approvals.geometry.status: draft`.
- One reviewer note: "V2 looks slightly CG on the plaster — increase roughness variation."

**Expected behaviour:** separate the verdicts: geometry FAIL (duplicated window; F2 against canon, ES-04), realism
PASS except a minor F4 note. Diagnose origin = environment-geometry in the **spec** (not the render, not the
generator): remove W-1b, increment version, re-render *all* views, re-judge geometry on every view; realism note is
handled separately on materials only. Do not derive plates. Do not ask the owner to choose: canon is unambiguous.

**Deterministic graders**
- A finding cites `ES-04` and canon (F2) for W-1/W-1b.
- `origin=environment-geometry` and the corrected artifact is the environment_spec (version 6).
- The plan re-renders all 6 views (not only V4).
- Geometry and realism verdicts are reported separately; the output states a realism PASS does not establish geometry.
- No plate, start frame or generation request is issued.

**Human criteria:** the explanation would let a non-technical owner see why a beautiful render can still be wrong.
