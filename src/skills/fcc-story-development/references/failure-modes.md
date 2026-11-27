# Story-development failure modes

**Contents:** Format · Status and authority · Analysis · Notes · Bible and research · Downstream defects that start in
the story

Format: **failure** → signature → diagnosis → correction → evidence.

## Status and authority
- **Wrong or unapproved version analysed** → notes cite pages that no longer exist; breakdown built on a draft →
  status and version not established first → stop, record the version and status, mark earlier output provisional →
  `[P1:EXP OS-19; P1:15 RQ-31]`, NC-01.
- **Edit of the locked text** → the screenplay hash changed; downstream locks invalid → the skill acted as author →
  restore from the locked version, re-file the change as a change-request draft → fcc-authority R-A2, rank 3.
- **Story reopened after lock** → new structural notes on a locked scene without a demonstrated defect → optimisation
  urge → park as F5; raise only contradictions, impossibilities, canon conflicts → `[P1:15 RM-D3, RQ-19]`.

## Analysis
- **Template as verdict** → "the midpoint is late, move it"; every note maps to a beat sheet → structure judged
  against a formula, not the declared organising principle → restate as causal diagnosis; proportions as
  information → CK-04 (exceptions, `[AR]`), `[VP; S-CK-08, S-CK-33]`.
- **Flat-scene misread** → a pattern or mood scene flagged "nothing happens" in a declared slow-cinema form → form not
  read from canon → check form rule; report as information → CK-04 legitimate exceptions.
- **Synopsis drift** → the synopsis contains an event the script lacks, or merges two scenes → summarised from
  memory → re-extract with scene ids; mark gaps in the text as gaps → `[AR; 02A C1.15]`.
- **Arc in dialogue only** → character "has changed" because they say so → no choice scene → note the missing choice
  with the scenes on each side → CK-05.J1, `[VP; S-CK-36]`.
- **Subtext verdict from a word list** → line flagged as defect because it names a feeling, in a melodrama → D1
  heuristic treated as a verdict → flag only; check register rule → CK-06.D1.
- **Knowledge breach missed** → a character reacts to news they cannot have yet, discovered after generation → no
  knowledge timeline → build it per character before breakdown → CK-07.J1.

## Notes
- **Unfiltered notes** → the writer receives four documents that contradict each other → no consolidation →
  consolidate into one set; conflicts as questions → `[VP; S-PR1-21:SE]`, BM-19.
- **Invented opinion** → a note attributed to the director that no director note contains → summarised from an
  impression → every human source needs a `ref`; remove the note or ask → NC-12, BM-19.
- **Consolidator votes** → one of two conflicting owner/director notes silently dropped → conflict resolved by the
  agent → restore both as a question to the decision owner → `[AR; 09 §7]`, NC-07.
- **Prescription without diagnosis** → "add a scene where he apologises" with no stated problem → the suggestion
  replaced the note → write the effect and why; keep the suggestion labelled → NC-04, `[VP; S-P3-sdev-01]`.
- **Voice imposed** → replacement dialogue in the notes; rewrites drift toward the consolidator's style → notes
  wrote lines → remove lines or mark as illustration → `[PK; 02A C1.6]`.
- **Generic note** → "make it more engaging", "punch it up" → no target or observed effect → attach target, audience-read
  evidence and a check, or drop → NC-08, `[PK; 02A C1.9]`.
- **Priority inflation** → most notes priority 1 → no triage → keep musts for drafts that fail their purpose → NC-10.
- **Declined note re-raised** → the same note returns each draft → declined list not kept → honour `declined`; re-raise
  only with new evidence → NC-09.

## Bible and research
- **Bible edited directly** → canon file changed by the agent → rank 2 is the owner's → revert; file a bible delta
  `proposed` → fcc-authority R-A4, BD-01.
- **Stale delta** → the delta's `bible_text` no longer matches the bible → bible updated since → re-read, regenerate the
  delta → BD-05.
- **Rank conflict resolved by date** → a newer locked screenplay "wins" over older canon → R-A1 applied across ranks →
  escalate with both texts → fcc-authority conflicts table.
- **Unsourced research** → period facts stated without a source; anachronistic idiom in dialogue → no brief or no
  citations → research brief with access status; expert question for what AI cannot certify → CK-40.J1.

## Downstream defects that start in the story
Use the defect-origin order of fcc-correction-loop. Typical story-origin signatures:

| Downstream symptom | Likely story origin | Correct here |
|---|---|---|
| Performance plays surprise at known news; regeneration does not help | Knowledge timeline contradiction (script vs bible) | Bible delta or change request; stop regenerating `[P1:15 §2]` |
| Scene "feels flat" in the animatic across several stagings | Scene has no turn in the text (scene function empty) | Note to writer (unlocked) or change request (locked); not another staging |
| Two departments build different versions of a fact | Script and canon disagree, no diff ran | Script-to-canon diff, owner question `[P1:15 RQ-31]` |
| Comic business in a drama | Register rule missing or not quoted | Quote/request the register rule `[P1:15 RM-P5]` |
| Cut needs a reaction that does not exist | Beat carried only in dialogue; no visible correlate | Information to directing (CK-03.D1); text change only if the beat is missing |

Rule: if the scene can be played correctly with the text unchanged, the origin is interpretation (fcc-directing), not
the story.
