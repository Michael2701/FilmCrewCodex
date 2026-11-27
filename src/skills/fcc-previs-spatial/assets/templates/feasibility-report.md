# Feasibility report — <scene / segment id> (<report version>, <date>)

<!-- Owner: fcc-previs-spatial. FIXED = sections, columns, verdict vocabulary (PASS / FAIL / UNKNOWN per dimension).
     VARIABLE = values. Paste validator lines verbatim; never paraphrase a measurement. A verdict here is technical
     validation, not approval (fcc-authority: five kinds of decision). -->

## 1. Inputs and versions (FIXED fields)
| Input | Id / version / hash | Source capability |
|---|---|---|
| Scene model | SET-___ v_ (sha256 …) | scene.inspect |
| Environment spec | SET-___ v_ | file |
| Character proxies | CHAR-__ … | character.inspect_geometry |
| Blocking | BLK-___ v_ | file |
| Camera requirements / specs | REQ-… / SC-__/S__/A v_ | files |
| Axes | "<axes.description>" (identical in all specs: yes/no) | — |
| Validation depth | discs / discs_and_doors / posed_proxies / mesh — reason | declared before round 1 |
| Measurement class | D-measured (bound instrument) / D-arith (mock scripts) | fcc-capabilities |

## 2. Verdicts per dimension
| Dimension | Verdict | Evidence (validator, run id) | Not checked at this depth |
|---|---|---|---|
| Environment geometry (vs spec, cross-angle) | | | |
| Environment realism (separate; production design) | | | |
| Character scale and pose heights | | | |
| Blocking: bodies vs bodies / set | | | |
| Doors: sweep, state, operation | | | |
| Reach and object contacts | | | |
| Cameras: framing over time, size, occlusion | | | |
| Cameras: eye level, angle motivation | | | |
| Eyelines, gaze-to-lens | | | |
| Cuts: axis, screen direction, eyeline match | | | |
| Presence vs frustum (vs ledger) | | | |
| Animatic (sequence review by fcc-editing) | | | |

`VERDICT: PASS | FAIL | UNKNOWN` — overall; UNKNOWN names what is missing and who can supply it.

## 3. Findings (fcc-findings format, verbatim)
```
F1 | <item> | <evidence> | <check id> | origin=<…> | fix=<…>
UNKNOWN | <item> | missing <…> | <check id>
```

## 4. Corrections applied this round
| Id (DD-…) | Unit | Change (one variable) | Hypothesis | Result after re-run | Delegation |
|---|---|---|---|---|---|

## 5. Decisions needed from others
| To | Item | Options with measurements | Recommendation | Blocking units |
|---|---|---|---|---|
| directing | | A) … B) … | | |
| production design | | | | |

## 6. Assumptions and deltas
| Id | Field | Value used | Basis | Confirm with | Status |
|---|---|---|---|---|---|

## 7. Artefacts
Reference renders (with camera_spec id, scene version, render settings), animatic path and timing table, overlays.

## 8. What this report does not prove
<copy the validators' "does not prove" lines; add anything not covered at the declared depth>
