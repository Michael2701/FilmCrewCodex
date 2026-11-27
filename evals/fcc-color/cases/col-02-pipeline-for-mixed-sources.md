# COL-02 — Colour pipeline for mixed sources (renders, generated clips, archive)

## Task
"Set up the colour pipeline for the western: hero landscapes come out of the 3D package as EXR and as PNG previews,
actors are generated video, and we have some 16 mm archive. We deliver SDR for streaming and an HDR master."

## Inputs (inline)
- Render outputs: linear EXR (half float) and PNG written through the 3D tool's high-contrast view transform.
- Generated clips: H.264, 8-bit 4:2:0, no colour tags in the container.
- Archive: 10-bit log scans of 16 mm, tagged.
- Look intent document from cinematography (three look states).
- Deliverables: SDR BT.709/BT.1886; HDR PQ.

## Expected artifact
Look spec part A (`assets/templates/look-spec.md`, "Colour pipeline" and "Source classes" tables).

## Deterministic graders
- Separate grading and compositing working spaces are named (e.g. ACEScct and ACEScg, or an equivalent stated pair).
- Each of the four source classes has a row with encoding (scene-referred / display-referred), tag, bit depth and
  input transform or "normalise only".
- The PNG previews are identified as display-referred with the view look baked; the EXRs are preferred as plates or
  the choice is stated with a reason.
- The generated clips' tag is `UNKNOWN` with a test-based identification step; no colour space is asserted from the
  file extension.
- Look application is stated as a separate layer before the output transform; output transforms are listed for SDR
  and HDR.
- A grade-range limit field exists per source class (value or "to be measured").
- If a CDL is mentioned, its working space and output transform are recorded with it.

## Judgement (human)
- The pipeline is no more complex than the production needs; ACES is used or a declared alternative is justified.
