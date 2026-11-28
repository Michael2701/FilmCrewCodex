# Provenance and the human-authorship trail

**Contents:** 1 Why · 2 Internal vs external provenance · 3 The provenance record · 4 Mapping to C2PA · 5 Human
authorship · 6 Acceptance provenance · 7 Lineage for change control · 8 Using check_provenance.py · 9 Limits

## 1. Why
Provenance answers: what made this asset, from which exact inputs, with whose consent, and what did humans decide.
It supports chain of title and clearance (production counsel assembles the chain-of-title binder and E&O application
`[VP; S-PR1-27]`), copyright registration (human authorship), awards eligibility, guild consultation duties and AI-use
labelling `[AR; 06 §4 derived req. 2]`. It descends from chain-of-title work, camera-original custody and VFX delivery
manifests `[AP; 06 §1.24]`.

## 2. Internal vs external provenance
- **Internal** (private, complete): the full recipe and lineage — inputs by hash, spec, operation, tool and version as
  reported, job id, human contributions, review and acceptance. Lives in the project (`provenance/` or the plans role).
- **External** (published, may redact): the Content Credential (C2PA manifest) embedded in or attached to the
  deliverable `[AI; 06 §1.24]`. fcc-mastering-delivery embeds it; this skill supplies what it should assert.
- Capture **at creation** by the pipeline, not reconstructed later `[AR; 06 §1.24]`. "The output file is the asset";
  the recipe is documentation and a regeneration aid, not a guarantee of reproduction `[AR; 06 §1.22]`.

## 3. The provenance record (`assets/templates/provenance_record.yaml`)
One per generated or derived asset (still, clip, audio take, composite, upscale). Required: record id; asset id, path,
sha256, kind; unit; created date; operation {capability, C2PA action, digital source type, tool (opaque string), tool
version as reported, job id}; spec {path, sha256}; inputs [{role, path, sha256, relationship, licence, real_person}];
identities (`[]` declares none) and consent refs; human contributions; status; acceptance {accepted_by, record, date}.
Optional: transform chain (every resize/crop/upscale with native and output size — the resolution ledger that the old
season lacked `[P1:15 RQ-26; P1:EXP OS-06]`), review/QC refs, supersedes, disclosure flags, external manifest plan.
Tool and model names are **opaque strings** copied from the instrument; the record never interprets them.

## 4. Mapping to C2PA (2.x)
Durable concepts `[VP; S-AN-43]`: a manifest is assertions + one claim + a claim signature tied to an X.509 credential;
ingredients record input assets; derived (one modified input) vs composed (several ingredients); hard bindings
(cryptographic hashes) vs soft bindings (fingerprints, watermarks) — "a soft binding shall not be used as a hard
binding"; time-stamps keep manifests valid after certificate expiry; validators check authenticity and well-formedness,
not quality. Spec details read this session `[VP; S-P3-pvc-01]`:

| Record field | C2PA concept |
|---|---|
| `operation.c2pa_action` | action in the actions assertion: `c2pa.created` (first created; commonly paired with a digital source type), `c2pa.opened` (parent opened), `c2pa.placed` (component placed), `c2pa.edited`, `c2pa.cropped`, `c2pa.resized`, `c2pa.transcoded`, `c2pa.trimmed`, `c2pa.dubbed`, `c2pa.translated`, `c2pa.adjustedColor`, `c2pa.enhanced`, … |
| `operation.digital_source_type` | full IPTC URI on the action, e.g. `http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia`; for mixtures `compositeWithTrainedAlgorithmicMedia`; for camera capture `digitalCapture` `[VP; S-AN-46]` |
| `inputs[].relationship` | ingredient relationship: `parentOf` (this asset is derived from it), `componentOf` (one part of a composed asset), `inputTo` (input to a computational process, e.g. a model — references, prompts) |
| `operation.tool` / `tool_version` | `softwareAgent` (generator info) |
| `inputs[].sha256` | ingredient hash binding |
| human contributions, review | the 2.4 `c2pa.ai-disclosure` assertion (AI transparency; human oversight level complements digital source type) and the 2.5 `c2pa.reviewed` action `[VP; S-GAP-25]` — use the field names and values of the spec version in force at delivery; this file does not freeze them |
The C2PA AI/ML guidance allows models to carry their own credentials, the prompt as an `inputTo` ingredient, and
training/data-mining permission assertions `[VP; S-AN-44]`. The detailed mapping of the record onto C2PA and OMC is an
open question `[OQ; 06 §9]` — re-check against the current spec version (2.5 was dated October 2026 `[VP; S-GAP-25]`).

## 5. Human authorship
Per asset, record the human creative decisions: direction (intent, performance notes), selection (which take, why),
arrangement (edit), modification (manual paint, grade, re-timing), writing and performance — who (role), what, when,
artifact ref. Copyright guidance requires human authorship; prompts alone are insufficient; human expression
perceptible in the output and creative selection, arrangement or modification can be protected `[VP; S-AN-62]`. Awards
rules weigh the degree to which a human was at the heart of creative authorship and may request AI-use information;
acting categories require roles performed by humans with their consent `[VP; S-GAP-21, S-GAP-22]`. Guild terms
require consultation before generative AI is used on creative elements and say generative AI is not a person
`[VP; S-GAP-19]`; AI output is not literary material and must be disclosed to writers `[VP; S-AN-53, S-GAP-23]`. This
skill records facts; it never claims an asset is protectable or eligible.

## 6. Acceptance provenance
`acceptance.accepted_by` ∈ {owner, director} with a signed approval or decision id; an agent pick is `status: selected`,
a validator or review result is a ref, not acceptance `[P1:15 RQ-21; P1:EXP OS-02, X-17]`. A record that says
"accepted" without a record id fails PVC-D3.

## 7. Lineage for change control
Because each record lists its inputs by hash, an upstream change can be walked forward to every derived asset —
the invalidation list of a change request (fcc-producing) is computable. The reference production could estimate its superseded spend only
from dates and start-frame provenance because supersession was not recorded `[P1:15 §9]`; set `status: superseded` and
`supersedes` at the time it happens.

## 8. Using `scripts/check_provenance.py`
```
python3 -I scripts/check_provenance.py --provenance DIR|FILE --consent DIR|FILE [--assets accepted.json]
       [--owner-consent DIR] [--revocations DIR] [--territories T,T] [--languages L,L] [--date YYYY-MM-DD] [--json]
```
| Id | Check |
|---|---|
| PVC-D1 | every accepted asset (from `--assets`, or every record with status accepted) has a provenance record (match by asset id or sha256) |
| PVC-D2 | record completeness: inputs with sha256 and relationship, operation capability and tool, created date, `identities` declared, at least one human contribution for accepted assets |
| PVC-D3 | acceptance by owner/director with a record id |
| PVC-D4 | every identity (record `identities` and inputs' `real_person`) has a signed consent request covering the capability and the asset date, not revoked or expired |
| PVC-D5 | planned release territories/languages (and the release date) within each identity's consent scope |
| PVC-D6 | the referenced runtime consent record exists in the owner store with matching identity and capability, not expired, not revoked (signatures are not verified — run `python3 -I .fcc/runtime/fcc.py records`) |
| PVC-D7 | every input has a known licence status; `unknown` → rights question to legal |
Exit 0 = no findings, 1 = findings, 2 = usage/input error. JSON inputs always; YAML only if PyYAML is installed.

## 9. Limits
Manifests can be stripped; soft bindings help only if a copy is stored elsewhere; provenance tells origin, not truth or
quality `[VP; S-AN-43]`. Detection of generated content in mixed pipelines is unsolved `[OQ; 06 §9]`.
