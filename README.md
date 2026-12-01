# FilmCrewCodex

> **We want to create good cinema using AI, not demonstrate AI capabilities using cinema.**

**Professional filmmaking knowledge for the age of AI-assisted cinema.**

FilmCrewCodex is a reusable library of professional filmmaking Skills for Claude Code and other agents compatible with the Agent Skills specification.

Its purpose is to bring the knowledge, working methods, creative principles, professional judgment, and quality standards of an entire film production crew into an AI-assisted production environment.

The project covers the complete lifecycle of film and television production: development, financing, production planning, pre-production, principal photography, post-production, quality control, delivery, and distribution.

FilmCrewCodex is not a collection of generic prompts, role-playing instructions, or predefined video generation recipes. Each Skill is intended to represent a genuine professional discipline, grounded in established filmmaking knowledge and real industry practices.

*Working name during early research: CineSkills.*

---

## 1. The Problem

Generative AI has made it possible to create images, video, dialogue, music, sound effects, and entire virtual environments.

However, access to these capabilities does not automatically produce good cinema.

A technically impressive generated shot can still fail as filmmaking.

Common problems include:

- Weak visual storytelling.
- Unconvincing performances.
- Incorrect character positioning.
- Inconsistent spatial relationships.
- Unmotivated camera movements.
- Poor shot composition.
- Unnatural reactions and body language.
- Broken screen direction and eyelines.
- Inconsistent lighting.
- Insufficient editing coverage.
- Weak emotional pacing.
- Continuity errors.
- Inconsistent character appearance.
- Unnecessary generation and regeneration costs.

These are not exclusively AI generation problems. Many are failures of filmmaking knowledge, planning, professional coordination, and quality control.

Traditional film production addresses these problems through specialized professional disciplines working together.

FilmCrewCodex aims to make that professional knowledge available to AI agents.

## 2. Vision

The long-term vision is to create a comprehensive professional knowledge framework for AI-assisted filmmaking.

An AI agent equipped with FilmCrewCodex should be able to approach a production task using the relevant knowledge and methodologies of professional filmmakers.

Depending on the task, the agent should understand:

- How a director translates dramatic intent into screen action.
- How a cinematographer uses composition, perspective, movement, and lighting to tell a story.
- How an acting coach develops believable performances.
- How a script supervisor maintains continuity.
- How a production designer creates a coherent visual world.
- How an editor evaluates whether individual shots form a convincing sequence.
- How a sound designer supports narrative and atmosphere.
- How a producer balances creative ambitions with available resources.

The objective is not to simulate the personalities of film professionals.

The objective is to make their professional competencies operational.

## 3. Core Philosophy

### Cinema comes first

Technology serves the story, not the other way around.

A shot should exist because it contributes to the film, not because an AI model is capable of generating it.

### Professional knowledge before automation

Before automating a production task, an agent must understand its purpose, constraints, dependencies, and quality requirements.

Generating an artifact is not the same as understanding what makes that artifact successful.

### Creative intent over mechanical compliance

Cinematic conventions exist for a reason, but they are not universal laws.

A professional Skill must explain:

- The principle.
- Its purpose.
- The conditions under which it applies.
- The consequences of following it.
- The reasons for deliberately departing from it.

### Quality before generation

Whenever possible, creative, spatial, continuity, and technical problems should be identified before computationally expensive production begins.

Regeneration should not substitute for preparation.

### Evidence before assumptions

Professional knowledge must be traceable to credible sources.

Established industry practices, artistic principles, architectural recommendations, and proposed AI adaptations must remain clearly distinguished.

### Independent development

FilmCrewCodex is being developed from first principles through original research into professional filmmaking.

Existing AI filmmaking prompt collections and third-party Skill libraries are not used as the foundation of the project.

## 4. Place in the Ecosystem

FilmCrewCodex is designed around a clear separation between professional knowledge, technical execution, and individual creative projects.

