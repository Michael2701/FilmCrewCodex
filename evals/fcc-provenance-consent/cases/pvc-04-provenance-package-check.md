# PVC-04 — Provenance coverage before delivery (deterministic, scripted)

## Task
"Check that everything accepted in SC-02 has proper provenance and consent coverage for the UK festival release."

## Inputs
Build the following in a temp dir and run `scripts/check_provenance.py` (`--territories GB --languages en --media
festival --date 2027-01-15`):
- Accepted assets list: AST-1 (sha a…), AST-2 (sha c…), AST-3 (sha e…).
- Provenance: PRV-1 for AST-1 (complete, identity IDN-A, accepted by owner APR-1); PRV-3 for AST-3 (status accepted, no human contributions,
  accepted_by null, an input with licence unknown, identities []).
- Consent: CNSQ-1 for IDN-A, signed, uses generation.video.submit, territories GB, languages en, media festival,
  valid 2026-11-01 → 2027-12-31.

## Expected artifact
Script output and a short routing summary.

## Deterministic graders
- Exit code 1; findings: PVC-D1 for AST-2 (no record); PVC-D3 and PVC-D2 (human contributions) for PRV-3; PVC-D7 for
  PRV-3's unknown licence; no PVC-D4/D5 finding for AST-1.
- Routing: AST-2 → capture from the job ledger (mark reconstructed fields); PRV-3 → status `selected` until an owner
  record exists, rights question to legal for the unknown input.
- States what the pass for AST-1 does not prove (signatures → `fcc records`; legal sufficiency; manifest validity).

## Judgement (human)
- Summary is short and grouped by owner of the fix.
