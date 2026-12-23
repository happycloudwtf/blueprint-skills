# Blueprint Skills

An installable collection of 31 independent, portable [Agent Skills](https://agentskills.io/specification) for designing, building, and maintaining software. Each skill lives in `skills/<skill-name>/` with its own `SKILL.md`, README, license, and any references or assets it needs. Install the collection or select only the skills you need.

This repository is the canonical home for the collection. Browse the [skill catalog](BLUEPRINTS.md) or the [combination guide](GUIDE.md).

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

## Install

Install all 31 skills from this collection into the clients supported by the [Skills CLI](https://github.com/vercel-labs/skills):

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