| Layer | Responsibility |
|---|---|
| **FilmCrewCodex** | Professional knowledge, methodologies, decision-making principles, workflows, quality standards |
| **OpenMontage** | Technical tools, integrations, execution capabilities, production infrastructure |
| **Film projects** | Scripts, characters, locations, visual identity, creative decisions, budgets, project canon |

FilmCrewCodex explains **what should be done, why it should be done, and how its quality should be evaluated**.

Production tools provide the technical capabilities necessary to execute those decisions.

Individual film projects define what is being created.

FilmCrewCodex does not depend on OpenMontage, the reference production, or any particular AI generation provider.

OpenMontage is the initial intended production integration.

The reference production is the first practical validation project.

Neither defines the limits of FilmCrewCodex.

## 5. Professional Scope

The following represents the intended research and competency coverage, not an implemented Skill catalog.

### Creative Development

- Showrunner
- Producer
- Executive Producer
- Director
- Screenwriter
- Script Editor
- Dramaturg
- Creative Producer
- Researcher

### Production Planning and Management

- Line Producer
- Production Manager
- Production Coordinator
- Assistant Director
- Production Accountant
- Location Manager
- Scheduling and resource planning
- Budget management

### Casting and Performance

- Casting Director
- Acting Coach
- Dialogue Coach
- Movement Coach
- Choreographer
- Stunt Coordinator

### Cinematography and Lighting

- Director of Photography
- Camera Operator
- Camera Assistant
- Gaffer
- Key Grip
- Lighting Technician
- Digital Imaging Technician

### Production Design and Visual Development

- Production Designer
- Art Director
- Concept Artist
- Storyboard Artist
- Previsualization Artist
- Set Designer
- Set Decorator
- Prop Master
- Costume Designer
- Hair and Makeup Designer
- Historical and Cultural Consultant

### Continuity and Production Supervision

- Script Supervisor
- Spatial continuity
- Temporal continuity
- Performance continuity
- Character and object consistency
- Production quality control

### Sound and Music

- Production Sound Mixer
- Sound Designer
- Foley Artist
- Dialogue Editor
- ADR Supervisor
- Supervising Sound Editor
- Re-recording Mixer
- Composer
- Music Supervisor

### Editing and Post-production

- Film Editor
- Assistant Editor
- Post-production Supervisor
- Colorist
- VFX Supervisor
- VFX Producer
- Compositor
- Animation Director
- Character Animator
- Finishing Artist

### Delivery and Distribution

- Mastering
- Technical quality control
- Accessibility
- Localization
- Delivery specifications
- Distribution preparation
- Audience and release strategy

The final competency catalog will be determined through research.

Not every traditional film profession necessarily requires an independent Skill. Some competencies may be combined, shared, or substantially transformed for AI-native production.

## 6. AI-Native Production Competencies

AI-assisted filmmaking introduces additional challenges that traditional production methodologies do not fully address.

FilmCrewCodex will investigate new competencies involving:

- Character identity preservation.
- Character performance reference libraries.
- Voice identity preservation.
- Reference-conditioned generation.
- Virtual actors.
- Environment reconstruction.
- Three-dimensional spatial consistency.
- Virtual blocking and previsualization.
- Camera and lens simulation.
- Temporal consistency.
- Physical plausibility.
- Generative artifact detection.
- Lip synchronization.
- Performance transfer.
- Audio replacement.
- Shot reconstruction and repair.
- Asset provenance.
- Generation reproducibility.
- Production cost optimization.
- Model capability evaluation.
- Human approval workflows.

Traditional filmmaking knowledge will remain the foundation.

AI-native methodologies will extend that foundation rather than replace it.

## 7. Skill Architecture

A FilmCrewCodex Skill is intended to be a structured professional knowledge module.

A Skill may contain:

- Professional scope and responsibilities.
- Domain knowledge.
- Professional terminology.
- Established methodologies.
- Decision-making frameworks.
- Production workflows.
- Input and output contracts.
- Collaboration requirements.
- Quality criteria.
- Review procedures.
- Common mistakes.
- Practical examples.
- Evaluation scenarios.
- References and source attribution.

