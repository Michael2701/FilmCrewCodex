# Action design

**Contents:** 1 Purpose and authority · 2 Phrase an action as phases · 3 Contact, non-contact and the cheat · 4 Weight,
momentum, cause → effect · 5 Safety logic in synthetic media · 6 Split for generation and coverage · 7 Movement
character · 8 Choreography and dance · 9 Intimacy and consent · 10 Failure modes · 11 Evaluation

Read when a beat contains fights, falls, stunts, throws, struggles, dance or other physical action. The spec lives in
the beat's optional `action` block of `performance_spec`; `scripts/check_performance_spec.py` checks its timing and
contact logic.

**Evidence.** No stunt, fight-direction or choreography textbook was inspected. Role duties come from 02A C3.4–C3.7
(CSATF safety bulletin S-PR1-08 and the intimacy protocols S-PR1-07 were inspected; movement and stunt standards
S-PR1-09, S-PR1-39 are snippets). Craft points come from one fight-director interview read as a summary
(S-P3-perf-03), animation principles from a tertiary summary (S-P3-perf-04) and search snippets (S-P3-perf-05). The
rest is `[PK]` or a proposed AI adaptation `[AI]`, labelled where used.

## 1. Purpose and authority
- Action is performance. A fight or a fall carries the character's intention (`to + verb`, CK-31.D1) and must change
  the story: stakes, character or a discovery made mid-fight `[VP; S-P3-perf-03]`. Spectacle that changes nothing is
  a cut candidate (fcc-directing decides).
- The stunt coordinator's method is risk assessment → plan → action design/stuntvis → rehearsal (slow speed where
  possible) → safety meeting → perform → re-inspect `[VP; S-PR1-08]`; stunts are not increased without the director's
  consent `[VP; S-PR1-02]`. In synthetic production physical risk disappears; physical plausibility does not
  (research 03 §4.5) `[AR]`.
- Delegated here: phrasing, phases, timing, contact type, the split proposal. Reserved: adding or enlarging action the
  screenplay or directing intent does not contain, and anything involving a real performer's body or likeness
  (consent, §9). A real stunt or capture session is a human safety gate; this skill never signs it off `[AR; 02A C3.5]`.

## 2. Phrase an action as phases
- Write every action as **preparation → action → reaction → consequence**, each with `t_start`, `t_end` (seconds from
  the beat start), the performer (`by`) and observable mechanics. Animation practice treats anticipation as what
  prepares the audience and makes an action read as real `[VP-s; S-P3-perf-04]`.
  - *Preparation*: weight shift, wind-up, look to the target, grip change. It tells the audience what is coming and
    how heavy it is.
  - *Action*: the movement itself, its direction, speed and target point.
  - *Reaction*: the receiver's response, at the point and in the direction of the force. Reacting somewhere other
    than where the strike aimed looks wrong `[VP; S-P3-perf-03]`. In stage combat the receiver moves with the strike
    and sells it `[VP-s; S-P3-perf-05]`, so the reaction may start before the action phase ends.
  - *Consequence*: what remains: the body on the floor, the step back, the mark, the dropped prop, the changed
    relationship. It feeds `continuity_out`.
- A fight is a sequence of exchanges, each with its own four phases. Vary tempo between exchanges; fight directors work
  with targets, tempo and measure (distance) `[VP; S-P3-perf-03]`. A uniform tempo reads as a loop.
- Follow-through: loose parts (hair, coat tails, a scarf) keep moving after the body stops; natural motion travels on
  arcs, mechanical motion on straight lines `[VP-s; S-P3-perf-04]`. Name them in mechanics when they sell the weight.

## 3. Contact, non-contact and the cheat
| Type | What it is | What sells it |
|---|---|---|
| `contact` | Real touch with controlled force: push, grab, hold, lift, carry | Visible displacement of the receiver, cloth bunching, a grip that stays on its point |
| `non-contact` | No touch and none implied: a miss, a dodge, a threat | The miss must read as a miss: clear gap, the reaction of evading |
| `cheat` | A strike that does not touch, sold as contact | Camera on the line of the strike so depth hides the gap; reaction at the target point; sound |
- Write `sell_angle_note` in world terms: where the camera is relative to the striker and the receiver, what hides the
  gap, which reaction and sound carry the hit. Framing is the tool because the lens flattens depth; a strike aimed too
  low reads as a neck hit from behind the receiver `[VP-s; S-P3-perf-05]`. The camera should not show the space where
  contact breaks `[VP; S-P3-perf-03]`.
