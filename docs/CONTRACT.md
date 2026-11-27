# Owner-record and production-control contract (v1)

Published by FilmCrewCodex; implemented independently by the FCC runtime (`runtime/fcclib/records.py`, `gate.py`) and
by OpenMontage production control (`lib/production_control/contract.py`, `guard.py`). Conformance:
`tests/runtime/test_openmontage_contract.py` drives both with the same signed records.

## Records
JSON file + detached OpenSSH signature `<file>.sig` (`ssh-keygen -Y sign`), namespace `filmcrewcodex-<kind>`,
principal in the trust anchor (`allowed_signers`). Stored under `.fcc/owner/{approvals,delegations,revocations,consent}/`.

| Kind | Required | Optional |
|---|---|---|
| `fcc.approval@1` | id, project_id, principal, issued_at, subject{unit, kind}, artifacts[{path, sha256}], statement | expires_at, authorizes[], identities[], releases[] (kind `reconciliation`) |
| `fcc.delegation@1` | id, project_id, principal, issued_at, expires_at, scope{units[glob]}, permitted_operations[], budget{unit, limit} **or** budgets[{unit, limit, operations?}], retry_limit ≥ 1, reference_lock owner\|delegated, reserved_decisions, statement | require_review, supersedes[] |
| `fcc.revocation@1` | id, project_id, principal, issued_at, revokes[], statement | |
| `fcc.consent@1` | id, project_id, principal, issued_at, identity, uses[], statement | expires_at |

Approval subject kinds: `config` (artifacts = `.fcc/bindings.json` + `.fcc/project.json`), `reference_frame` /
`inputs` (locked generation inputs), `reconciliation` (releases reserved budget of listed operations).
Lock record (agent-written, delegated mode): `state/locks/<unit with / → __>.json` = `fcc.lock@1 {unit,
artifacts[{path, sha256}], identities?}`.

## Validity and decision rules (both implementations)
1. Signature verifies for the principal and namespace against a trust anchor that passes the anchor policy (strict:
   root-owned, not writable by the caller, any parent included).
2. Structure valid; `project_id` = the project's.
3. Time: issued_at ≤ now < expires_at.
4. Not revoked; not listed in a valid delegation's `supersedes`.
5. For (unit, operation), the **newest-issued** signed covering delegation decides (issued_at compared as a time;
   two records at the same instant are ambiguous and refused); if it fails 3 or 4 the call is refused (no fallback
   to older records; a caller may only assert the expected authority id, never choose another). Per-unit approvals
   with `authorizes` apply when no delegation covers.
6. Configuration: the newest signed `config` approval must match both configuration files byte for byte.
7. Locks: artifact paths are project-relative; every artifact of the governing lock/approval unchanged; every file
   the operation consumes lies inside the project and is listed with the same sha256; URL/`data:` inputs are refused
   under a lock (instrument).
8. Review (`require_review`): latest captured review for the unit is PASS with 0 blocking for the locked bytes.
9. Consent (project `consent.required`, capability requires `consent`): each declared identity has consent for the
   operation.
10. Budget per resource, retry limit per (authority, unit, operation); the instrument's store is authoritative.

## Instrument obligations (OpenMontage)
Remember every valid record seen (revocation/supersession permanent); refuse anything missing or unverifiable;
reserve before execution in one transaction (estimate from the values actually sent, never 0 for a paid binding);
settle as completed/failed/released/unknown; never execute a completed operation again; never retry unknown
automatically; resume only from provider job ids recorded by the instrument at submission; only an owner-signed
reconciliation (valid at the time of release) or instrument evidence frees budget.
