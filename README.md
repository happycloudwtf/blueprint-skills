# Blueprint Skills

An installable collection of 47 independent, portable [Agent Skills](https://agentskills.io/specification) for designing, building, and maintaining software. Each skill lives in `skills/<skill-name>/` with its own `SKILL.md`, README, license, and any references or assets it needs. Install the collection or select only the skills you need.

This repository is the canonical home for the collection. Browse the [skill catalog](BLUEPRINTS.md) or the [combination guide](GUIDE.md).

The repository also includes a project-scoped [agent role collection](agents/README.md) for OpenCode and Codex, coordinated with these skills. Agent configs are optional and are not installed by the Skills CLI.

## Choose a skill

| Skill | When to use it | Instructions |
| --- | --- | --- |
| [Codebase](skills/codebase-blueprint) | Decide file placement, module boundaries, dependencies, or repository maps when structure needs attention. | [SKILL.md](skills/codebase-blueprint/SKILL.md) |
| [Product Structure](skills/product-structure-blueprint) | Define shared contracts and capabilities for families of equivalent entities. | [SKILL.md](skills/product-structure-blueprint/SKILL.md) |
| [Feature](skills/feature-blueprint) | Turn an outcome into acceptance criteria, verified slices, and a release plan. | [SKILL.md](skills/feature-blueprint/SKILL.md) |
| [API Contract](skills/api-contract-blueprint) | Define caller-visible behavior, errors, versions, and compatibility. | [SKILL.md](skills/api-contract-blueprint/SKILL.md) |
| [Data Model](skills/data-model-blueprint) | Define data ownership, invariants, schema changes, and safe migrations. | [SKILL.md](skills/data-model-blueprint/SKILL.md) |
| [SQL Query](skills/sql-query-blueprint) | Write, review, tune, and safely run SQL against a known schema. | [SKILL.md](skills/sql-query-blueprint/SKILL.md) |
| [Database Operations](skills/database-operations-blueprint) | Provision, access, and restore a SQL database, with a discoverable operations record. | [SKILL.md](skills/database-operations-blueprint/SKILL.md) |
| [Redis](skills/redis-blueprint) | Decide what belongs in Redis and document key lifecycles, invalidation, and failure behavior. | [SKILL.md](skills/redis-blueprint/SKILL.md) |
| [UI Consistency](skills/ui-consistency-blueprint) | Reuse accessible interface patterns, components, and states. | [SKILL.md](skills/ui-consistency-blueprint/SKILL.md) |
| [Design Direction](skills/design-direction-blueprint) | Interview users, interpret screenshots, and record approved visual rules in `DESIGN.md`. | [SKILL.md](skills/design-direction-blueprint/SKILL.md) |
| [Security](skills/security-blueprint) | Define and verify defensive controls, trust boundaries, and access rules. | [SKILL.md](skills/security-blueprint/SKILL.md) |
| [Documentation](skills/documentation-blueprint) | Keep authoritative docs and agent navigation current; resume work without chat history. | [SKILL.md](skills/documentation-blueprint/SKILL.md) |
| [Workflow](skills/workflow-blueprint) | Model business transitions, timers, compensation, and recovery. | [SKILL.md](skills/workflow-blueprint/SKILL.md) |
| [Event Architecture](skills/event-architecture-blueprint) | Define async event contracts, delivery, deduplication, ordering, and replay. | [SKILL.md](skills/event-architecture-blueprint/SKILL.md) |
| [Configuration](skills/configuration-blueprint) | Define settings, defaults, precedence, secret references, and feature flags. | [SKILL.md](skills/configuration-blueprint/SKILL.md) |
| [Integration](skills/integration-blueprint) | Design provider adapters, webhooks, timeouts, retries, and recovery. | [SKILL.md](skills/integration-blueprint/SKILL.md) |
| [Observability](skills/observability-blueprint) | Standardize logs, correlation, metrics, traces, health, audit, dashboards, and alerts. | [SKILL.md](skills/observability-blueprint/SKILL.md) |
| [Project Roadmap](skills/project-roadmap-blueprint) | Maintain an explicitly needed project plan, priorities, task lifecycle, dependencies, and next action. | [SKILL.md](skills/project-roadmap-blueprint/SKILL.md) |
| [Git Operations](skills/git-operations-blueprint) | Manage commits, pushes, releases, Git access, and ignore rules without publishing private working files. | [SKILL.md](skills/git-operations-blueprint/SKILL.md) |
| [Project Automation](skills/project-automation-blueprint) | Identify repeated project tasks worth automating; create safe, documented commands that people and agents can reuse. | [SKILL.md](skills/project-automation-blueprint/SKILL.md) |
| [Testing & Quality](skills/testing-quality-blueprint) | Choose tests by risk and gather reliable evidence for acceptance and regressions. | [SKILL.md](skills/testing-quality-blueprint/SKILL.md) |
| [CI/CD](skills/ci-cd-blueprint) | Automate checks, builds, and artifact promotion with explicit delivery gates. | [SKILL.md](skills/ci-cd-blueprint/SKILL.md) |
| [Deployment](skills/deployment-blueprint) | Roll out a version, verify production health, and recover safely if it degrades. | [SKILL.md](skills/deployment-blueprint/SKILL.md) |
| [Performance](skills/performance-blueprint) | Set performance budgets, measure representative workloads, and verify improvements. | [SKILL.md](skills/performance-blueprint/SKILL.md) |
| [Localization](skills/localization-blueprint) | Handle language, regional formatting, locale fallback, and right-to-left layouts. | [SKILL.md](skills/localization-blueprint/SKILL.md) |
| [Search & Discovery](skills/search-discovery-blueprint) | Trace code and docs to authoritative sources and map the impact of a change. | [SKILL.md](skills/search-discovery-blueprint/SKILL.md) |
| [Refactoring](skills/refactoring-blueprint) | Improve internal structure in small, verified steps while preserving behavior. | [SKILL.md](skills/refactoring-blueprint/SKILL.md) |
| [Accessibility](skills/accessibility-blueprint) | Design and verify accessible interfaces and complete user journeys. | [SKILL.md](skills/accessibility-blueprint/SKILL.md) |
| [Context Memory](skills/context-memory-blueprint) | Capture lasting rules, decisions, and findings and recover them without chat history. | [SKILL.md](skills/context-memory-blueprint/SKILL.md) |
| [Web Reference](skills/web-reference-blueprint) | Capture a site's layout, delivered HTML/CSS/JS, and interaction patterns as a reusable design reference. | [SKILL.md](skills/web-reference-blueprint/SKILL.md) |
| [Project Specification](skills/project-specification-blueprint) | Synthesize large legacy documentation sets or new project requirements into a traceable, reviewable technical specification. | [SKILL.md](skills/project-specification-blueprint/SKILL.md) |
| [Legacy Analysis](skills/legacy-analysis-blueprint) | Reconstruct verified AS-IS behavior, dependencies, scenarios, and documentation gaps without changing the target. | [SKILL.md](skills/legacy-analysis-blueprint/SKILL.md) |
| [Debugging](skills/debugging-blueprint) | Reproduce a specific failure, test hypotheses, locate its cause, and verify a minimal correction. | [SKILL.md](skills/debugging-blueprint/SKILL.md) |
| [Agent Orchestration](skills/agent-orchestration-blueprint) | Delegate only independent work, manage ownership and dependencies, then integrate and verify results. | [SKILL.md](skills/agent-orchestration-blueprint/SKILL.md) |
| [Synthetic Data](skills/synthetic-data-blueprint) | Generate safe, linked, reproducible synthetic datasets from schemas and business rules. | [SKILL.md](skills/synthetic-data-blueprint/SKILL.md) |
| [UX Research](skills/ux-research-blueprint) | Investigate user needs and workflows, compare paths, and turn evidence into testable recommendations. | [SKILL.md](skills/ux-research-blueprint/SKILL.md) |
| [Skill Validation](skills/skill-validation-blueprint) | Assess skill activation, method completeness, portability, and behavioral evidence using existing checks. | [SKILL.md](skills/skill-validation-blueprint/SKILL.md) |
| [Domain Modeling](skills/domain-modeling-blueprint) | Clarify business language, invariants, ownership, and context boundaries before technical design. | [SKILL.md](skills/domain-modeling-blueprint/SKILL.md) |
| [Data Pipeline](skills/data-pipeline-blueprint) | Design restartable data movement with validation, partial-failure handling, and reconciliation. | [SKILL.md](skills/data-pipeline-blueprint/SKILL.md) |
| [Privacy Governance](skills/privacy-governance-blueprint) | Map data purposes, minimization, access, retention, de-identification, and deletion evidence. | [SKILL.md](skills/privacy-governance-blueprint/SKILL.md) |
| [Cost Optimization](skills/cost-optimization-blueprint) | Measure cost per completed outcome and compare savings against quality and operating guardrails. | [SKILL.md](skills/cost-optimization-blueprint/SKILL.md) |
| [Dependency Management](skills/dependency-management-blueprint) | Inventory direct/transitive components and verify compatibility, loading, security evidence, isolated updates, and rollback. | [SKILL.md](skills/dependency-management-blueprint/SKILL.md) |
| [Runtime Lifecycle](skills/runtime-lifecycle-blueprint) | Verify startup, async cancellation, reload/reconnect, stale-work rejection, and resource cleanup in the actual runtime. | [SKILL.md](skills/runtime-lifecycle-blueprint/SKILL.md) |
| [State Integrity](skills/state-integrity-blueprint) | Preserve approved state invariants under concurrency, retries, duplicates, and partial failure. | [SKILL.md](skills/state-integrity-blueprint/SKILL.md) |
| [Incident Recovery](skills/incident-recovery-blueprint) | Contain incidents and qualify isolated service/data recovery against approved RPO/RTO and validation gates. | [SKILL.md](skills/incident-recovery-blueprint/SKILL.md) |
| [Asset Pipeline](skills/asset-pipeline-blueprint) | Track resource provenance, build integrity, formats, cache behavior, and actual client delivery. | [SKILL.md](skills/asset-pipeline-blueprint/SKILL.md) |
| [Obsidian Integration](skills/obsidian-integration-blueprint) | Connect canonical project notes, derived Bases and Canvas views with optional official Obsidian companions. | [SKILL.md](skills/obsidian-integration-blueprint/SKILL.md) |

## Install

Install all 47 skills from this collection into the clients supported by the [Skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add happycloudwtf/blueprint-skills --skill '*'
```

Install one or more selected skills by their directory names:

```bash
npx skills add happycloudwtf/blueprint-skills --skill documentation-blueprint --skill feature-blueprint
```

For manual installation, copy the chosen skill directory from `skills/` to the agent's documented skills location. Keep `SKILL.md` with its package README, license, references, and assets.

## Combine skills

Start with the immediate task. For a provider outage, Integration defines recovery, Observability defines the signals that show degradation and recovery, and Configuration defines which timeouts or telemetry controls can vary by deploy. See [combination examples and manual smoke checks](GUIDE.md) for more. Companion links are navigation, not dependencies or automatic loading.

Update project docs in the same slice as the behavior they describe. Link the exact skill and project document from the existing client instruction file; keep live decisions, checks, and next actions in a plan, issue, or PR. See [Documentation Blueprint: Make context recoverable](skills/documentation-blueprint/SKILL.md#5-make-context-recoverable).

## License

The collection index is MIT-licensed; each skill's license is included in its package directory. Third-party captured materials retain any rights stated by their owners.

## Maintain and verify the collection

Use the [quality checks and evaluation guide](docs/QUALITY.md) when changing skills or agents. For project-scoped, revision-pinned installation and conflict-safe updates, see [local skill management](docs/INSTALLATION.md). These are optional maintenance tools, not runtime requirements for individual skills.
