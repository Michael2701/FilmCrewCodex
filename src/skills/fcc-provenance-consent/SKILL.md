---
name: fcc-provenance-consent
description: "Consent and provenance gate: likeness and voice consent scope, rights questions for legal, authorship trail, C2PA-style records, AI disclosure plans. Use when real people, rights or labels matter. Not for identity design (see fcc-casting-identity)."
metadata:
  version: "0.1.0"
  fcc-layer: "L3"
  fcc-foundation: "fcc-authority,fcc-findings,fcc-correction-loop,fcc-production-records,fcc-capabilities"
  fcc-foundation-version: "0.1.0"
---

# Provenance and consent

**Authority.** Screenplay, canon and approved decisions override this skill; the newest dated binding rule wins (say
which). Consent and rights are always reserved: this skill checks, blocks, drafts and routes; it never approves a use,
never signs or edits an owner record, never gives legal advice, and never treats a review or a gate ALLOW as consent
(fcc-authority R-A4). A person's consent is the binding constraint; a human with legal responsibility answers rights
questions.

## Scope
Consent records and per-use scope checks for real people's likeness and voice; rights and clearance questions routed
to a responsible human; the human-authorship trail; C2PA-compatible provenance records for generated and derived
assets; security of replica assets; the AI-use disclosure plan per release territory. Not: designing who a character is
(fcc-casting-identity), shot specs (fcc-generation-planning), budgets (fcc-producing), story (fcc-story-development),
packaging deliverables and embedding manifests (fcc-mastering-delivery).

## Required inputs
- **Identity register**: identity specs (`likeness.kind`, `identities`, `consent_ref`) from fcc-casting-identity; voice
  briefs; every reference, sample or prompt that names or depicts a real person.
- **Consent material**: signed owner consent records (`python3 -I .fcc/runtime/fcc.py records`), the consent request each one points to, and the
  release held by legal (by reference only — never copy contracts into the project).
- **Locks and approvals** with their `identities` lists; generation specs (`identities`, `references[].real_person`).
- **Assets**: accepted and delivered assets with hashes, the instrument's job ledger and provenance sidecars.
- **Release plan**: territories, languages, media, dates (from the owner / fcc-mastering-delivery).
Missing → `UNKNOWN`, and any use whose consent or licence status is UNKNOWN is **blocked**, not assumed fine (RQ-02).

## Output contract
- `assets/templates/consent_request.yaml` (schema `runtime/schemas/consent_request.schema.json`): who (role, not
  private data), identity id, likeness kinds, uses as capability names, purposes, alteration types, languages,
  territories, media, valid from/until, minors/post-mortem terms, training (default not permitted), revocation and its
  effect, replica assets and their custody, evidence held by legal, status, signed runtime record id.
- `assets/templates/provenance_record.yaml` (schema `runtime/schemas/provenance_record.schema.json`), one per generated
  or derived asset: asset hash, operation (capability, C2PA action, digital source type, tool as an opaque string with
  version as reported), inputs with roles, hashes, C2PA relationship and licence status, identities and consent refs,
  human contributions, review/QC refs, acceptance (who, record), external manifest plan.
- `assets/templates/disclosure-plan.md` per release: territory × instrument × required disclosure × who verified × date.
- `assets/templates/rights-question.md`: a question for the legal human (facts, options, what is blocked) — no answer.
- Findings in fcc-findings format with `PVC-` check ids; `scripts/check_provenance.py` for the deterministic part.

## Core decisions
| Decision | Default and why | Evaluate | If it fails |
|---|---|---|---|
| Is a real person involved? | Yes if any input depicts, samples, names or is prompted to resemble a person (face, body, voice, signature performance), incl. look/sound-alikes. `identities: []` only after checking every input `[AR; 06 §4]` | PVC-D4; locks declare `identities` | Declare the identity; block paid and free uses until covered |
| Consent covers this use? | Check each use on every dimension: identity, capability, purpose, alteration type, language, territory, media, date window, not revoked. Missing dimension = not covered | PVC-D4, PVC-D5, PVC-J1 | Block; draft a consent request; escalate (reserved) |
| Who records consent | Agent drafts `consent_request.yaml` and `python3 -I .fcc/runtime/fcc.py owner draft-consent`; legal holds the release; the owner signs | `python3 -I .fcc/runtime/fcc.py records` VALID | Never sign, edit or back-date; ask the owner |
| Rights and clearance | Every input and output with third-party material (names, brands, art, music, footage, look of a known IP, references of unknown licence) gets a licence status; unknown → rights question to legal `[VP; S-PR1-27, S-PR1-28]` | PVC-D7 | Route with `rights-question.md`; hold the affected units |
| Provenance capture | At creation, by the pipeline, for every generated/derived asset; never reconstructed later `[AR; 06 §1.24]` | PVC-D1, PVC-D2 | Capture now from the job ledger; mark reconstructed fields as such |
| Human authorship | Record human direction, selection, arrangement, modification and performance per asset `[VP; S-AN-62, S-GAP-21]` | PVC-D2 `human_contributions` | Ask the responsible human what they decided; never invent |
| Acceptance trail | Only owner/director acceptance with a record id counts `[P1:15 RQ-21]` | PVC-D3 | Status `selected` until the record exists |
| Replica security | Identity packs, voice models, embeddings are sensitive: least access, no training beyond scope, deletion plan on revocation `[VP; S-AN-56]` | PVC-J2 custody listed | Restrict, log, escalate a breach to the owner |
| Disclosure | A plan per territory from the dated table (`references/legal-status-snapshot.md`, generated from the single maintained copy), re-verified by the legal human before release | PVC-J3 dated verification | Block release packaging; owner/legal decide |

