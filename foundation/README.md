# FilmCrewCodex foundation

The foundation is the shared knowledge layer. It is **not a skill**. The build copies the cluster files a skill
declares (`metadata.fcc-foundation`) into that skill's `references/foundation/`, with checksums
(`build/build.py`). Hand edits to vendored copies fail lint.

Version: see `VERSION`. Every skill records the foundation version it vendored (`metadata.fcc-foundation-version`).

## Two kinds of unit

| Kind | Files | Content |
|---|---|---|
| Cinematic knowledge (CK) clusters | `ck-*.md` | The 40 concepts of `research/05_CINEMATIC_KNOWLEDGE_MAP.md`, grouped by use |
| Operational foundations | `fcc-*.md` | How FilmCrewCodex works: authority, findings, correction loop, records, capabilities, economics |

`index.json` is the registry: unit id → file, concepts, version, consumers. Lint checks that every `CK-NN` and every
unit id cited anywhere resolves here.

## CK cluster file contract

```
---
id: ck-<cluster>                # = file name without .md
title: <title>
version: <semver>
concepts: [CK-NN, ...]
---
# <Title>

**Contents:** CK-NN <name> · CK-NN <name> ...

> Conventions here are defaults with reasons, not physical laws. Project canon and approved decisions may declare a
> departure; a declared departure turns the related checks from "violation" into "information" (fcc-authority).

## CK-NN <Name>
- **Principle.** What it is, neutrally.
- **Purpose.** What it does for the audience (artistic) or for production (technical).
- **Applies when.** Conditions under which the purpose is needed.
- **Consequences.** What following it buys; what an unmotivated violation costs the viewer.
- **Legitimate exceptions.** When the purpose is absent or better served otherwise (documented examples only).
- **Intentional departure.** How a production declares it (approved decision / canon style rule) and what must still hold.
- **Violation signatures.** How an unmotivated failure shows up, including generative-media classes ([AI]).
- **Checks.** `CK-NN.D1` deterministic · `.M1` model-measured · `.J1` expert judgement · `.E1` only in edited context.
- **Evidence.** Grade (T tested · P practice · H tradition · C contested) and source IDs `S-…` with claim labels.
```

Rules:
- ≤ ~2,500 tokens per file (≈ 1,800 words); ToC line at the top.
- Source IDs are those of `research/04_SOURCE_CATALOG.md`. Claim labels are those of `research/_work/RESEARCH_PLAN.md`
  (`[VP]`, `[AP]`, `[AI]`, `[AR]`, `[HY]`, `[OQ]`, `[PK]`, `[VP-s]`). Never upgrade a label.
- No provider, model or project names; no project values (heights, rooms, characters). Generative failure signatures
  are phrased as classes.
- Numbers that are calibrations (30°, shot-length norms) are stated as heuristics with their source, never as bans.
- Check IDs are stable. Reviewer findings cite them (`F1 | S03 | … | CK-17.D1`).

## Operational foundation contract

`fcc-*.md` files carry the same front matter (without `concepts`, with `units: [...]` naming their sections) and stay
≤ ~2,500 tokens. They define FilmCrewCodex mechanisms that several skills and workflows rely on; the runtime
(`runtime/fcc`) implements the deterministic parts.
