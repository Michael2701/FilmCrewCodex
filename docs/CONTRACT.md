# Owner-record and production-control contract (v1)

Published by FilmCrewCodex; implemented independently by the FCC runtime (`runtime/fcclib/records.py`, `gate.py`) and
by OpenMontage production control (`lib/production_control/contract.py`, `guard.py`). Conformance:
`tests/runtime/test_openmontage_contract.py` drives both with the same signed records.

## Records
JSON file + detached OpenSSH signature `<file>.sig` (`ssh-keygen -Y sign`), namespace `filmcrewcodex-<kind>`,
principal in the trust anchor (`allowed_signers`). Stored under `.fcc/owner/{approvals,delegations,revocations,consent}/`.

| Kind | Required | Optional |
|---|---|---|
| `fcc.approval@1` | id, project_id, principal, issued_at, subject{unit, kind} **or** subject{units[], kind}, artifacts[{path, sha256, unit?}], statement | expires_at, authorizes[], identities[], releases[] (kind `reconciliation`) |
| `fcc.delegation@1` | id, project_id, principal, issued_at, expires_at, scope{units[glob]}, permitted_operations[], budget{unit, limit} **or** budgets[{unit, limit, operations?}], retry_limit ≥ 1, reference_lock owner\|delegated, reserved_decisions, statement | require_review, supersedes[] |
| `fcc.revocation@1` | id, project_id, principal, issued_at, revokes[], statement | |
| `fcc.consent@1` | id, project_id, principal, issued_at, identity, uses[], statement | expires_at |

The delegation's `retry_limit` is one integer; a binding's `capabilities.<name>.retry_limit` lowers it for that capability in both gate layers. `fcc owner draft-delegation` writes the `statement` from the record's fields (ADR-0039).

Approval subject kinds: `config` (artifacts = `.fcc/bindings.json` + `.fcc/project.json`), `reference_frame` /
`inputs` (locked generation inputs), `reconciliation` (releases reserved budget of listed operations).
Multi-unit approval (ADR-0031): `subject.units` lists several exact units (no `*?[`); `subject.unit` must be absent
(the two are mutually exclusive: an older gate reads `subject.unit` alone); every artifact carries `unit` (one of
`subject.units`) and every listed unit has at least one artifact, else the record is invalid. It covers each listed unit with only the artifacts tagged with that unit; `identities` and `authorizes`
apply record-wide. A single-unit approval (`subject.unit`, no `units`) covers its unit with all its artifacts.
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
   to older records; a caller may only assert the expected authority id, never choose another). Approvals covering
   the unit (`subject.unit` = unit or unit in `subject.units`) with `authorizes` apply when no delegation covers,
   by the same newest-decides rule as approvals in rule 7.
6. Configuration: the newest signed `config` approval must match both configuration files byte for byte.
7. Locks: the governing owner approval of a unit is the newest signed `reference_frame`/`inputs` approval covering it
   (single- or multi-unit, issued_at as a time). If that newest one is revoked, superseded, expired or not yet valid,
   the call is refused: there is no fallback to an older approval; two covering approvals at the same instant are
   ambiguous and refused. Its locked artifacts for the unit are those tagged with the unit (multi-unit) or all of
   them (single-unit). Artifact paths are project-relative; every locked artifact of the governing lock/approval
   unchanged; every file the operation consumes lies inside the project and is listed with the same sha256; URL/`data:`
   inputs are refused under a lock (instrument).
8. Review (`require_review`): latest captured review for the unit is PASS with 0 blocking for the unit's locked bytes.
9. Consent (project `consent.required`, capability requires `consent`): each declared identity has consent for the
   operation.
10. Budget per resource, retry limit per (authority, unit, operation); the instrument's store is authoritative.

## Instrument obligations (OpenMontage)
Remember every valid record seen (revocation/supersession permanent); refuse anything missing or unverifiable;
reserve before execution in one transaction (estimate from the values actually sent, never 0 for a paid binding);
settle as completed/failed/released/unknown; never execute a completed operation again; never retry unknown
automatically; resume only from provider job ids recorded by the instrument at submission; only an owner-signed
reconciliation (valid at the time of release) or instrument evidence frees budget.