A proposed module structure:

```text
skills/
  cinematographer/
    SKILL.md
    references/
    workflows/
    checklists/
    templates/
    examples/
    evaluations/
```

The final structure will be established during the research phase and validated against the Agent Skills specification.

### Progressive knowledge loading

FilmCrewCodex is intended to support progressive disclosure.

Agents should load only the professional knowledge relevant to the current task.

A cinematography task should not require loading the entire knowledge base covering financing, sound mixing, distribution, and every other filmmaking discipline.

This approach is intended to improve context efficiency, reduce unnecessary token consumption, and maintain professional focus.

### Shared knowledge

Many filmmaking principles belong to multiple disciplines.

Examples include:

- Visual storytelling.
- Dramatic structure.
- Spatial relationships.
- Screen direction.
- Emotional pacing.
- Composition.
- Performance continuity.
- Cinematic language.

Shared foundational knowledge should be maintained without unnecessary duplication across Skills.

## 8. Skills, Agents, Tools, and Workflows

FilmCrewCodex distinguishes between four separate concepts.

| Component | Purpose |
|---|---|
| **Skills** | Provide professional knowledge and methodologies |
| **Agents** | Interpret tasks, make decisions, and execute workflows |
| **Tools** | Provide technical production capabilities |
| **Workflows** | Coordinate activities, dependencies, and approvals |

A profession does not automatically require a dedicated agent.

A single agent may use multiple professional Skills to complete a complex task.

Multiple agents may be useful when independent judgment, parallel execution, or specialized review provides measurable value.

The architecture must not introduce unnecessary orchestration merely to imitate the organizational structure of a traditional film studio.

## 9. Professional Collaboration

Filmmaking is a collaborative discipline.

The quality of the finished film depends not only on individual professional competencies but also on their coordination.

FilmCrewCodex will investigate how professional responsibilities interact across departments.

This includes:

- Information handoffs.
- Artifact dependencies.
- Decision authority.
- Approval boundaries.
- Creative disagreements.
- Technical disagreements.
- Production checkpoints.
- Revision responsibilities.
- Escalation procedures.

### Illustrative scene preparation workflow

1. The Director establishes dramatic intent, character behavior, and staging.
2. The Production Designer establishes the visual environment.
3. The Cinematographer develops the visual approach and camera strategy.
4. The Acting Coach evaluates performance requirements.
5. The Previsualization Artist establishes spatial relationships and blocking.
6. The Script Supervisor verifies continuity and consistency.
7. The Film Editor evaluates coverage and editing compatibility.
8. The production workflow verifies readiness for generation.
9. Technical production tools execute the approved plan.
10. Independent reviewers evaluate the resulting material.

This is an illustrative workflow, not a mandatory universal production sequence.

Actual workflows should depend on the production context, creative requirements, available resources, and approved responsibilities.

## 10. Independent Professional Review

An agent responsible for creating an artifact should not necessarily be its only evaluator.

FilmCrewCodex will investigate independent specialist review as a mechanism for improving production quality.

Potential review dimensions include:

- Dramatic effectiveness.
- Directorial intent.
- Cinematography.
- Acting quality.
- Spatial continuity.
- Temporal continuity.
- Historical authenticity.
- Character identity.
- Physical plausibility.
- Editing compatibility.
- Sound quality.
- Technical quality.

Where appropriate, independent reviewers should evaluate an artifact without being influenced by the generating agent's reasoning.

### Classification of findings

Reviews should distinguish between:

- Objective technical defects.
- Violations of project canon.
- Violations of approved creative decisions.
- Professional recommendations.
- Subjective artistic preferences.

A deliberate creative decision must not be automatically classified as a defect merely because it differs from an established filmmaking convention.

The framework must preserve creative authority and avoid unauthorized modifications to approved artistic decisions.

## 11. Production Quality Gates

FilmCrewCodex will investigate quality gates at different stages of production.

### Pre-production gates

