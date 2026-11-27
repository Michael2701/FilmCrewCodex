# Archive package

**Contents:** Purpose · What to keep (categories) · Generated-film additions · Storage and hashing · Sensitive items ·
Checks (MDL-R) · Evidence

## Purpose
Preserve the work and its source elements so it can be re-versioned (new territory, format, regrade, remaster) and
re-proven (who made what, with what consent, from which inputs) `[PK; 02B R-C7-06]`. Archiving only display masters is
the classic loss: no regrade, no re-version `[PK; 02B R-C7-06]`.

## What to keep
| Category (manifest enum) | Contents | Source |
|---|---|---|
| `ungraded-master` | NAM: conformed, ungraded picture | `[VP; S-PR2-01]` |
| `graded-master` | GAM (working space) and VDMs per display target | `[VP; S-PR2-01]` |
| `textless` | Textless master or textless tail | `[PK]` |
| `printmaster`, `stems`, `m-and-e` | Final mixes per format, DME stems, fully filled M&E | `[VP; S-PR2-01, S-GAP-08]` |
| `mix-session` | Mix sessions (DAW projects) | `[VP; S-PR2-01]` |
| `edit-project` | Editorial projects (assembly, director's cut, previews, final), EDL/timeline of the locked cut | `[VP; S-PR2-01]` |
| `grade-project` | Grading project, CDLs/LUTs, look references | `[VP; S-PR2-01]` |
| `vfx-archive` | Plates and finals (16-bit EXR ACES/camera-linear), mattes, models, repair sheets, status reports | `[VP; S-GAP-13]` |
| `source-media` | Camera originals or rendered previs plates, keeping the original directory structure | `[VP; S-PR2-01]` |
| `timed-text`, `ad-script` | All caption, subtitle and AD files per language, and the AD script | `[PK; 02B C7 defaults]` |
| `qc-reports`, `deliverables-checklist` | QC reports per deliverable hash; the checklist as delivered | `[AR]` |
| `licences` | Music, stock and font licences; cue sheet | `[PK]` |

## Generated-film additions
| Category | Contents | Why | Source |
|---|---|---|---|
| `generation-records` | Per attempt: operation id, inputs by hash and role, brief, parameters, provider/model as reported, seed, time, cost, output hash, parent, reviewer decisions | The output file is the asset; the recipe documents it and aids regeneration, it does not guarantee reproduction | `[AR; 06 §1.22, §7]` |
| `reference-packs` | Locked identity, costume, environment references with their approvals | Lineage of every accepted shot | `[AR; 06 §1.23]` |
| `provenance-manifests` | Content Credentials / provenance package, AI-use disclosure as delivered | External provenance; may redact the internal recipe | `[VP; S-AN-43, S-GAP-25]` `[AI; 06 §1.24]` |
| `consent-records` | Signed consent records (or their ids and hashes) for every likeness and voice | Re-proving rights; scope checks on re-use | `[AR; 06 §4]` |
| `canon-snapshot`, `decision-log-snapshot` | Canon and decision log at lock | Reconstruct why the film is as it is | `[AR; fcc-production-records]` |
| `capability-cards` | Dated provider/model cards used (T4) | Context for regenerating later | `[AR]` |
Whether regeneration is ever reproducible across model versions is open `[OQ; 02B R-C7-06]`; archive the media, never
only the recipe.

## Storage and hashing
- Default (house, from camera-data practice): at least three checksum-verified copies on at least two media types, one
  off-site; xxHash64be, xxHash128 or MD5; ASC MHL as the manifest; later copies validated against the original
  checksums; RAID 0 is not a backup `[VP; S-GAP-03]` `[VP; S-PR2-32]`. A recipient's archive spec wins.
- LTO in LTFS or cloud; keep the original directory structure `[VP; S-PR2-01, S-GAP-03]`.
- Every manifest item carries sha256 (or the declared algorithm), size and version; UNKNOWN blocks closing the archive.

## Sensitive items
Identity packs, voice models and embeddings are sensitive replica assets; newer performer agreements reportedly add
security requirements `[VP; S-AN-56]` `[AR; 06 §4]`. Mark them `sensitive: true`; access is an owner decision.

## Checks
| Id | Check | Class |
|---|---|---|
| MDL-R1 | Required categories present (or `n/a` with reason, e.g. no consent records because `identities: []`) | D |
| MDL-R2 | Every item hashed; no UNKNOWN at close | D |
| MDL-R3 | Storage: copies, media types, off-site and algorithm recorded; house default 3-2-1 reported as a note when unmet | D |

## Evidence
Archivist and asset manager roles `[PK; 02B R-C7-05, R-C7-06]`; production archival deliverables `[VP; S-PR2-01]`
(2017, historic but the category list stands); VFX archive `[VP; S-GAP-13]`; data management `[VP; S-GAP-03]`; AI-native
provenance `06` §1.22–1.24.
