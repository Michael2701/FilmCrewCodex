# Delegation request — <scope> (template owned by fcc-producing)
<!-- What the agent PROPOSES the owner sign. The agent drafts with `python3 -I .fcc/runtime/fcc.py owner draft-delegation`; only the owner signs
     (`python3 -I .fcc/runtime/fcc.py owner sign`, interactive terminal + passphrase). The agent never creates, extends or alters its own
     delegation. FIXED: headings and fields. VARIABLE: values. -->

## Question for the owner
<one or two lines, e.g. "May I generate SC-01…SC-05 within 1 400 credits under these limits?"> · Pictures: <slice contact
sheet / animatic path>

## Scope
- Units: <patterns, e.g. SC-03/*> · Done means: <e.g. owner-accepted assembly of these scenes>
- Creative constraints (versions it works inside): <screenplay sha256, director package id/version, canon version>

## Permitted operations (capability names only)
- <generation.image.submit> · <generation.video.submit> · <…>

## Budget with basis
- Limit: <N> <unit> · Basis: <measured | slice | analogue | UNKNOWN> · n <n> · source ledger <path/date>
- Expected / low / high: <…> · Contingency inside the limit: <x> (reason)
- Units policy: <conversion or none>

## Limits and mode
- Retry limit per unit and operation: <n> — reason: <measured attempts per accepted shot / class>
- Lock mode: owner | delegated — reason · Independent review required before paid calls: yes | no
- Expiry: <days> days · Completion conditions: <…> · Revocation: owner signs a revocation record or the expiry passes

## Reserved decisions (foundation list, extendable, never shortened)
story · screenplay and dialogue · character identity · canon · creative brief and protected decisions · budget increase · scope
extension · consent and rights · purchases · publication · <project additions>

## What I will do autonomously / when I will stop
- Autonomous: <delegated decisions per fcc-authority, recorded in decisions_applied>
- Stop and escalate: budget would be exceeded · retry limit reached · capability cannot satisfy · reserved decision ·
  no improvement path (fcc-correction-loop)

## Draft command (run by the agent; produces a draft only)
```
python3 -I .fcc/runtime/fcc.py owner draft-delegation --units "<pattern>" --operations <cap> <cap> \
  --budget <N> <unit> [<cap> …] [--budget <M> <unit2> [<cap> …]] --retry-limit <n> \
  --reference-lock <owner|delegated> --days <d> [--require-review] --constraint "<versions>" \
  --reserved "<project addition>" --completion "<condition>" --statement "<owner's note in words, no numbers>"
```
The plain-words statement (units, operations, every budget, retry limit, lock mode, review, expiry, reserved list) is
generated from the record's fields; `--statement` adds a note and is refused when it restates a number. One delegation
covers the whole segment: one `--budget` per resource unit. A per-capability attempt cap goes into the owner-approved
bindings (`capabilities.<name>.retry_limit`), not into a second delegation.
Draft path: <.fcc/drafts/DLG-….json> · Owner signs with: `python3 -I .fcc/runtime/fcc.py owner sign <draft>`
