# Notes method

**Contents:** Why one note set · Anatomy of a note · Priority · Diagnosis before prescription · Respecting the
writer's voice · Consolidation procedure · Conflicts · Locked and approved text · Declined notes · Notes after lock ·
Checks

## Why one note set
Contradictory notes from several stakeholders reaching the writer unfiltered is a documented development failure; the
script editor exists to gather notes from commissioner, producer and director and relay them as one coherent set
`[VP; S-PR1-21:SE]`. In a multi-agent production the same applies to review findings and other skills' comments:
writers and generators take instructions only from one consolidated artifact `[AR; 07 §7.4, 08 rule 6]`. The
consolidator de-duplicates, orders by class, marks conflicts as questions, attributes each note to its source and adds
no creative opinion of its own `[AI; 07 §7.4]`. This skill's own analysis enters as one more tagged source (`SD`), so
its opinions are visible as its own.

## Anatomy of a note
| Field | Content | Bad | Good |
|---|---|---|---|
| target | scene/page/line | "the middle" | "SC-14 p.31, the confession" |
| diagnosis | observed effect on the audience | "doesn't work" | "her confession comes before we know what it costs her, so it lands as information, not as a turn" |
| evidence | quote, audience-read entry, measure | — | "audience read: lost interest p.29–33" |
| rule | check id / canon id / decision id | — | "CK-04.D2: SC-14 has no before→after" |
| prescription | optional suggestion, with alternatives | "add a scene where she cries" | "suggestion: show the cost earlier (e.g. SC-11) — or writer's choice" |
| sources | who raised it | — | `[S1 owner, SD]` |
| priority | 1–3 | — | 1 |
| route | writer-note / change-request / question / information | — | writer-note |

One defect per note. Merge duplicates across sources into one note with several sources.

## Priority
- **1 — must:** the draft does not do what it is for (the story question is unclear, a turn is missing in a key scene,
  a canon contradiction, a decision violated). F1–F3 are priority 1 when they hold.
- **2 — should:** the draft works but a strand is weak (an arc not dramatised, redundant scenes).
- **3 — consider:** polish, alternatives, preferences (F5 is never above 3).
- Order: big before small. A film-school rule of thumb for order is character, story, structure, then the page
  `[VP; S-P3-sdev-01]`; line notes come last because a structural change may delete the lines.
- Keep priority-1 notes few. A writer handed fifteen "musts" has been handed no priorities `[PK]`.
- "Drafts dictate the notes": a first draft gets big notes; a polish gets small ones `[VP; S-P3-sdev-01]`.

## Diagnosis before prescription
- State the problem as an effect on the audience and why (the "note behind the note"). Prescriptions from
  stakeholders are kept but recorded as the stakeholder's *suggestion*; the consolidated note states the diagnosis the
  suggestion implies, and the writer chooses the fix `[PK]`.
- Distinguish suggestions from guides `[VP; S-P3-sdev-01]`: `prescription.kind` is `suggestion`, `none` or (only for
  F1–F3) `required-fix` with its rule.
- The guiding stance in film-school teaching is "midwives not parents": eliminate personal preference, help the
  writer's script be born `[VP; S-P3-sdev-01]`.

## Respecting the writer's voice
- Supporting the writer's voice is part of the script editor's job; imposing one's own voice is a listed mistake
  `[VP; S-PR1-21:SE] [PK; 02A C1.6]`.
- Never write replacement dialogue in a note unless asked. If an example helps, mark it "illustration, not a
  proposed line".
- List what works (`keep`). Notes that only list problems lose the strengths in the rewrite `[VP; S-P3-sdev-01]`
  ("always try to find something positive").
- Voice markers to protect (diction, sentence length, what characters leave unsaid, humour type) are named in the
  note set header so fcc-screenwriting can preserve them.

## Consolidation procedure
1. Ingest every source: record `{id, who, role, date, ref}` in `sources_received`. A note attributed to a human
   without a `ref` to their actual words is an invented opinion (NC-12).
2. Split compound notes into single-defect notes; keep the source's wording in `evidence`.
3. Merge duplicates (same target, same diagnosis) into one note with all sources.
4. Classify F1–F5 (fcc-findings). A blocking class without a citation is demoted to F4.
5. Detect conflicts: two notes on the same target whose prescriptions or diagnoses cannot both be met. Move both to a
   `conflicts` entry (below). Do not pick.
6. Prioritise; order big → small.
7. Route by draft status (below).
8. Remove notes already declined, unless new evidence is attached.
9. Run `scripts/check_notes.py`.

## Conflicts
```yaml
conflicts:
  - id: Q1
    target: "SC-20 ending"
    positions:
      - {source: S1, position: "end on the empty kitchen"}
      - {source: S3, position: "end on her face"}
    what_each_serves: "S1: absence as the final image; S3: her decision visible"
    decision_owner: owner
    question: "Which ending image does the episode close on? Both cannot hold."
```
A conflict between two humans goes to the decision owner as one question with both texts. Do not vote, average or
silently drop one `[AR; 09 §7]`. Inside delegation, conflicts between two *skills'* craft notes may be decided by the
consolidator — record both positions and why in `decisions_applied` (fcc-authority).

## Locked and approved text
- Status `approved` or `locked`: the screenplay is rank 3. Notes become **change-request drafts**: what, why, evidence,
  invalidation list (units, frames, clips that used the text), cost of redo, decision needed (fcc-wf-change-request).
  Route `change-request`, `reserved: true`.
- A finding that the text contradicts canon or a decision is a conflict between ranks; escalate with both texts
  (R-A1 resolves by date only within one rank).
- Interpretation is not the text: if the scene can be played correctly with the text unchanged, the note goes to
  fcc-directing as information, not to the writer.

## Declined notes
Keep `declined: [{note, source, declined_by, date, reason}]`. Re-raising one needs `new_evidence` (a downstream
failure, a canon change). Otherwise it is noise, and the writer stops reading the notes.

## Notes after lock
After a lock only demonstrated defects (contradiction, impossibility, canon conflict, failed constraint) raise
notes; optimisation ideas are F5 and parked in the retrospective `[P1:15 RM-D3, RQ-19]`.

## Checks (scripts/check_notes.py)
NC-01 status · NC-02 note fields · NC-03 blocking class cites a rule · NC-04 prescription without diagnosis /
required-fix on F4–F5 · NC-05 locked text routed as change request and reserved · NC-06 duplicate notes · NC-07
conflict structure and no self-resolution · NC-08 generic diagnosis · NC-09 declined note re-raised · NC-10 too many
priority-1 notes · NC-11 unknown source id · NC-12 human source without a record. A pass does not prove the notes are
right, kind or useful: that is judgement (CK-04.J1, CK-05.J1, CK-06.J1) for the writer, the owner and an independent
reviewer.
