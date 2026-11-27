# Failure modes of consent, rights and provenance work

**Contents:** Table (failure → signature → diagnosis → correction → evidence) · Diagnostic order

| Failure | Signature | Diagnosis | Correction | Evidence |
|---|---|---|---|---|
| Gate ALLOW read as consent | Use outside language/territory/purpose released because "the gate passed" | G-CONSENT checks identity × capability × time only | Per-use scope check on every dimension (PVC-D5, PVC-J1) | runtime `gate.py`; `references/consent-and-likeness.md` §4 |
| Identity omitted from a lock | `identities: []` on a unit whose reference is a real person's photo | Declaration made without an inventory | Inventory inputs; re-lock with the identity; block until covered | runtime lock contract (fcc-production-records) |
| Free use of a real person | Previs frame or local edit with a person's photo, no record | Only paid calls are gated | Consent applies to every use; record and check free uses too | `[AR; 06 §4]` |
| Consent wider than the request | Runtime record lists more capabilities or a longer validity than the scope document | Draft written from memory | Draft `uses` and `--days` from the request only; owner re-signs a narrower record | R-A4 |
| Library voice treated as consented | Provider voice used outside its licence | Licence vs consent confused | Licence status on the input; rights question | `[AR]` |
| Look-alike by prompt | Output resembles a known actor; no identity declared | "Inspired by" target | Treat as likeness; declare or redesign (fcc-casting-identity) | `[AP/AI; 06 §4]` |
| Provenance reconstructed after the fact | Lineage inferred from dates and file names | Not captured at creation | Pipeline capture from the job ledger; mark reconstructed fields | `[P1:15 §9]`, `[AR; 06 §1.24]` |
| Agent pick recorded as accepted | Authorship/acceptance trail names "accepted" without owner record | One status for all | `selected` vs `accepted`; record id required (PVC-D3) | `[P1:EXP OS-02, X-17]`, `[P1:15 RQ-21]` |
| Invented human contribution | Authorship trail filled with plausible text | Pressure to show authorship | Ask the responsible human; leave UNKNOWN | `[VP; S-AN-62]` |
| Soft binding used as proof | Watermark presence cited as proof the file is the approved one | Fingerprint ≠ hash | Hash binding (sha256) in records; soft binding only to recover | `[VP; S-AN-43]` |
| Stale legal status | Disclosure based on last year's rule | Volatile content quoted from memory | Re-verify via the dated table and the legal human before release | `research/06` §4 |
| Legal advice given | Text says a use "is fine" or "fair use" | Role overreach | Rewrite as a rights question with facts and options | `[VP; S-PR1-27, S-PR1-28]` |
| Revocation ignored | Assets of a revoked identity still in the cut | No forward lineage walk | Walk provenance lineage; invalidation list; quarantine replica assets | §6 consent reference |
| Replica asset leakage | Voice model or identity pack copied to an external tool or shared folder | No custody plan | Custody list, least access, deletion on revocation; escalate | `[VP; S-AN-56, S-GAP-17]` |
| Resolution chain lost | Asset upscaled several times; sharpness collapse unexplained | Transform chain not recorded | Record every scale step in the provenance transform chain | `[P1:EXP OS-06]`, `[P1:15 RQ-26]` |

## Diagnostic order (a PVC finding)
1. Is the asset the exact file (hash)? 2. Is the provenance record present and captured at creation? 3. Are identities
declared from an inventory of inputs? 4. Does a signed consent request cover the use on every dimension, and is the
runtime record valid (`python3 -I .fcc/runtime/fcc.py records`)? 5. Are input licences known? Correct the earliest artifact (inventory → lock →
consent request → capture → intake); scope, rights and revocation decisions go to the owner/legal.
