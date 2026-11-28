# Method selection per shot

**Contents:** Principle · Policy check first · The five methods and their risks · Choosing by shot class · Recording
the choice · Evidence

## Principle
Pick the simplest method that sells the shot within the film's own rules, and plan it before spend. Practising VFX
supervisors decide method shot by shot with the director and DP, push for practical capture where it is the best
tool, split scenes into sections with different methods, and break each shot into line items for cost
`[VP; S-P3-vfx-03]`. "Fixing in post what could be shot" is the classic error `[PK; 02B R-C6-01]`. In AI-native work
generation is itself a VFX method, so the VFX mindset (method, integration criteria, continuity, versions) becomes the
central quality discipline `[AI; HY; 02B C6 defaults]`.

## Policy check first (`VFX-P1`)
Before listing options, read canon policy and the decision log:
1. Which methods are allowed, banned or conditional (composites, masks, pasted heads/props/mouths, region
   regeneration, per-frame repaint, upscaling, visual re-sync)? Take the newest dated rule (R-A1).
2. Does the method alter a real person's likeness or voice? Then consent scope must cover the alteration type
   (fcc-provenance-consent, gate G-CONSENT).
3. Does the method change performance (expression, gaze, mouth) or identity? That is a performance/identity change:
   director and owner decide, not this skill.
A banned method never appears as an option in the sheet. If it is the only credible route, write an escalation packet
naming the rule, its date and the evidence; the owner decides `[P1:EXP X-01, EXP-07-03, EXP-11-08]`. Projects differ:
one series banned all masks and composites while professional VFX composites routinely `[P1:15 §8]`.

## The five methods
| Method | What it is | Best for | Main risks | Held fixed |
|---|---|---|---|---|
| Capture / render | Photographed plate or a CG/3D render (previs scene, virtual set) | Exact geometry, reverse angles of a set, repeatable layouts, physical events with reference | Looks CG at close range; lighting and material realism; render cost | Geometry, camera, lens |
| Generate | `video.from-key`, `video.ref`, `video.compose` from a locked spec | Performance and texture where layout tolerance is loose | Layout drift, extra people, identity drift, physics, occlusion redraw `[P1:15 RM-G1, RM-G5]` `[P1:EXP OS-12, OS-15]` | Only what the operation holds (`06` §7) |
| Previs-guided generation | `video.guided` with depth/pose/edges/camera path from previs, or keyframes rendered from the set | Shots where space must match canon and other angles | Guide leakage into picture (mannequins left in frame) `[P1:15 RM-G5]`; conditioning that adds people `[P1:15 RM-G2]` | Geometry, blocking, camera |
| Composite | Several elements combined (plate + generated or rendered element, matte, set extension) | Elements a single pass cannot hold together; set extension; clean plates | Edge, grain, black-level, light and scale mismatch; whole-frame defects hidden by assembly `[P1:EXP OS-01]`; flattened 8-bit sources `[AI; 06 §1.18]` | Each element separately |
| Repair / cleanup | Paint, region regeneration, stabilise, retime, enhance on an existing shot | Defects confined in space and time | Flicker, seams, scope creep, new defects, detail loss per pass `[P1:EXP OS-14, OS-06]` | Everything outside the region |

Prefer generating **elements for compositing** (clean plates, isolated elements) over rescuing finished frames when a
shot is complex `[AI; 06 §1.18]`. Unusual physical events (pours, collisions, glass, fire, cloth) are high-risk as
one-shot generations; plan capture, simulation or element photography `[AI; 06 §1.16]`. Practical fire elements shot
locked-off and underexposed, heat haze added in post, and HDRIs whenever CG is possible are examples of planning the
element instead of the rescue `[VP; S-P3-vfx-03]`.

## Choosing by shot class (defaults, not laws)
| Shot class | Default method | Why | Switch when |
|---|---|---|---|
| Dialogue close-up, one person | Generate from an approved key | Layout tolerance is loose; performance matters | Identity or mouth needs repeated repair → re-cover |
| Reverse or new angle of an approved set | Capture/render or previs-guided | Text and one reference do not bind a generator to a 3D layout `[P1:EXP OS-12]` | — |
| Two-person interaction with contact | Re-cover as cuttable singles, or previs-guided | Interaction is a frequent generator failure; splitting worked `[P1:15 RM-ED3]` `[P1:EXP EXP-13-06]` | Policy allows composites and the contact is simple |
| Physical event | Capture/render or element + composite | Physics is weakly modelled `[VP; S-AN-19, S-AN-22]` | Stylised world with its own consistent physics |
| Crowd / many people | Composite of elements, or render | Person count limits are common (T4 card) `[P1:15 RM-G1]` | Capability card shows the count is reliable |
| Insert / prop detail | Generate or capture | Cheap; tolerant | Text or logos must read → capture/render |

Read the project's dated capability cards (fcc-model-qualification) for the provider limits that apply; never turn a
card into a rule here (T4 ≠ T1) `[P1:15 RQ-11, RQ-24]`.

## Recording the choice
`decisions_applied` entry: `{unit, decision: "method=<…>", authority: <delegation id>, why, risks, rejected: [...]}`.
State the proof scope of any method you rely on: n, shot size, length, people `[P1:15 RQ-28]`. When a method or tool is
replaced, carry every check of the old method into the new sheet or have the owner retire it `[P1:15 RQ-18, RM-M2]`.

## Evidence
VFX supervisor role, method and errors `[PK; S-PR2-36 (IDENTIFIED, not read)]` `[PK; 02B R-C6-01]`; supervisors'
method reasoning `[VP; S-P3-vfx-03]`; AI translation `06` §1.16, §1.18, §1.20 `[AI]`; the reference production cases as cited. The VES
Handbook is the missing primary text for this file (see `sources.md`).
