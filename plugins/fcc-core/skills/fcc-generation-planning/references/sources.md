# Sources

**Contents:** New sources · Research and catalogue sources · Production evidence · Evidence gaps

## New sources consulted in Phase 3
None. The craft side of this skill (shot description, coverage, VFX repair ladders) rests on the research corpus; no
web source was fetched for it (see gaps).

## Research and catalogue sources
| Claim | Source | Label |
|---|---|---|
| Operation vocabulary, reference roles, generation record | `research/06_AI_NATIVE_FILMMAKING.md` §7 | `[AR]` |
| Durable vs volatile tiers; limits are dated T4 facts; workaround is not a standard | 06 §6 | `[AR]` |
| Keyframe approved before motion; motion directed by action, camera and timing | 06 §1.12 | `[AI]`, `[AP]` |
| Physical understanding of video models limited and unrelated to realism | S-AN-21 (Physics-IQ) | `[VP]` |
| Prompt + physics met in 39.6 % for the best model at the time (volatile) | S-AN-19 (VideoPhy) | `[VP]` |
| Models fail out of distribution; case-based generalisation | S-AN-22 | `[VP]` |
| Static clips "cheat" consistency metrics | S-AN-13 (VBench) | `[VP]` |
| Reproducibility not guaranteed across releases/platforms | S-AN-42 (PyTorch) | `[VP]` |
| Repair ladder; regeneration roulette | 06 §1.20 | `[AI]`, `[HY]` |
| Fidelity ladder; risk classes; measure don't guess | 06 §1.21 | `[AI]`, `[HY]` |
| Metrics reject, humans accept | 06 §3 policy | `[AR]` |
| Instrument mechanisms (retry policy, credit cap, frame approval, preflight, budget, ledger); bypass paths B1–B7; FCC teaches method, does not duplicate | `research/agent-skills-architecture/14_OPENMONTAGE_INTEGRATION.md` §2 rows 8–9, §4.4, §6.1 (`[P2:14 …]`); `research/14_OPENMONTAGE_INTEGRATION.md` §7.4 | `[IMPL]`/`[AR]` |

## Production evidence
- the production case study: §2 (cost and regeneration figures), §4.1, §4.3; RM-M1…M5, RM-P1…P5, RM-E3, RM-E4,
  RM-C3, RM-C6, RM-CS1, RM-CS2, RM-CS3, RM-O1…O5, RM-ED3, RM-ED4, RM-G1, RM-G4, RM-G5, RM-G6, RM-H4, RM-H5, RM-D2, RM-D4,
  RM-PR5, RM-B5; RQ-02, RQ-09…RQ-14, RQ-18, RQ-21, RQ-22, RQ-24, RQ-25, RQ-28, RQ-29, RQ-32; §8 overfitting warnings.
- `research/_work/experience_evidence_matrix.md` and `owner_experience_corrected/07, 08, 12, 13, 14, 15`: EXP-06-04,
  EXP-06-08, EXP-07-04, EXP-07-08, EXP-07-09, EXP-08-01, EXP-08-04…07, EXP-09-02, EXP-10-02, EXP-12-01, EXP-13-10,
  EXP-14-07, EXP-15-05; OS-04, OS-06, OS-10, OS-11, OS-15, OS-16, OS-17, OS-21, OS-22; X-01, X-02, X-08, X-17, X-20.
- Rejected technique check: mouth composites and lip-sync tools are banned in the newest production rule (X-01); this skill
  does not recommend them and treats such policies as project parameters.
- `[RETRO-2 …]`: the retrospective of the second generated production segment (2026-11-28, kept with that production): part B §2 (review capture and coverage), C §2–6 (shot sizes, repetition, lost instruments, recommendations R1–R8), D §2–5 (contradictions, duplicated reviews, delegations), E §1.7–1.8 (prompt patterns that worked). One production, one provider family: the counts are observations, not norms.

## Evidence gaps
- No inspected professional source on VFX bidding or generation supervision practice (VES handbook not read; S-CK
  catalogue gap noted in research 12). Risk classes and attempt expectations are `[HY]` until measured per project.
- All generation-stage numbers come from one generated segment of one project with mainly one provider.
- "One primary action per unit" and causal wording are hypotheses (H-ONE-PRIMARY, H-CAUSAL); the checker reports
  them as F4, not blocking.