## Gotchas
- **The gate proves less than it looks.** G-CONSENT checks: a signed, unexpired, unrevoked consent record exists whose
  `identity` equals a declared identity and whose `uses` lists the capability. It does not check purpose, language,
  territory, alteration, media, or that the declared list is complete (`references/consent-and-likeness.md` §4).
- **`identities: []` is a claim, not a fact.** The agent declares it in the lock; an omitted person passes the gate.
- **Free capabilities are not gated.** Rendering a real person's photo into a previs frame is still a use.
- **The gate may be off**: it runs only when `.fcc/project.json` has `consent.required: true` and the capability's
  binding lists `consent` in `requires`. Read both before relying on it.
- **A library voice is a licence question; a cloned voice is a consent question** — and both are reserved `[AR]`.
- **"Inspired by" prompts** that aim at a known actor's look or voice are likeness uses `[AR; 06 §4 ethics]`.
- **Reconstructed provenance is guesswork**: supersession had to be derived from dates and start-frame lineage when the
  ledger did not record it `[P1:15 §9]`. Capture at creation.
- **Agent picks labelled "accepted"** corrupt the authorship and acceptance trail `[P1:EXP OS-02, X-17]`.
- **Manifests can be stripped**; a soft binding (fingerprint, watermark) is never a hard binding `[VP; S-AN-43]`; and
  provenance tells origin, not truth or quality.
- **Legal status is volatile**: guild terms, AI-labelling law, awards rules and studio policy changed within months
  (`references/legal-status-snapshot.md`, status 2026-11-24). Never quote it from memory; re-verify before release.
- **Minors and the deceased** need guardian/estate consent and are restricted in current guild terms
  `[VP; S-AN-55, S-AN-56]` (some items `[HY]`) — always escalate.
- **Consent is not acceptance**: a consented use still needs review and owner acceptance of the shot.

## Procedure
1. **Inventory** every identity and third-party input from identity specs, references, generation specs, voice briefs,
   music and graphics lists; give each real person an identity id.
2. **Check coverage** per planned use (dimensions above); for gaps draft `consent_request.yaml` and run
   `python3 -I .fcc/runtime/fcc.py owner draft-consent --identity <id> --person "<role>" --uses <capability…>
   --days <n> --statement "<scope summary + request id>" --evidence "<legal's release reference>"`; tell the owner the
   draft path; stop the affected units.
3. **Route rights questions** (`rights-question.md`) to the legal human; continue unaffected work.
4. **Declare identities** in every lock (`python3 -I .fcc/runtime/fcc.py lock … --identities a,b` or `[]` after the inventory) and approval draft.
5. **Capture provenance** for each generated or derived asset from the job ledger and spec at creation; add human
   contributions and acceptance when they happen.
6. **Validate**: `python3 -I ${CLAUDE_SKILL_DIR}/scripts/check_provenance.py --provenance <dir> --consent <dir> [--assets accepted.json]
   [--owner-consent .fcc/owner/consent --revocations .fcc/owner/revocations] [--territories …] [--languages …]
   [--date YYYY-MM-DD]`; then `python3 -I .fcc/runtime/fcc.py records` for signatures.
7. **Correction loop**: a failed PVC check is traced to the earliest artifact — missing identity declaration (lock),
   scope gap (consent request), missing record (pipeline capture), unknown licence (reference intake) — corrected
   there and revalidated. Scope, rights and revocation decisions are reserved: escalate with the packet.
8. **Before release**: disclosure plan per territory, re-verified and dated by the legal human; provenance package
   handed to fcc-mastering-delivery.
9. **Self-check**: no use without coverage; no owner record touched; no legal conclusion written; every accepted asset
   has a record; `not proven` stated. Hand off the findings and open questions.

## Reference map
- Read `references/legal-status-snapshot.md` when planning disclosure, guild-relevant uses or release (dated, volatile).
- Read `references/consent-and-likeness.md` when a real person, voice, minor, revocation or replica asset is involved, or to explain G-CONSENT.
- Read `references/provenance-and-authorship.md` when writing provenance records, mapping to C2PA, or recording human authorship.
- Read `references/rights-and-disclosure.md` when an input's licence is unclear, or when planning disclosure for a release.
- Read `references/failure-modes.md` when a consent, rights or provenance check fails or keeps recurring.
- Read `references/examples.md` for worked cases (documentary with a consenting subject, generated drama segment).
- Read `references/sources.md` for claim-to-source mapping, labels and the volatility note.

## Collaboration
- **fcc-casting-identity** hands off every `likeness.kind` other than synthetic with identity ids; this skill returns
  the consent status per identity and use.
- **fcc-generation-planning** puts `identities` and `references[].real_person` in each spec; this skill blocks specs
  that use an uncovered identity.
- **fcc-dialogue-voice** owns voice briefs; consent for voice cloning and dubbing languages is checked here.
- **fcc-producing** schedules consent and rights items before paid units and prices the delay.
- **fcc-mastering-delivery** embeds or attaches external manifests and the disclosure; this skill supplies records.
- **fcc-review** may check rider-vs-cut conformity as an independent eye; its PASS is not consent.
