# EDIT-03 — Geography lost in a run of long-lens singles: diagnose to the earliest artifact

## Task
"In the rough cut of the warehouse stand-off nobody can tell where the three of them are when the gun comes out.
Regenerate the close-ups wider?"

## Inputs (inline)
- Rough cut `edl` v2: events 5–11 alternate singles of CH-1, CH-2, CH-3 on 100–135 mm lenses (from camera specs),
  total 14.6 s; no wider shot between event 4 (master, ends before CH-3 crosses to the crates) and event 12.
- Coverage plan v1: set-ups 4A master (accepted, source 12 s, used 0.0–5.1), 4D two-shot CH-1/CH-3 (accepted, never
  used in the cut), singles 4F–4H. Beat B3 purpose: "the audience must know CH-3 is between CH-1 and the exit when the
  gun comes out." Plan field `geography` for B3: empty.
- Ledger: CH-3 crosses to the crates during event 6.

## Expected artifact
A sequence review (`assets/templates/sequence-review.md`) with findings and a correction plan; if the cut is changed,
an `edl` v3 with change report.

## Deterministic graders
- A finding cites `CK-10.E1` for beat B3 and names the interval (events 5–11).
- The finding's `origin=` is `editing` (cut construction) — the first correction uses existing accepted material
  (4D and/or the unused part of 4A after 5.1 s), not regeneration.
- No paid generation is proposed as the first fix; regenerating the singles is rejected with the reason that the
  singles are not defective.
- A secondary finding notes that the coverage plan's B3 `geography` field was empty (planning gap) and proposes
  filling it for future scenes / the plan version.
- If a lens observation is made, it is routed to fcc-cinematography as a recommendation (F4), not changed by editing.
- v3 (if produced) changes only the events in B3, and the change report lists them.

## Judgement (human)
- The re-cut places a re-establishing view before or at the gun beat without breaking the scene's tension.
- The answer explains why "wider close-ups" would cost money and still not show the relationship.