- In generated footage there is no gap to hide, yet the cheat logic still chooses the angle `[AI]`: an angle that would
  expose a live gap also exposes weightless or interpenetrating contact. Prefer angles where the contact point is short
  and partly occluded, and let the reaction and sound carry the hit (fcc-sound gets the hit point).
- Measure too close and nobody sees anything `[VP; S-P3-perf-03]`; too far and the strike visibly cannot land.

## 4. Weight, momentum, cause → effect
- `weight_and_momentum`: who is heavier, where the weight starts, where it travels, what stops it (floor, wall, table,
  another body). Timing carries weight: heavy things start and stop slower; light things react faster to a push
  `[VP-s; S-P3-perf-04]`.
- Momentum does not vanish `[PK]`: the striker follows through or is checked by something; the receiver moves in the
  direction of the force, not toward it; falling bodies accelerate and land with a stop (knees, hands, a roll), never
  a float.
- The film's physics may be stylised but must obey its own rules every time `[AP; 06 §1.16]`. Generators imitate
  appearance without simulating physics and fail most in dynamic events `[VP; S-AN-19, S-AN-20]`.
- Cause and effect across cuts: what broke stays broken; an object thrown across a cut has recorded exit and entry
  sides and a plausible flight time (CK-21.D2) `[P1:15 RM-O2]`.

## 5. Safety logic in synthetic media
- Ask what a real stunt coordinator would refuse or require, and write it in `safety_note` `[AI]`. The answer does two
  jobs. It marks where a real body would be injured, so a character who walks away unhurt breaks plausibility unless
  the consequence (limp, mark, broken prop) is carried in `continuity_out`. And it names the staged form audiences
  know as credible film action: a pulled strike, a fall broken by the hands, a grab the receiver leads `[HY]`.
- Common refusals and requirements `[PK]`: full-force strikes to head or neck at contact distance; pressure on the
  throat; untrained falls onto hard edges; fire near the face or hair; children in contact action; weapons pointed at
  a face; untested props. Hazardous or attention-drawing props appear only where scripted `[P1:15 RM-O3]`.
- When a real performer, double or capture session performs any part, the method of S-PR1-08 applies in full and a
  qualified coordinator holds the authority to abort `[VP; S-PR1-08]`; route the request through fcc-producing.

## 6. Split for generation and coverage
- One main movement per piece: several complex movements in one short shot are dropped or reordered
  `[P1:EXP EXP-09-02]`. Write `split_for_generation` with the phases each piece covers, its shot and times, and the
  method by capability name (motion reference, pose-conditioned generation, continuation from the previous last frame,
  insert). Agree pieces and attempt budgets with fcc-generation-planning before any paid attempt.
- Natural cut points `[PK]`: inside the action phase (match on action, with handles both sides, CK-21.D1), on impact
  (the cut hides the contact frame), and before the reaction when the reaction is its own shot. Too many cuts make a
  fight hard to follow `[VP; S-P3-perf-03]`: keep geography and screen direction readable (CK-16) and let fcc-editing
  own the final rhythm.
- Unusual physical events (collisions, breakage, liquids, fire, cloth under force) go to fcc-vfx-supervision as
  composites or simulations rather than one-shot generations `[AI; 06 §1.16]`.
- Previs poses the hard frames (the grab, the landing, a pick-up from the floor) `[P1:15 RM-O4]`; reach and
  interpenetration are checked as bodies over time (CK-33.D1).

## 7. Movement character
- Each character has a physical life: period deportment, habits, the effect of garments (02A C3.4) `[VP-s; S-PR1-39]`.
  A fighting style shows personality and training `[VP; S-P3-perf-03]`. Keep it in the behaviour profile.
- `[PK]` defaults to adapt per character: high status moves less, takes space, does not hurry; low status yields
  space and checks the other's face. Age shows in the preparation (hands for support, a slower rise), not in a stoop
  alone. Injury carries forward: the limp continues, the hurt side is protected, until a decision heals it. Period
  movement follows the garments (corsetry, heavy coats, footwear) and the etiquette of the place (CK-40 via
  fcc-production-design).

