# Operations and methods

**Contents:** 1 Operation vocabulary · 2 Choosing the operation · 3 Methods (routes) · 4 Reference selection · 5 When to
split, re-cover, insert or composite · 6 Fidelity ladder

## 1. Operation vocabulary (research 06 §7, `[AR]`)
Each operation is defined by inputs with roles, output, what is held fixed, typical failures and checks. Product
features are mapped to these names only in T4 capability cards.

| Operation | Use for | Held fixed | Main checks |
|---|---|---|---|
| `still.compose` / `still.ref` | new frames: start-frame candidates, look tests | identity/style/layout per reference role | per-role fidelity, identity |
| `still.edit` / `still.region` / `still.extend` | instructed change of an approved still | everything not named / outside mask | diff confined to the change; seams |
| `video.from-key` | motion from an approved start frame (default for shots) | first frame | first-frame fidelity, dynamics, identity over time |
| `video.between-keys` | motion that must arrive at a known end (handoff, arrival pose, occluded set) | key poses | arrival on the end key, path plausibility |
| `video.ref` | motion with references, no fixed frame | identity/style per role | identity per track, role leakage |
| `video.guided` | motion following previs control (depth, pose, camera path) | geometry, blocking, camera | overlay vs control render, lens parity |
| `video.motion-transfer` | a driving performance onto a target identity | timing/pose of the driver | identity leakage from the driver |
| `video.extend` / `video.region` | longer clip / local regeneration in time | existing frames / outside mask | join continuity, mask-edge flicker |
| `video.multishot` | several shots in one pass | entities across shots | cross-shot identity matrix; the editor decides the cut |
| `video.retime`, `*.enhance` | timing and upscaling | content (in principle) | interpolation artefacts, hallucinated detail |

Audio operations (`audio.speak`, `audio.revoice`, `av.lipsync`, `audio.design`) belong to the dialogue and sound skills;
a project policy may forbid some methods (one project banned mouth composites and lip-sync tools) — such policies are
project parameters, never library rules `[P1:15 §10.1 X-01, §8]`.

## 2. Choosing the operation
1. Is there an approved, locked start frame? → `video.from-key`. If not, make one with `still.*` and approve it first:
   stills are cheaper to reject than clips, and a video model does not add detail the start frame lacks
   `[P1:EXP EXP-07-04, OS-06]`.
2. Must the shot end in an exact state? → `video.between-keys` with an approved end frame.
3. Is previs geometry the point (camera path, blocking timing)? → `video.guided`, if a capability card shows it
   qualified for this case; otherwise from-key with the previs frame.
4. Is the capability bound and qualified for the case (people count, shot size, length)? Check the project's cards: a
   method is proven only for the case tested `[P1:15 RQ-28]`. A model does not accept a reference modality just because
   another does `[P1:EXP EXP-10-02]`.
5. Missing capability → `MISSING <capability>` and a substitute or escalation (fcc-capabilities); never a direct
   provider call.

## 3. Methods (routes)
| Route | When | Cost of the choice |
|---|---|---|
| single | one main action, generator qualified for the content | cheapest if it works |
| split | two actions, two-person interaction, ordered clauses the generator executes out of order | more units, but each cuttable; continuity of the split checked on previs `[P1:15 RM-ED3; P1:EXP EXP-08-01]` |
| re-cover | an eyeline or composition the generator cannot hold (two faces + off-screen gaze) | new set-ups; the reference production re-covered a failed two-face eyeline as singles, each accepted at attempt 1 `[P1:15 RM-E4; P1:EXP EXP-06-08]` |
| insert | required content unshootable in one frame (face and hands at a niche facing a wall) | an extra shot the edit must want `[P1:15 RM-B5]` |
| composite / plate-plus-generation | locked set geometry rendered or photographed, people generated; or elements for compositing | whole-frame review required; a project may forbid it `[P1:15 RQ-22, OS-01]` |
| still-only | held frames, stylised montage | — |

Record `method.fallback` before spend so a reached retry limit leads to a planned method change, not another retry.

## 4. Reference selection (with fcc-consistency-references)
Choose from approved packs only; every reference has a role (identity, costume, environment, layout, style, lighting,
colour, motion, camera, prop, audio) and a hash; what goes in tends to come out `[AR; 06 §1.14]`. Keep the set small and
role-labelled: 5–7 references in one call mixed identities, a differently framed reference re-framed the shot
`[P1:EXP EXP-07-08, OS-10]`. Identity references are angle- and light-matched to the shot; frontal portraits produced
"passport" poses `[P1:15 RM-P4]`. Small props carry scale in the spec, not just the image `[P1:15 RM-H4]`. A real
person's likeness or voice is declared in `identities` (consent gate).

## 5. When to split, re-cover, insert or composite
Decide before spend, from the risk factors: interaction between bodies, object handoff, more than two people,
off-screen gaze with two faces in frame, partial secondary figures, close-to-camera subjects, physical events. The reference production
saw extra/double people and swaps with 3–4 people per frame, partial-person requests drawn as whole heads, and people
near the camera pushed back `[P1:15 RM-G1, RM-O5, RM-G4]` — dated observations of specific models, recorded as T4 notes,
not rules; the craft allows partial figures, and crowds are covered inside the craft defaults by singles and reactions `[P1:15 RM-PR5, §8; owner 2026-12-01]`. A workaround that lowers the approved
creative bar (e.g. never showing two people touching) is a compromise for the owner `[06 §6 rule 3]`.

## 6. Fidelity ladder
text → layout/previs → still → short or low-resolution motion test → final render; approval at each rung gates the next
`[AI; 06 §1.21]`. Exploration uses free capabilities (previs renders, mannequins, local drafts); paid calls only on
locked inputs (fcc-production-economics).