Verify that creative intent, geometry, character positioning, continuity, camera strategy, and required coverage are sufficiently defined before production begins.

### Pre-generation gates

Verify that the planned artifact is compatible with approved references, project canon, production requirements, and available technical capabilities.

### Post-generation gates

Evaluate actual generated artifacts for creative effectiveness, technical defects, consistency, and compliance with approved requirements.

### Sequence-level gates

Evaluate shots within the context of the edited sequence.

A successful individual shot does not necessarily contribute to a successful scene.

### Final production gates

Evaluate the finished work across narrative, visual, audio, continuity, and technical delivery dimensions.

Quality gates should identify meaningful production risks without creating unnecessary approval overhead.

## 12. Knowledge Sources and Research Integrity

FilmCrewCodex is intended to be grounded in authoritative professional sources.

Research priorities include:

- Established filmmaking textbooks.
- Recognized film schools.
- Professional guilds and associations.
- Cinematography societies.
- Technical standards organizations.
- Production handbooks.
- Interviews with experienced filmmakers.
- Documented production case studies.
- Peer-reviewed research where relevant.

Potential research sources include:

- American Society of Cinematographers.
- British Society of Cinematographers.
- Directors Guild of America.
- Writers Guild of America.
- American Cinema Editors.
- Academy of Motion Picture Arts and Sciences.
- Society of Motion Picture and Television Engineers.
- British Film Institute.
- ScreenSkills.
- AFI Conservatory.
- National Film and Television School.
- USC School of Cinematic Arts.
- Berklee College of Music.

The inclusion of an organization in this list does not imply affiliation, endorsement, or completed research.

### Research standards

- Citations must never be fabricated.
- Sources must be identified and evaluated.
- Inaccessible materials must not be represented as inspected.
- Professional claims must be traceable to supporting evidence.
- Conflicting professional approaches must be documented where relevant.
- Copyright and licensing restrictions must be respected.
- Professional knowledge must be synthesized rather than copied.
- Research gaps must remain visible.
- Proposed methodologies must not be represented as established industry practices.

The objective is to build an original professional knowledge framework, not reproduce existing textbooks or educational materials.

## 13. Evaluation and Benchmarking

FilmCrewCodex must demonstrate practical value.

The number of Skills, reference documents, or professional roles is not a measure of success.

The framework should be evaluated through controlled production experiments.

### Proposed experimental configurations

| Configuration | Description |
|---|---|
| Baseline | Agent without FilmCrewCodex |
| Single Skill | Agent using one relevant professional Skill |
| Multiple Skills | Agent using complementary professional competencies |
| Independent Review | Agent using professional Skills and independent specialist evaluation |

### Creative and production metrics

- Dramatic effectiveness.
- Cinematographic quality.
- Performance quality.
- Character consistency.
- Spatial consistency.
- Temporal consistency.
- Editing compatibility.
- Compliance with creative intent.
- Number of continuity defects.
- First-pass acceptance rate.
- Regeneration rate.
- Number of correction cycles.

### Operational metrics

- Token consumption.
- Production time.
- Review overhead.
- Generation credits.
- Generation costs.
- Cost per accepted shot.
- Cost per completed scene.
- Cost per finished minute.

Where possible, evaluation should include deterministic checks, human assessment, blind comparisons, repeatable benchmark scenarios, and direct production evidence.

LLM-generated quality scores alone are insufficient.

Experiments should also identify cases where additional professional Skills or multi-agent review do not improve results or introduce unnecessary costs.

FilmCrewCodex must earn its complexity.

## 14. Production Analytics

Professional knowledge should ultimately lead to better production outcomes.

FilmCrewCodex will investigate how production analytics can help evaluate the effectiveness of individual competencies, workflows, and quality gates.

Potential analytical dimensions include:

- Failure classification by professional discipline.
- Frequency of recurring production mistakes.
- Defects detected before and after generation.
- Regeneration causes.
- Review effectiveness.
- Skill effectiveness.
- Workflow bottlenecks.
- Production cost distribution.
- Quality versus cost trade-offs.