## 8. Choreography and dance
- Choreography is made to music and story and shot to playback; coverage must match cut points; choreographing for a
  stage audience rather than the lens is the typical mistake (02A C3.6) `[PK; no primary inspected]`.
- Phrase it as timed beats: counts converted to seconds from the tempo (one count = 60 / BPM s) and aligned to the
  music cue's bar positions and hit points in the spotting notes (fcc-music). Beat sync is measurable; precise,
  sustained group choreography is a known generator weakness `[HY; 02A C3.6]`, so split it into short phrases and
  inserts.

## 9. Intimacy and consent
- Intimate or hyper-exposed content (nudity, simulated sex, intimate touch) is not specified here first: route it to
  fcc-provenance-consent and record `consent_route`. With real performers a human intimacy coordinator works from
  documented consent → choreography → closed set → continued consent `[VP; S-PR1-07]`. For synthetic performers and
  digital doubles the risk is non-consensual likeness (02A C3.7); the consent record bounds what may be specified.
- Violence performed by or against a real person's likeness follows the same route.

## 10. Failure modes (action in generated media)
Format: **failure** → signature → diagnosis → correction → evidence.
- **Floaty contact** → the hit lands but nothing moves; hands hover on a shoulder → contact typed but no reaction or
  force direction → add the reaction phase at the target point and the displacement → CK-33 signatures; S-AN-19.
- **Missing anticipation** → actions start from stillness at full speed; read as teleport or loop → no preparation
  phase → add weight shift or wind-up, or declare why it is unprepared (a surprise blow) → S-P3-perf-04.
- **Impossible physics** → falls at constant speed, bodies stop in mid-air, objects fly too long across a cut → no
  `weight_and_momentum`; physics left to the generator → state masses and stops; check flight time (CK-21.D2); VFX for
  hard events → `[P1:15 RM-O2]`; 06 §1.16.
- **Limbs merging** → arms pass through bodies, two hands fuse on one wrist, extra hands in a clinch → contact held
  too long in one generation; two performers' limbs overlap in depth → shorter contact, angle with clear silhouettes,
  split pieces → CK-33.D1/M1; `[AI]`.
- **Reordered or dropped beats** → the grab happens after the pull; the second punch is missing → too many movements
  in one piece → one movement per piece, times per phase → `[P1:EXP EXP-09-02]`.
- **Wrong-spot reaction** → struck at the ribs, reacts at the head; moves toward the blow → reaction not tied to the
  target point → name target point and direction in both phases → S-P3-perf-03.
- **Lost consequence continuity** → a bloodied lip is clean two shots later; a broken chair is whole; the weapon
  changes hands → `continuity_out` of the action not handed to the ledger → write injury, props, wardrobe and update the
  ledger via fcc-script-supervision → CK-22.D1; `[P1:15 RM-O1]`.
- **Prop morph** → a knife becomes a bottle, a towel changes length mid-throw → object not named with a reference →
  hero-prop reference and per-piece object id (fcc-consistency-references) → CK-22.D2.

## 11. Evaluation
- **D** (agent may conclude): schema plus validator — phases in time order and inside the beat, every reaction after
  an action, contact or cheat with a reaction or consequence; advisory for missing preparation and missing sell note.
- **M** (tripwire only): pose estimation for interpenetration and distance (CK-33.M1), pose and motion-speed
  continuity at cuts (CK-21.M1, CK-21.M2). Physics screeners flag; they never accept `[VP; S-AN-19, S-AN-20]`.
- **J** (reviewer or human): weight, legibility, intent and character of the movement against real reference footage
  (06 §1.16; CK-31.J1, CK-33.J1). Never judge action from stills or a contact sheet: watch at full speed first, then
  frame-step the contact and landing frames.
- **E** (edited context): does the action read at speed across the cuts, does geography hold, does the consequence
  land in the next shot (CK-21.E1, CK-26.E1).
- If it fails: classify first (acting / physics / identity / geometry / technical), then correct the earliest artifact
  — phase timing → this spec; split → generation planning; contact geometry → previs; story function → directing.
