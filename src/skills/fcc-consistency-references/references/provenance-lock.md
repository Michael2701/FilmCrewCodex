# Provenance, versioning and lock

**Contents:** Lifecycle · What every reference records · Versioning rules · Acceptance provenance · Locking ·
Changing a locked reference · Change impact before regeneration

## Lifecycle
`candidate → approved | rejected → locked → superseded`. A candidate is anything produced or collected; it never
conditions paid generation. `approved` needs an approver record. `locked` means its exact bytes are bound to one or
more units by a lock record or a signed approval. `superseded` keeps lineage; nothing is deleted from the pack's
history.

## What every reference records
`id, role, subject, path, sha256, version, status, approved_by{kind, ref, date}, provenance{method, inputs[{ref,
sha256}], capability, spec_ref, attempt_ref, created, rights}, angle, lighting, story_day, wardrobe_state,
resolution_px, face_height_px, notes`. Provenance is captured at creation by the pipeline, not reconstructed later; it
answers which inputs produced the reference and with which capability `[AR; P1:06 §1.24]`. Internal provenance (full
recipe) can later feed external Content Credentials, where input assets are recorded as ingredients `[VP; S-AN-43,
S-AN-44]` — fcc-provenance-consent owns that. Store the instrument's asset id (`asset.register`) rather than copying
its records (fcc-production-records).

## Versioning rules (checked by RP-D6)
- Approvals attach to an exact version identified by content hash; "the approved reference" is never ambiguous
  `[AR; P1:06 §1.23]`.
- A changed file is a new version with a new hash; editing a file in place under the same version is a defect
  (approvals would point at overwritten files `[HY; P1:06 §1.23]`).
- Pack versions increase on every change of membership, status or file; each version has a history line.
- Reference versions never go down; a dropped approved reference is marked `superseded`, not deleted.

## Acceptance provenance
Every approval names who approved and on what: owner (signed record id), named delegate, or agent inside a delegation
(delegation id + `decisions_applied` id). A reviewer's PASS, a metric, a validator or an agent's pick is not approval
`[P1:15 RQ-21; P1:EXP X-17]` (fcc-authority R-A4). The checker rejects `approved_by.kind: automated | reviewer` for
usable references (RP-D7).

## Locking (G-REF-FRAME)
1. Precondition: the pack validates (`check_reference_pack.py` exit 0 for the unit's generation spec), the
   independent review of the frames is PASS where the delegation requires review, and consent identities are known.
2. `reference_lock: delegated` → `python3 -I .fcc/runtime/fcc.py lock <unit> <every input file> --identities <ids>`
   (use `--identities ""` when no real person's likeness or voice is used). The lock lists *all* inputs the spec uses:
   start/end frames, identity, layout, lighting references.
3. `reference_lock: owner` → prepare the approval draft (`python3 -I .fcc/runtime/fcc.py owner draft-approval --unit <unit> --kind
   reference_frame --artifact <file> … --identities <ids>`), show the owner the frames as pictures with the question it
   answers, and add a `pending_approvals` entry. The owner signs; the agent never signs or extends it.
4. Record `lock.lock_records` / `lock.owner_approval_ref` in the pack, set the unit `locked` in production state.
Lock before spend: exploration happens with free capabilities; the gate only checks that inputs are locked and
unchanged, the discipline is to lock only what has passed review (fcc-production-economics).

## Changing a locked reference
Editing a locked file invalidates the lock (hash mismatch at the gate). Re-locking is a new input state: write the
change (and a change request if the reference was owner-approved), set dependent units to `needs-recheck`, re-run
review on what changed, then re-lock with `--replace`. Never "fix" a downstream frame to match a wrong upstream
reference.

## Change impact before regeneration
Accepted units are never regenerated to fix something they do not show, and a base-asset note (a stain, a window
colour) is not a reason to reroll accepted work. Before any regeneration triggered by a reference change, list the
locked and accepted units that used the reference, the cost to redo each, and the options — fix now, fix in grade/post,
apply from the next scene — and let the owner choose when accepted work is affected `[P1:EXP OS-11, EXP-07-09;
P1:15 RM-M4]`. Recoverable colour or exposure differences go to post, not regeneration (CK-36.D2).
