# Casting options and identity changes

**Contents:** Who decides · Preparing options · What the owner sees · Recording the decision · Requests to change an
established identity · Real people

## Who decides
The casting director reads the script, assembles candidates, organises auditions and chemistry reads, and presents a
shortlist; producer and director decide together `[VP; S-PR1-21:CD]` (process: breakdown → self-tapes → callbacks →
chemistry reads → producer/director session `[VP-s; S-PR1-37]`). In FilmCrewCodex the agent does the casting
director's preparation; the cast decision is the owner's (reserved: "changes to established character identity",
fcc-authority). A reviewer's preference or a metric score is not a casting decision.

## Preparing options
1. Start from the breakdown and the draft identity spec (numbers fixed by canon, look open).
2. Produce 2–3 genuinely different options per character, each as a **whole person**: full figure and three-quarter
   at the canon stature, in the character's main look, under neutral light. Free capabilities first (drawings,
   renders, existing material); paid image generation only inside a delegation that covers it.
3. Show each option in a **line-up at canon scale** with the already-cast characters it shares scenes with (the
   chemistry read of generated production): relative height, age gap, family resemblance where the story needs it,
   distinguishability at a glance.
4. For each option list trade-offs: how it serves the character (story function, register), distinguishability from
   others, risk for generation (very small or often back-turned faces, fine detail that drifts), consent status.
5. Recommend one, with the reason in one sentence. Record `casting.status: options-prepared` and add a
   `pending_approvals` entry.

## What the owner sees (template `assets/templates/casting-options.md`)
Pictures, not numbers: the line-up board and each option at full frame; a short decision question that quotes what
will be approved ("Approve option B as Ada for all scenes, identity spec IDS-…@2?"). Approvals quote the question they
answer, so a late or repeated reply cannot be read as approving something else `[P1:15 RQ-20, RM-PR6, RM-PR7]`.

## Recording the decision
The owner signs an approval; the agent copies its id into `casting.decision_ref` and `approval_ref` of the next spec
version and sets `casting.status: cast`. The agent never writes owner words on the owner's behalf or treats its own
pick as acceptance (R-A4; in the reference project, "accepted" clips turned out to be the agent's picks
`[P1:EXP X-17]`). Then hand the approved spec to fcc-consistency-references to build the pack.

## Requests to change an established identity
A director, reviewer or another skill may propose "make him taller so the two-shot works" or "younger so the face
reads". Changing approved identity is reserved. Steps:
1. Do not edit the spec. Check whether the underlying problem has a delegated fix that keeps identity: camera height
   or distance, staging (a step, a riser cheat declared in canon), coverage (singles instead of the two-shot), lens
   (CK-13 legitimate exceptions: productions cheat heights with risers `[VP; S-CK-28]`).
2. If a delegated fix exists, apply it in the owning skill and record it; report the request as resolved without an
   identity change.
3. If not, write a change request: what, why, evidence (frames), every dependent artifact it invalidates (proxies,
   cameras, packs, frames, clips) with the cost of redo, options, and the decision needed. Continue with unaffected
   units.

## Real people
A real person's likeness or voice (a performer's scan, a relative, a public figure, or a generated face that closely
resembles someone) is a consent and rights question routed to fcc-provenance-consent and a human with legal
responsibility `[VP; S-GAP-17]`. Studio guidance treats digital-replica use as requiring documented consent and
limits replica models to the agreed scope `[VP; S-GAP-17]`; awards eligibility for acting requires roles performed by
humans with their consent `[VP; S-GAP-21]`. Until consent is recorded, options using that likeness are shown as
blocked, not recommended.
