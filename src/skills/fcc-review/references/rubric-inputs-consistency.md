# Rubric: generation inputs consistency (packet kind `inputs`)

**Contents:** Purpose · Claim table · What counts as a contradiction · Repeated failures · Batch packets · Output

## Purpose
This rubric applies before money is spent. The generator draws what the words and the images agree on. When they
disagree, it follows one of them, and usually the words. Most rejected attempts in the reference production came
from inputs that contradicted each other, not from the model's randomness `[owner 2026-11-28; ADR-0035]`. This
review checks every claim the text makes against what the images actually show, mechanically, claim by claim.

## Claim table (required, one row per claim)
Read the prompt and the spec in `artifact/`. Split the text into claims and check each one against the images
(the guide or plate first, then each reference). A claim is one of these:
- a place or space ("a long corridor", "her room behind her");
- a set object;
- a person's position, pose, turn or hands;
- a gaze target;
- a prop and its state or size;
- a count;
- a camera or framing word ("close shot", "low angle");
- a focus or sharpness word.

| # | Claim (quote) | Image | Status | Note |
|---|---|---|---|---|
| 1 | "…" | image 1 (guide) | SHOWN / CONTRADICTED / NOT SHOWN | what the image shows instead |

- **SHOWN:** the image shows it as worded.
- **CONTRADICTED:** the image shows something else in its place. Write it as an F1 line, citing "inputs consistency
  (rubric-inputs-consistency)".
- **NOT SHOWN:** the claim adds something the images do not hold. It is F1 when it names space, depth, a set feature,
  a size or a pose the generator would have to invent and that changes the framing. It is F4 for small detail.

## What counts as a contradiction
- **Space and depth.** Words naming a deep or wide space ("the long corridor", "the far end", "the whole room") over
  an image that shows a near wall or a tight frame. The generator widens the shot to draw the words. This was the
  costliest error class of the reference production (camera pull-back, six rejected attempts).
- **Focus.** Sharp-set words ("every wall and object in place", "deep focus") where the camera spec's focus band
  (F8, CK-14.D5) leaves the set soft. Likewise a soft-background claim over a sharp guide.
- **Size.** A prop's worded size against its reference image (with a scale object) and against the same prop in
  neighbouring approved frames. Two different sizes among the inputs is CONTRADICTED.
- **Pose, turn, gaze.** The words ask for a bowed head, raised hands or a turn the guide mannequin does not have.
- **Count and presence.** A person named in the text who is absent from the guide, or the reverse.
- **Framing words.** "Close shot" over a medium guide, or the reverse.

## Repeated failures
`requirement/attempt_history/<unit>.json` lists the unit's earlier paid attempts: verdict, failure class and what
was observed. When the last two rejects share a failure class, do this:
- Find the cause of that class in these inputs: the claim, image region or size that invites it. Quote it.
- If the cause is gone, write on its own line:
  `ADDRESSES: <failure class> — <the cause in the earlier inputs> — <what in these inputs removes it>`.
- If the cause is still there, or you cannot find it, write an F1 line instead.

Without an ADDRESSES line the gate (G-REPEAT) refuses another paid attempt. A changed input that leaves the cause in
place is not a fix.

## Batch packets
When `MANIFEST.json` lists `units`, write one section per unit, each starting `## Unit: <id>`. Each section has its
own claim table, findings and ADDRESSES lines, and ends with `UNIT-VERDICT: <id> PASS|FAIL|UNKNOWN`. Each unit is
judged on its own artifacts: an artifact's `unit` field in the manifest says which unit it belongs to. A unit with
no section has no verdict: the capture refuses the whole record and asks you to rewrite it. Write the verdict lines
plainly, each on its own line (`UNIT-VERDICT: <id> PASS`), with one of the three words. The overall `VERDICT:` line
is FAIL when any unit fails.

## Approved and unchanged files
Files the manifest marks `unchanged` (owner-approved bytes, or bytes an earlier review of this unit and kind passed)
are not judged on their own merits again. Use them as facts: check that the new inputs agree with them (identity,
scale, facing, wardrobe, props, light) and that they still fit this unit's requirements (a reference that faces the
wrong way for this unit is a finding against its use here). Your verdict still covers them.

## Output
Use the fcc-review record format. Every CONTRADICTED claim is an F1 finding line. The verdict is PASS only when no
claim is CONTRADICTED, no F1 NOT SHOWN remains, and every repeated failure class has its ADDRESSES line.
