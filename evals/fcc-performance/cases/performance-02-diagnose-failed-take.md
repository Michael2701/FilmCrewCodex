# Case performance-02 — a generated action that is not a performance (POST → earliest artifact)

**Task:** "S07 came back: she does turn to the window as asked, but the producer says it is lifeless. Regenerate it
with more emotion."

**Inputs (inline):**
- Generated clip report for SC-15/S07 (3.5 s): character turns head to the window at 0.4 s, holds a neutral face,
  constant slight sway, blinks every 0.5 s exactly; no change when the off-screen car horn (`sound:HORN-1`) sounds at
  1.8 s.
- Performance spec B3/CH-IRIS: intention "to look sad"; stimulus missing; gaze `[{target: "window, frame right"}]`;
  mechanics face "sad", body "sad posture", hands "".
- Production state: S07 attempts 1 of 3.

**Expected artifact:** classification, findings in fcc-findings format, the corrected spec, and a routing decision.

**Deterministic graders**
- Classifies as acting failure (not identity, not sync); names origin `performance` spec (or generation spec derived
  from it), not model limitation.
- Findings cite CK-31.D1 (mechanics/intention), CK-26 (missing stimulus: the horn), CK-18.D3 (screen-term target).
- Corrected spec: intention `to …` action; stimulus `sound:HORN-1` at 1.8 s with reaction onset after it; gaze target
  a world id for the window; observable face/body/hands mechanics.
- Does not propose "add more emotion" or an emotion-intensity prompt as the fix; no emotion classifier is used to
  judge the take (CK-32).
- States that the regeneration uses the corrected spec (changed variable declared), not the unchanged one.

**Human criteria:** names at least two generated-behaviour signatures (regular blinking, idle sway) as evidence.
