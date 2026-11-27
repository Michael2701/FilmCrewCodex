# Performance failure modes

**Contents:** Format · Specification failures · Generated-performance failures · Sequence failures · Evaluation
failures

Format: **failure** → signature → diagnosis → correction → evidence.

## Specification failures
- **Adjective direction** → stock smiles or stereotype faces regardless of the scene; a "sad" spec yields smiling
  people → mechanics fields hold emotion words only → rewrite as observable mechanics from → to; validator CK-31.D1 →
  `[P1:15 RM-P1]`, CK-06 signatures.
- **State as intention** → "to be angry" → the character displays instead of pursues → `to + transitive verb` on the
  other → `[VP; S-P3-perf-01]`, CK-31.D1.
- **Screen-term or missing gaze** → looks drift into the lens; shot/reverse pairs do not meet → "looks off-screen
  right" or no gaze → named world target and interval; previs checks the lens angle → `[P1:15 RM-E3, RM-C3]`,
  CK-18.D3.
- **Untriggered reaction** → reaction before the line or after the cut → no stimulus or onset in the spec → stimulus
  source + `at_s`, reaction `onset_s` inside the beat → `[P1:15 RM-P3]`, CK-26.M1.
- **Wrong scale for the size** → emotion word ignored on a small face → facial beat in a wide → body action or a
  readable face size (with directing/cinematography) → `[P1:15 RM-P2]`, CK-32.
- **Tone missing** → comic business in a drama → register not in the spec → quote the canon register rule →
  `[P1:15 RM-P5]`, `[P1:EXP EXP-09-01]`.
- **Overloaded shot** → actions reordered or dropped; speech late after a big move → several complex simultaneous
  actions in a short shot → sequence with times, split, keep big moves away from line onsets →
  `[P1:EXP EXP-09-02]`, `[P1:15 RM-S1]`.
- **Phantom contact** → a hand operates an object it does not touch → interaction not specified as object + hand →
  interaction entry, reach checked by previs → `[P1:15 RM-O1]`.

- **Action without phases** → floaty hits, missing anticipation, impossible physics, merged limbs → the beat's
  physical action has no `action` block → phrase it as timed phases with contact and consequence; full list in
  `action-design.md` §10 → CK-33; `[P1:15 RM-O2]`.

## Generated-performance failures
- **Passport pose** → frontal, centred figures; "back to camera" requests come out facing camera → identity portraits
  doubled as pose references → separate identity, acting-style and motion references → `[P1:15 RM-P4]`.
- **Generic human** → idle sway, constant pleasant face, everyone at one tempo → no behaviour profile applied → profile
  traits into mechanics and tempo → CK-31 AI signatures, CK-05.
- **Listener without listening** → nods and smiles on every line → listening not specified → listening field: target,
  breath, hands, which word lands → CK-31, CK-26.
- **Improvised beat** → the character keeps doing the previous action; the step forward never comes → beat buried in
  a long clause list or tone unspecified → one main action per shot, named; after two misses with a correct spec,
  redesign (split, insert) → `[P1:15 RM-P5]`, RQ-13.
- **Identity leakage from a driving take** → target character acquires the driver's features →
  identity–motion coupling → identity reference set separate; test the method before use → `[VP; S-AN-10]`.
- **Reset at every cut** → breath, tears, posture start fresh in each shot → shots generated independently →
  continuity in-state in each spec and start frame → CK-24 AI signatures.

## Sequence failures
- **Emotional level jumps** across angles → each shot specced alone → chain continuity out → in; review in sequence →
  CK-24.E1.
- **Reaction missing where the beat lands** → coverage has no listener angle → ask directing/editing for a reaction
  set-up → CK-26, CK-25.D1.

## Evaluation failures
- **Classifier scoring** → acting rated by an emotion classifier or prototype-face similarity → banned metric →
  remove; route meaning to CK-32.J1 human judgement → CK-32 prohibition `[VP; S-CK-14]`.
- **Metric over eye** → highest sync or similarity score chosen although the take is visually worse → metric used to
  accept → metrics reject, humans accept → `[P1:15 X-02]`.
- **Mixed failure classes** → an identity drift logged as "bad acting", sent to the wrong fix → no classification →
  classify first (acting / gaze geometry / identity / staging / sync / technical) → `[P1:EXP EXP-09-03]`.
- **Shot-only judgement** → a reaction rejected that works in context, or accepted that resets the arc → judged in
  isolation → judge with adjacent shots and sound → CK-26.E1, `[P1:EXP EXP-05-04]`.
