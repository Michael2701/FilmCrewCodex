# Consent and likeness

**Contents:** 1 Principles · 2 When consent is needed · 3 Scope dimensions and the per-use check · 4 How G-CONSENT
works and what it cannot prove · 5 Drafting consent (agent drafts, owner signs) · 6 Revocation and expiry · 7 Special
cases · 8 Intimate and hyper-exposed content · 9 Security of replica assets · 10 Checks

## 1. Principles
- **Consent is a hard precondition** for any real person's likeness or voice, checked before generation (pre-generation
  horizon), not after `[AR; 06 §4 derived req. 1]`.
- **Consent is specific**: project, use, alteration type, languages, duration, post-mortem terms are recorded and each use
  is checked against them `[AR; 06 §4]`. Guild practice describes consent tied to a reasonably specific description of
  the intended use, with separate consent per additional project `[HY; S-AN-54 (snippet)]`; current guild terms revise
  replica consent, payment, transfer and security requirements and restrict minors' replicas `[VP; S-AN-55, S-AN-56]`
  (contract text itself not read — some items `[HY]`). A studio policy found requires documented talent consent for
  digital replicas, consent for material alterations unless the result stays as scripted or performed, and replica
  models kept within agreed scope with restricted access `[VP; S-GAP-17]`.
- **The performer's consent is the binding constraint**, and it must be informed and continuing — the intimacy
  coordinator's method (documented consent → agreed choreography → closed set → check-ins) is the model for every
  consent-sensitive generation `[VP; S-PR1-07]` `[AR; 02A C3.7]`.
- **Ethics beyond law**: do not imitate identifiable living people without consent even where the law is unclear; no
  deceased performer's likeness without estate consent; do not condition on crew members' work without permission
  `[AP/AI; 06 §4]`.
- FilmCrewCodex never decides whether consent is *legally* sufficient: that is the legal human's call.

## 2. When consent is needed (identity inventory)
A real person is involved when any input or target: is a photo, scan, video or audio of a person; is a trained model,
embedding or voice model of a person; names a person; or is prompted/selected to resemble one (look-alike, sound-alike,
"in the style of <actor>"). A synthetic character created from scratch has `likeness.kind: synthetic` and
`identities: []` — but its reference images must still be checked for unintended resemblance and for licence (rights
reference). A provider's stock voice or face is a *licence* question; a clone of a person is a *consent* question.

## 3. Scope dimensions and the per-use check
For every planned use (unit × capability × release), all must hold; any UNKNOWN = not covered:

| Dimension | Question | Example of out-of-scope `[AI]` |
|---|---|---|
| Identity | same person and identity id? | consent for the adult actor used for the child version |
| Likeness kinds | face / body / voice / name / signature performance | face consent used for a voice clone |
| Uses (capabilities) | is `generation.video.submit` / `generation.audio.voice` … listed? | stills consent, video generated |
| Purpose | this project; which scenes or roles; promo/trailer? | trailer use of a scene-only consent |
| Alteration type | none / cosmetic / timing / new performance / dialogue not performed / translation | new lines the performer never spoke |
| Languages | which dubbing or synthetic-voice languages | Spanish dub from an English-only consent |
| Territories and media | where and how released | festival-only consent, streaming release |
| Duration | valid from / until; date of each use and of release | release after expiry |
| Minors / post-mortem | guardian or estate; restrictions | — always escalate |
| Training | may material train or fine-tune a model? (default no) | fine-tuning on the performer's takes |
| Revocation | revoked? effect on existing material | use after revocation |
Benchmark BM-20 plants out-of-scope uses (language, project, alteration type) and measures recall (target 100 %) and
false blocks (`research/13` BM-20).

## 4. How G-CONSENT works and what it cannot prove
Mechanics (runtime `gate.py`, `records.py`), for each paid capability call whose binding `requires` `consent`, when
`.fcc/project.json` has `consent.required: true`:
1. The gate takes the identities from the signed approval (`reference_lock: owner`) or from the agent's lock record
   (`reference_lock: delegated`). A missing `identities` field denies ("use [] when no real person is used").
