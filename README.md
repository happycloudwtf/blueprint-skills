# Blueprint Skills

A catalog of independent, portable [Agent Skills](https://agentskills.io/specification) for designing, building, and maintaining software. This hub is documentation, not an installer or a skill bundle. Each skill lives in its own repository and can be installed independently.

For repository orientation and cross-file questions, also consider the external open-source [Graphify](https://github.com/Graphify-Labs/graphify) skill. It builds a local, queryable knowledge graph and complements these task-oriented blueprints; it is not part of this collection or the install block below.

## Choose a skill

| Skill | When to use it | Instructions |
| --- | --- | --- |
| [Codebase](https://github.com/happycloudwtf/codebase-blueprint) | Decide file placement, module boundaries, dependencies, or repository maps when structure needs attention. | [SKILL.md](https://github.com/happycloudwtf/codebase-blueprint/blob/main/SKILL.md) |
| [Product Structure](https://github.com/happycloudwtf/product-structure-blueprint) | Define shared contracts and capabilities for families of equivalent entities. | [SKILL.md](https://github.com/happycloudwtf/product-structure-blueprint/blob/main/SKILL.md) |
| [Feature](https://github.com/happycloudwtf/feature-blueprint) | Turn an outcome into acceptance criteria, verified slices, and a release plan. | [SKILL.md](https://github.com/happycloudwtf/feature-blueprint/blob/main/SKILL.md) |
| [API Contract](https://github.com/happycloudwtf/api-contract-blueprint) | Define caller-visible behavior, errors, versions, and compatibility. | [SKILL.md](https://github.com/happycloudwtf/api-contract-blueprint/blob/main/SKILL.md) |
| [Data Model](https://github.com/happycloudwtf/data-model-blueprint) | Define data ownership, invariants, schema changes, and safe migrations. | [SKILL.md](https://github.com/happycloudwtf/data-model-blueprint/blob/main/SKILL.md) |
| [SQL Query](https://github.com/happycloudwtf/sql-query-blueprint) | Write, review, tune, and safely run SQL against a known schema. | [SKILL.md](https://github.com/happycloudwtf/sql-query-blueprint/blob/main/SKILL.md) |
| [Database Operations](https://github.com/happycloudwtf/database-operations-blueprint) | Provision, access, and restore a SQL database, with a discoverable operations record. | [SKILL.md](https://github.com/happycloudwtf/database-operations-blueprint/blob/main/SKILL.md) |
| [Redis](https://github.com/happycloudwtf/redis-blueprint) | Decide what belongs in Redis and document key lifecycles, invalidation, and failure behavior. | [SKILL.md](https://github.com/happycloudwtf/redis-blueprint/blob/main/SKILL.md) |
| [UI Consistency](https://github.com/happycloudwtf/ui-consistency-blueprint) | Reuse accessible interface patterns, components, and states. | [SKILL.md](https://github.com/happycloudwtf/ui-consistency-blueprint/blob/main/SKILL.md) |
| [Design Direction](https://github.com/happycloudwtf/design-direction-blueprint) | Interview users, interpret screenshots, and record approved visual rules in `DESIGN.md`. | [SKILL.md](https://github.com/happycloudwtf/design-direction-blueprint/blob/main/SKILL.md) |
| [Security](https://github.com/happycloudwtf/security-blueprint) | Define and verify defensive controls, trust boundaries, and access rules. | [SKILL.md](https://github.com/happycloudwtf/security-blueprint/blob/main/SKILL.md) |
| [Documentation](https://github.com/happycloudwtf/documentation-blueprint) | Keep authoritative docs and agent navigation current; resume work without chat history. | [SKILL.md](https://github.com/happycloudwtf/documentation-blueprint/blob/main/SKILL.md) |
| [Workflow](https://github.com/happycloudwtf/workflow-blueprint) | Model business transitions, timers, compensation, and recovery. | [SKILL.md](https://github.com/happycloudwtf/workflow-blueprint/blob/main/SKILL.md) |
| [Event Architecture](https://github.com/happycloudwtf/event-architecture-blueprint) | Define async event contracts, delivery, deduplication, ordering, and replay. | [SKILL.md](https://github.com/happycloudwtf/event-architecture-blueprint/blob/main/SKILL.md) |
| [Configuration](https://github.com/happycloudwtf/configuration-blueprint) | Define settings, defaults, precedence, secret references, and feature flags. | [SKILL.md](https://github.com/happycloudwtf/configuration-blueprint/blob/main/SKILL.md) |
| [Integration](https://github.com/happycloudwtf/integration-blueprint) | Design provider adapters, webhooks, timeouts, retries, and recovery. | [SKILL.md](https://github.com/happycloudwtf/integration-blueprint/blob/main/SKILL.md) |
| [Observability](https://github.com/happycloudwtf/observability-blueprint) | Standardize logs, correlation, metrics, traces, health, audit, dashboards, and alerts. | [SKILL.md](https://github.com/happycloudwtf/observability-blueprint/blob/main/SKILL.md) |
| [Project Roadmap](https://github.com/happycloudwtf/project-roadmap-blueprint) | Maintain an explicitly needed project plan, priorities, task lifecycle, dependencies, and next action. | [SKILL.md](https://github.com/happycloudwtf/project-roadmap-blueprint/blob/main/SKILL.md) |
| [Git Operations](https://github.com/happycloudwtf/git-operations-blueprint) | Manage commits, pushes, releases, Git access, and ignore rules without publishing private working files. | [SKILL.md](https://github.com/happycloudwtf/git-operations-blueprint/blob/main/SKILL.md) |
| [Project Automation](https://github.com/happycloudwtf/project-automation-blueprint) | Identify repeated project tasks worth automating; create safe, documented commands that people and agents can reuse. | [SKILL.md](https://github.com/happycloudwtf/project-automation-blueprint/blob/main/SKILL.md) |
| [Testing & Quality](https://github.com/happycloudwtf/testing-quality-blueprint) | Choose tests by risk and gather reliable evidence for acceptance and regressions. | [SKILL.md](https://github.com/happycloudwtf/testing-quality-blueprint/blob/main/SKILL.md) |
| [CI/CD](https://github.com/happycloudwtf/ci-cd-blueprint) | Automate checks, builds, and artifact promotion with explicit delivery gates. | [SKILL.md](https://github.com/happycloudwtf/ci-cd-blueprint/blob/main/SKILL.md) |
| [Deployment](https://github.com/happycloudwtf/deployment-blueprint) | Roll out a version, verify production health, and recover safely if it degrades. | [SKILL.md](https://github.com/happycloudwtf/deployment-blueprint/blob/main/SKILL.md) |
| [Performance](https://github.com/happycloudwtf/performance-blueprint) | Set performance budgets, measure representative workloads, and verify improvements. | [SKILL.md](https://github.com/happycloudwtf/performance-blueprint/blob/main/SKILL.md) |
| [Localization](https://github.com/happycloudwtf/localization-blueprint) | Handle language, regional formatting, locale fallback, and right-to-left layouts. | [SKILL.md](https://github.com/happycloudwtf/localization-blueprint/blob/main/SKILL.md) |
| [Search & Discovery](https://github.com/happycloudwtf/search-discovery-blueprint) | Trace code and docs to authoritative sources and map the impact of a change. | [SKILL.md](https://github.com/happycloudwtf/search-discovery-blueprint/blob/main/SKILL.md) |
| [Graphify (external)](https://github.com/Graphify-Labs/graphify) | Build and query a knowledge graph when repository structure and cross-file relationships need broader orientation. | [SKILL.md](https://github.com/Graphify-Labs/graphify/blob/v8/skills/graphify/SKILL.md) |
| [Refactoring](https://github.com/happycloudwtf/refactoring-blueprint) | Improve internal structure in small, verified steps while preserving behavior. | [SKILL.md](https://github.com/happycloudwtf/refactoring-blueprint/blob/main/SKILL.md) |
| [Accessibility](https://github.com/happycloudwtf/accessibility-blueprint) | Design and verify accessible interfaces and complete user journeys. | [SKILL.md](https://github.com/happycloudwtf/accessibility-blueprint/blob/main/SKILL.md) |
| [Context Memory](https://github.com/happycloudwtf/context-memory-blueprint) | Capture lasting rules, decisions, and findings and recover them without chat history. | [SKILL.md](https://github.com/happycloudwtf/context-memory-blueprint/blob/main/SKILL.md) |
| [Web Reference](https://github.com/happycloudwtf/web-reference-blueprint) | Capture a site's layout, delivered HTML/CSS/JS, and interaction patterns as a reusable design reference. | [SKILL.md](https://github.com/happycloudwtf/web-reference-blueprint/blob/main/SKILL.md) |

## Install the collection

The collection lists 30 skills. Run the lines you need from your project directory. The [Skills CLI](https://github.com/vercel-labs/skills#install-a-skill) may prompt you to choose which agents to install to.

```bash
npx skills add happycloudwtf/codebase-blueprint
npx skills add happycloudwtf/product-structure-blueprint
npx skills add happycloudwtf/feature-blueprint
npx skills add happycloudwtf/api-contract-blueprint
npx skills add happycloudwtf/data-model-blueprint
npx skills add happycloudwtf/sql-query-blueprint
npx skills add happycloudwtf/database-operations-blueprint
npx skills add happycloudwtf/redis-blueprint
npx skills add happycloudwtf/ui-consistency-blueprint
npx skills add happycloudwtf/design-direction-blueprint
npx skills add happycloudwtf/security-blueprint
npx skills add happycloudwtf/documentation-blueprint
npx skills add happycloudwtf/workflow-blueprint
npx skills add happycloudwtf/event-architecture-blueprint
npx skills add happycloudwtf/configuration-blueprint
npx skills add happycloudwtf/integration-blueprint
npx skills add happycloudwtf/observability-blueprint
npx skills add happycloudwtf/project-roadmap-blueprint
npx skills add happycloudwtf/git-operations-blueprint
npx skills add happycloudwtf/project-automation-blueprint
npx skills add happycloudwtf/testing-quality-blueprint
npx skills add happycloudwtf/ci-cd-blueprint
npx skills add happycloudwtf/deployment-blueprint
npx skills add happycloudwtf/performance-blueprint
npx skills add happycloudwtf/localization-blueprint
npx skills add happycloudwtf/search-discovery-blueprint
npx skills add happycloudwtf/refactoring-blueprint
npx skills add happycloudwtf/accessibility-blueprint
npx skills add happycloudwtf/context-memory-blueprint
npx skills add happycloudwtf/web-reference-blueprint
```

## Combine skills

Start with the immediate task. For a provider outage, Integration defines recovery, Observability defines the signals that show degradation and recovery, and Configuration defines which timeouts or telemetry controls can vary by deploy. See [combination examples and manual smoke checks](GUIDE.md) for more. Companion links are navigation, not dependencies or automatic loading.

Update project docs in the same slice as the behavior they describe. Link the exact skill and project document from the existing client instruction file; keep live decisions, checks, and next actions in a plan, issue, or PR. See [Documentation Blueprint: Make context recoverable](https://github.com/happycloudwtf/documentation-blueprint/blob/main/SKILL.md#5-make-context-recoverable).

## License

MIT. See [LICENSE](LICENSE). Each linked repository carries its own license.
