# Worked examples

**Contents:** 1 Documentary-drama with a consenting real subject (fictional) · 2 Period drama with an archive portrait
(fictional) · 3 Generated small-apartment drama with synthetic cast (evidence case, generic wording)

## 1. "Salt Roads" — a living subject's digital double (fictional)
*Documentary-drama, 2020s Atlantic fishing village, 48 min; the real skipper (identity IDN-SKIPPER) agreed to a digital
double for three reconstruction scenes.*

**Consent request CNSQ-01** (agent draft, legal holds release REL-0042): likeness kinds face + body + voice; uses
`generation.image.submit`, `generation.video.submit`, `generation.audio.voice`; purpose "reconstruction scenes SC-04,
SC-09, SC-15 of this film; trailer excluded"; alteration types timing, cosmetic, translation (subtitles only); languages
English, Portuguese; territories EU + UK; media festival, broadcast; valid 2026-12-01 → 2028-12-01; training not
permitted; revocation: future uses stop, existing cut stays unless the skipper's representative and the owner agree
otherwise. Runtime draft: `python3 -I .fcc/runtime/fcc.py owner draft-consent --identity IDN-SKIPPER --person "skipper (subject)" --uses
generation.image.submit generation.video.submit generation.audio.voice --days 730 --statement "CNSQ-01 scope; REL-0042"
--evidence REL-0042`. Owner signs → CNS-20261201T….

**Per-use checks (PVC).** SC-09/S02 clip: identity covered, capability covered, purpose SC-09 ✓ → ALLOW at the gate and
PASS here. Distributor later asks for a Spanish dub with a synthetic voice and a trailer: the gate would still ALLOW
(`generation.audio.voice` is in `uses`), but this skill reports
`F1 | SC-09 dub ES | language Spanish; consent CNSQ-01 languages en, pt | PVC-D5 consent language scope | fix=consent
request amendment via owner/legal` and `F1 | trailer | purpose trailer excluded in CNSQ-01 | PVC-J1 | fix=…` — both
reserved; the agent drafts the amendment and a rights question, and continues the English deliverables.
**Not done:** no assumption that "translation" consent covers a synthetic dub; no wider runtime record.

## 2. "The Tin Ministry" — an archive portrait on a set wall (fictional)
*1950s government-office drama, synthetic cast. A generated set dresses a wall with a framed portrait; the generator
produced a face closely resembling a real, deceased minister.*
Inventory flags the portrait (PVC-D7, input licence `unknown`; output resembles a real person). Rights question RQ-07
to legal: facts (unit SC-02, all shots with the wall, provenance PRV-SC02-S01…S06), intended release, options
(A replace with a fictional portrait in the environment spec — one re-render of free previs plates, 4 start frames
to redo ≈ 60 credits per fcc-producing; B seek estate permission; C keep, legal to assess). The agent does not opine on
whether a public figure's portrait is permitted. Meanwhile SC-02 paid units are held; SC-03+ continue.

## 3. Generated small-apartment drama, synthetic cast (evidence case)
*Generic wording of the production evidence `[P1:15 §1–§2]`.* All characters are synthetic (`likeness.kind: synthetic`,
`identities: []`), so the consent gate has nothing to check — the work here is provenance and acceptance.
- **Acceptance trail.** In the old season, clips reported "accepted" were the agent's picks into the cut; the owner first
  saw them the next day and rejected the set `[P1:EXP OS-02, X-17]`. A provenance record would carry
  `status: selected`, `acceptance.accepted_by: null` until the owner record existed (PVC-D3).
- **Lineage.** The largest waste — a pass of clips made from start frames replaced the same day — could only be
  estimated afterwards from dates and start-frame file names `[P1:15 §2, §9]`. With records listing the start frame by
  hash (`relationship: inputTo`) and `status: superseded`, the invalidation list and the superseded share are a query.
- **Transform chain.** Old-season frames were rescaled several times; assembled frames measured 88–193 face sharpness
  vs 869–1470 for one-pass frames `[P1:EXP OS-06]`. The record's transform chain makes such loss traceable (RQ-26).
- **Voices.** Synthetic voices from a voice tool are a licence question for the tool's terms (rights question), not a
  consent question — unless a voice is cloned from a person, which would require an identity id and consent.