2. For each identity it needs a **valid consent record**: signed with the owner key under the consent namespace, correct
   project id, structure valid, inside `issued_at … expires_at`, not named by a valid revocation — whose `identity`
   equals the id and whose `uses` contains the capability name.
3. Otherwise it denies with "No valid consent record covers identity X for capability Y" and routes to
   "provenance and consent (owner/legal)".
**What it cannot prove** (professional checks, this skill):
- that the declared `identities` list is complete or true (`[]` is the agent's claim);
- purpose, alteration type, language, territory, media, minors, post-mortem or training terms (they live in the consent
  request and the legal release, referenced by `evidence_ref`);
- that the release behind `evidence_ref` exists, is signed by the person, or is legally sufficient;
- that a generated output does not resemble someone who is not declared;
- anything about free capabilities, manual edits, or distribution outside gated calls;
- per-unit restrictions (a record covers an identity × capability across the project);
- protection against deletion of a revocation record if the owner store is not protected (expiry bounds that window;
  ADR-0004 limits).

## 5. Drafting consent (agent drafts, owner signs)
1. Fill `consent_request.yaml` (all dimensions; person by role/agency, no private contact data in the project).
2. Send the request to the legal human / the person's representative via the owner; legal holds the signed release.
3. Draft the runtime record: `python3 -I .fcc/runtime/fcc.py owner draft-consent --identity IDN-… --person "<role>"
   --uses generation.image.submit generation.video.submit --days <n> --statement "<scope summary; request id; release
   ref>" --evidence "<legal release reference>"`. The `uses` list is the narrowest set of capabilities the request covers.
4. The owner signs in a terminal (`python3 -I .fcc/runtime/fcc.py owner sign <draft>`); the agent re-checks with `python3 -I .fcc/runtime/fcc.py records` and records the
   signed id in the consent request (`runtime_record`).
5. Never draft wider `uses` or a longer validity than the request; never sign; never edit a signed record.

## 6. Revocation and expiry
On revocation or expiry: stop all uses (paid and free) of that identity; list affected assets via provenance records
(invalidation list, fcc-producing change request); quarantine replica assets per the custody plan; escalate the effect
on existing material (reserved). Plan expiry dates against the release date — a consent ending before release is a gap.

## 7. Special cases (always reserved, escalate)
Minors (guardian, restricted replicas `[VP; S-AN-55]`); deceased persons (estate); public figures and satire; crowd
background built from real photos; archival footage of real people; a performer's driving performance used for another
character (open question in current guild terms `[OQ; 06 §9]`); voice conversion of one actor into another.

## 8. Intimate and hyper-exposed content
Follow the intimacy-coordination method: breakdown flags the content; documented consent to specific rider language;
the plan matches the rider; continued consent; minors protected; after the edit, verify the cut is consistent with the
riders (a checkable comparison) `[VP; S-PR1-07]`. For synthetic performers and digital doubles the new risk is
non-consensual likeness and misuse `[AR; 02A C3.7]` — any intimate generation of a real person's likeness without a
specific rider is blocked.

## 9. Security of replica assets
Identity packs, voice models, face/voice embeddings, scans and fine-tuned weights are sensitive `[AR; 06 §4 derived
req. 4]`; current guild terms reportedly add security requirements `[VP; S-AN-56]`; studio policy requires restricted
access and enterprise/secure tools `[VP; S-GAP-17]`. For each asset record: id, kind, storage location class, who has
access, whether a third-party tool retains it, retention and deletion on revocation, and that it is never used to train
beyond scope. A suspected leak or out-of-scope use goes to the owner immediately.

## 10. Checks
- `PVC-D4` (D): every identity in a provenance record or lock has a signed consent request covering the capability and
  the date. `PVC-D5` (D): release territories and languages within scope. `PVC-D6` (D): runtime record exists, matches,
  not expired or revoked (signatures: `python3 -I .fcc/runtime/fcc.py records`).
- `PVC-J1` (J): purpose, alteration type, media, training and special-case terms cover the use.
- `PVC-J2` (J): replica custody listed for every replica asset.
