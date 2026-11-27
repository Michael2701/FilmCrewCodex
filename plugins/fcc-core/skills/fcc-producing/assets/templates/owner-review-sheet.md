# Owner review sheet — <unit or set> — <date> (RQ-20: owner-facing review in pictures)

One sheet per decision. The owner decides from pictures, not from prose; the approval quotes exactly what it approves.

**Decision asked (one sentence, answerable yes/no or A/B):** <e.g. "Approve these three start frames for SC-12/S03–S05?">

| # | Picture (path; sha256 first 12) | What it shows | What changed since last review |
|---|---|---|---|
| 1 | media/…/board.png (a1b2c3d4e5f6) | contact board of the candidate frames | — |
| 2 | prep/…/previs_S03.png | previs frame with mannequins at canon heights | camera lowered to seated eye level |
| 3 | before/after pair | the correction applied | tilt +6°, no pan |

**Checks already passed (facts):** validators (names + result), independent review id and verdict, gate dry check.
**Open risks / known limitations:** <one line each>.
**Cost if approved:** <estimate, budget left>. **Cost if rejected:** <what must be redone>.

**To approve:** the agent has drafted `.fcc/drafts/<APR-…>.json` naming exactly the files above (hashes). Sign it in a
terminal: `python3 -I .fcc/runtime/fcc.py owner sign .fcc/drafts/<APR-…>.json`. To change something, write the note
here; the agent turns it into a correction or a change request.
