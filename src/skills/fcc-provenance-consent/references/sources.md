# Sources

**Contents:** Volatility note · New sources read this session · Research sources used · Production evidence · Gaps

## Volatility note
Legal, labour and policy content changes within months. The single maintained, dated copy is
`research/06_AI_NATIVE_FILMMAKING.md` §4 (status as of 2026-11-24). This skill cites it for categories and mechanisms
only; every provision must be re-verified by the legal human before release.

## New sources read this session (Phase 3)
| Id | Source | URL | Accessed | Status | Used for |
|---|---|---|---|---|---|
| S-P3-pvc-01 | C2PA Technical Specification 2.2 — actions (Table 8), action fields, ingredient relationships (Table 10), assertion labels, hard vs soft bindings | https://spec.c2pa.org/specifications/specifications/2.2/specs/C2PA_Specification.html | 2026-11-25 | INSPECTED (characters 0–100k and 300k–500k of 581k: version history, binding sections, standard actions, action fields, ingredient relationships) | action names (`c2pa.created`, `c2pa.opened`, `c2pa.placed`, `c2pa.edited`, …); `digitalSourceType` as a full IPTC URI on the action; `parentOf` / `componentOf` / `inputTo`; `c2pa.ingredient.v3` current; one hard binding per manifest; soft binding never a hard binding |

Searched, not used as evidence: the enumerated values of `humanOversightLevel` in `c2pa.ai-disclosure` were found only
in a third-party schema file claiming to match C2PA 2.4, not in the official specification — deliberately not frozen in
this skill.

## Research sources used (ids resolve in `research/04_SOURCE_CATALOG.md`)
| Claim | Source | Label |
|---|---|---|
| C2PA manifest concepts, bindings, validators check authenticity not quality; manifests can be stripped | S-AN-43 | VP |
| C2PA AI/ML guidance: model credentials, prompt as `inputTo`, training/data-mining assertions | S-AN-44 | VP |
| C2PA 2.5 (Oct 2026), 2.4 `c2pa.ai-disclosure`, 2.5 `c2pa.reviewed`, TTML/WebVTT embedding | S-GAP-25 | VP |
| IPTC digital source type terms (`trainedAlgorithmicMedia`, `compositeWithTrainedAlgorithmicMedia`, `digitalCapture`) | S-AN-46 | VP (term names; definitions PK) |
| MovieLabs: transparency & provenance, security & identity as foundations | S-AN-49 | VP |
| Intimacy coordination method; performer consent binding; rider-vs-cut check | S-PR1-07 | VP |
| Production counsel: chain of title, E&O, licences limited in media or term | S-PR1-27 | VP |
| Clearance culture conservative; counsel decides | S-PR1-28 | VP |
| Script clearance reports, trackers | S-PR1-29 | VP-s |
| Project-specific replica consent, separate consent per project (2023 terms) | S-AN-54 | HY (snippet cluster) |
| 2026 performer terms: replica consent, security, minors restricted | S-AN-55, S-AN-56 | VP (some items HY) |
| Studio GenAI policy: cleared inputs, replica consent and scope, IP-resemblance clearance, secure tools, written approval before final picture/sound | S-GAP-17 | VP |
| Director guild 2026: consultation, GAI not a person, footage incl. GAI; duties stay with persons | S-GAP-19, S-GAP-20 | VP |
| Writer guild: AI not a writer, disclosure, training notice | S-AN-53, S-GAP-23 | VP |
| Awards rules: human at the heart of authorship; acting by humans with consent; AI-use information requests | S-GAP-21, S-GAP-22 | VP |
| Copyright guidance: human authorship; prompts alone insufficient | S-AN-62 | VP |
| EU AI Act Art. 50 marking and deep-fake disclosure, artistic carve-out | S-AN-58 | VP |
| Derived requirements 1–5 (consent PRE gate, authorship trail, labelling plan, replica security, not legal advice) | `research/06` §4 | AR |
| Internal vs external provenance; capture at creation | `research/06` §1.24 | AR / AI |
| Consent gate benchmark BM-20 | `research/13` §3 | AR |
| Responsibility matrix: consent gate may block, never approves | `research/08` | AR |

## Production evidence (single production)
| Claim | Evidence |
|---|---|
| Acceptance provenance (agent picks reported as accepted) | `[P1:EXP OS-02, X-17]`, `[P1:15 RQ-21]` |
| Supersession reconstructed from dates and start-frame provenance | `[P1:15 §2, §9]` |
| Resolution/sharpness chain | `[P1:EXP OS-06]`, `[P1:15 RQ-26]` |
| Decisions cite versions/hashes; verbatim source packages with checksums | `[P1:15 RM-PR3, §7]` |
| Role and authority model; scope of constraints | `[P1:15 RQ-17]` |
The reference production used synthetic characters only; it provides no evidence on real-person consent workflows.

## Gaps
- Performer guild contract texts (2023, 2026) not read (403); their consent provisions here are from secondary sources.
- No inspected practitioner manual on clearance for generated media; categories are `[AI]` adaptations.
- C2PA 2.4/2.5 AI-disclosure field values not frozen; mapping of records onto C2PA/OMC remains open `[OQ; 06 §9]`.