Production analytics infrastructure belongs to the execution environment.

FilmCrewCodex defines the professional categories and methodologies needed to interpret production evidence.

## 15. Provider Independence

FilmCrewCodex must remain independent of specific:

- AI models.
- Video generation providers.
- Image generation providers.
- Audio generation providers.
- Editing applications.
- Rendering engines.
- Commercial platforms.
- Production infrastructures.

Durable filmmaking knowledge must remain separate from implementation details that may change rapidly.

The library should remain useful as generation technologies evolve.

The current limitations of AI models must not redefine cinematic quality standards.

### Optional: cheap structured checks with Jev

FilmCrewCodex can ask [Jev](https://typesafe.ai/), TypeSafe AI's decision model, small bounded questions:
- Does this long log hide an error?
- Which skill fits this task?
- Does this spec contradict its requirements?
- Is this the same face as the reference?

Jev is off by default. It never approves, signs or spends on its own, and its key stays with the instrument, never
in FilmCrewCodex. See [docs/JEV.md](docs/JEV.md) for what it does, setup, costs and limits.

## 16. Creative Authority and Project Canon

FilmCrewCodex provides professional knowledge and recommendations.

It does not own the creative project.

The project owner retains ultimate creative authority, including decisions delegated to authorized production roles.

Project-specific authoritative information may include:

- Approved scripts.
- Character identities.
- Character biographies.
- Physical characteristics.
- Location geometry.
- Visual style.
- Historical period.
- Performance references.
- Narrative continuity.
- Approved creative decisions.
- Production budgets.

Skills must respect these constraints.

A professional recommendation does not authorize an agent to modify a project's story, characters, established canon, or approved artistic decisions.

Potential improvements must be presented through the appropriate review and approval workflow.

## 17. The reference production — First Validation Project

The reference production is the initial practical validation environment for FilmCrewCodex.

It is an AI-assisted dramatic television series intended to provide real production scenarios for evaluating the framework.

Potential validation areas include:

- Character identity and physical proportions.
- Environment geometry.
- Character blocking.
- Camera placement.
- Eyeline consistency.
- Object interaction.
- Natural human reactions.
- Performance continuity.
- Editing coverage.
- Audio synchronization.
- Production quality control.
- Generation cost optimization.

Real production challenges identified during the development of the reference production will help establish meaningful requirements and benchmark scenarios.

However, FilmCrewCodex must not become specialized exclusively for the reference production.

The framework is intended to support different genres, formats, production scales, historical periods, and visual styles.

## 18. What FilmCrewCodex Is Not

FilmCrewCodex is not:

- A video generation model.
- A film editing application.
- A rendering engine.
- A collection of generic AI prompts.
- A collection of role-playing personas.
- A predefined cinematic style.
- A provider-specific prompt engineering framework.
- An autonomous system with unrestricted creative authority.
- A replacement for production infrastructure.
- A guarantee that AI-generated content will meet professional standards.

It is a professional knowledge and methodology framework intended to support better creative decisions and measurable production improvements.

## 19. Repository Layout

### Current structure

```text
FilmCrewCodex/
├── README.md
└── research/
    └── _work/
        ├── PHASE1_BRIEF.md
        └── RESEARCH_PLAN.md
```

The `research/` directory contains the Phase 1 research deliverables as they are developed.

The `research/_work/` directory contains the research brief, research plan, progress logs, workstream notes, and source logs.

Research conventions, claim classifications, and source documentation requirements are defined in:

```text
research/_work/RESEARCH_PLAN.md
```

### Planned structure

The following is a conceptual future structure, subject to research findings and owner approval.

```text
FilmCrewCodex/
├── README.md
├── research/
├── foundations/
├── skills/
├── workflows/
├── evaluations/
├── benchmarks/
├── integrations/
├── examples/
└── docs/
```

The implemented layout is described in `docs/implementation/DECISIONS.md` (ADR-0002).

## 20. Development Roadmap

| Phase | Objective | Status |
|---|---|---|
| Phase 1 | Professional research and knowledge architecture | Done (2026-11-24) |
| Phase 2 | Agent Skills and Claude Code architecture research | Done (2026-11-24) |
| Phase 3 | Implementation: 24 professional skills, foundation, workflows, reviewer, production controls, plugin | Done at framework level (2026-11-25) — see `docs/implementation/` |
| Next | First real production validation on the reference production (separate owner authorization) | Not started |
| Later | Evidence-based refinement from real scenes; further crew agents only where evaluation shows a gain | — |

The phase split of the original roadmap (separate phases for workflows, gates, review and tool integration) was merged
into Phase 3; see `docs/implementation/PLAN.md` and `DECISIONS.md`.

## 21. Current Status

**Implemented (Phase 3, version in `VERSION`).** FilmCrewCodex now ships as a Claude Code plugin (`plugins/fcc-core`,
marketplace in `.claude-plugin/`) and as portable Agent Skills (`python3 build/build.py` → `dist/agent-skills`):

- 24 professional skills covering development, directing, cinematography, design, casting and identity, performance,
  continuity, previs, editing, colour, VFX, sound, dialogue, music, producing, delivery, AI-native generation planning,
  references, provenance and consent, model qualification, independent review and technical QC;
- a shared foundation of 40 cinematic concepts and 6 operational units, vendored into each skill;
- 13 production workflows (`/fcc-init`, `fcc-wf-scene-prep`, `fcc-wf-previs`, `fcc-wf-references`,
  `fcc-wf-shot-generation`, `fcc-wf-sequence`, `fcc-wf-sound-post`, `fcc-wf-review`, `fcc-wf-change-request`,
  `fcc-wf-breakdown`, `fcc-wf-retrospective`, `fcc-wf-finish-deliver`, `/fcc-wf-produce-scene`);
- the independent `fcc-reviewer` agent with structural blindness;
- a stdlib-only runtime that gates paid operations on owner-signed authority (approvals, delegations, consent),
  locked inputs, budget, retry limits and owner-approved configuration, plus production state and recovery.

Financing and distribution *business* (sales, marketing, investor relations) are outside the current skill set;
budgeting and delivery are covered by fcc-producing and fcc-mastering-delivery.

**Start here:** `docs/INSTALL.md` · `docs/OPERATING_GUIDE.md` · `docs/INTEGRATION.md` · `docs/KNOWN_LIMITATIONS.md` ·
`docs/implementation/FINAL_REPORT.md`.

**Not yet demonstrated:** that FilmCrewCodex produces good cinema. Implementation completeness and passing tests are
not production effectiveness; that requires real scenes under a separate production authorization.

## 22. Measures of Success

FilmCrewCodex will be successful if it demonstrably helps produce:

- Better stories.
- More convincing performances.
- Stronger visual storytelling.
- More coherent cinematic sequences.
- Fewer continuity errors.
- Fewer preventable production failures.
- Less unnecessary regeneration.
- More predictable production workflows.
- Better utilization of production resources.

Success must be visible in the finished film, not merely in the sophistication of the agent architecture.

## 23. License and Distribution

The licensing and distribution model will be established before a public release.

Third-party research materials remain subject to their respective copyrights and licensing conditions.

References to professional organizations, publications, software, or commercial platforms do not imply affiliation or endorsement.

---

## The Fundamental Principle

The history of cinema is built on more than a century of accumulated artistic knowledge, professional experience, technical innovation, and creative experimentation.

AI introduces a new set of production capabilities, but the fundamental challenge remains unchanged:

**How do we tell a story through moving images and sound in a way that makes the audience feel something?**

FilmCrewCodex exists to help AI-assisted filmmakers approach that challenge with professional knowledge, disciplined production methods, and respect for the art of cinema.

**The technology will change. The craft remains.**

---

**FilmCrewCodex — The knowledge of a film crew, available to AI agents.**

## License

Apache License 2.0 — see `LICENSE` and `NOTICE`.
