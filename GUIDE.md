# Combining Blueprint Skills

Use the smallest useful set; links do not install or load another skill. For routine work, choose one primary skill. Load a companion only when the task crosses its boundary or its owner is needed for a specific decision or check. Follow exact links to relevant sections and project records; do not read the whole collection, reload already-reviewed material, or duplicate canonical facts. All collection skills live under [`skills/`](skills/); the [catalog](BLUEPRINTS.md) is the collection map.

Follow established placement for routine edits; use Codebase when a structural decision is needed. Use Product Structure for a family with a shared contract, rather than a single unrelated entity. Use Project Roadmap for an explicit planning need or existing planned work, not to create a roadmap for a self-contained request.

| Situation | Start with | Add when needed |
| --- | --- | --- |
| New cross-layer feature | [Feature Blueprint](skills/feature-blueprint/SKILL.md) | Codebase, Product Structure, API, Data Model, UI, Security, Observability, Documentation |
| Synthesize a large documentation corpus or new-project requirements into a technical specification | [Project Specification Blueprint](skills/project-specification-blueprint/SKILL.md) | Documentation for source inventory; Feature for delivery slices; Codebase and domain skills for concrete architecture/contracts; Project Roadmap only for approved work |
| Change data ownership, table constraints, or migration shape | [Data Model Blueprint](skills/data-model-blueprint/SKILL.md) | SQL Query for affected query checks; Database Operations for live access and restore; Redis when derived keys change |
| Write, debug, tune or safely run a SQL query | [SQL Query Blueprint](skills/sql-query-blueprint/SKILL.md) | Data Model for schema and migrations; Database Operations for access and recovery; Redis if writes invalidate cached data |
| Provision or recover SQL, including protected database admin tools | [Database Operations Blueprint](skills/database-operations-blueprint/SKILL.md) | Data Model for table ownership; Deployment for rollout; Documentation and Context Memory for recoverable runbooks |
| Decide whether to use Redis or design cache/key behavior | [Redis Blueprint](skills/redis-blueprint/SKILL.md) | SQL Query and Database Operations for the source of truth; Event Architecture for delivery; Observability for pressure and outage signals |
| Define visual direction, interpret supplied screenshots, or decide how an undocumented element should look | [Design Direction Blueprint](skills/design-direction-blueprint/SKILL.md) | UI Consistency to implement and verify approved rules; Web Reference only to inspect a live site; Accessibility to verify interaction |
| Provider or webhook integration | [Integration Blueprint](skills/integration-blueprint/SKILL.md) | Configuration for deploy values, Event Architecture for delivery, Observability for signals, Security for trust |
| Business process with meaningful transitions or recovery, synchronous or async | [Workflow Blueprint](skills/workflow-blueprint/SKILL.md) | Event Architecture if asynchronous transport is involved; API/Data Model for boundaries; Observability for recovery signals |
| Define a setting or feature flag's sources, defaults, and failure behavior | [Configuration Blueprint](skills/configuration-blueprint/SKILL.md) | Security for secret policy; Deployment when planning a live change |
| Logs, metrics, traces, probes or alerts | [Observability Blueprint](skills/observability-blueprint/SKILL.md) | API for error semantics, Security for audit/data access, Integration for provider boundaries, Documentation for runbooks |
| Project planning and task sequencing | [Project Roadmap Blueprint](skills/project-roadmap-blueprint/SKILL.md) | Feature for implementation slices, Codebase for boundaries, Documentation for authoritative project records, plus only the domain skills affected by the item |
| Commits, pushes, tags, or releases | [Git Operations Blueprint](skills/git-operations-blueprint/SKILL.md) | Feature for verification, Project Roadmap for release sequencing, Documentation for release notes, Security for credential policy |
| The same project operation keeps being repeated by people or agents | [Project Automation Blueprint](skills/project-automation-blueprint/SKILL.md) | Git Operations for Git publication; CI/CD and Deployment for approved build/release flows; Documentation for command discovery |
| Test strategy or regression coverage | [Testing & Quality Blueprint](skills/testing-quality-blueprint/SKILL.md) | Feature for acceptance criteria, API Contract for consumer guarantees, CI/CD to run the checks |
| PR checks, builds, or artifact promotion | [CI/CD Blueprint](skills/ci-cd-blueprint/SKILL.md) | Testing & Quality for test selection, Git Operations for tags, Deployment for rollout and recovery |
| Rollout, migration sequencing, live flag activation, or rollback | [Deployment Blueprint](skills/deployment-blueprint/SKILL.md) | CI/CD for promotion gates; Data Model for schema compatibility; Database Operations for SQL recovery readiness; Observability for health signals |
| Slow responses, resource pressure, or capacity limits | [Performance Blueprint](skills/performance-blueprint/SKILL.md) | Observability for measurement, Testing & Quality for regression checks |
| New locale, translation workflow, or RTL layout | [Localization Blueprint](skills/localization-blueprint/SKILL.md) | UI Consistency for reusable patterns, Accessibility for language and keyboard checks |
| Find the authoritative code or assess change impact | [Search & Discovery Blueprint](skills/search-discovery-blueprint/SKILL.md) | Codebase for intended boundaries, Documentation for fixing navigation gaps |
| Explore broad repository relationships when a graph exists or building one is useful and authorized | [Graphify](https://github.com/Graphify-Labs/graphify/blob/v8/skills/graphify/SKILL.md) | Search & Discovery to verify against current sources; use targeted search first for a narrow lookup |
| Improve structure without changing behavior | [Refactoring Blueprint](skills/refactoring-blueprint/SKILL.md) | Search & Discovery for callers, Testing & Quality for characterization, Codebase for placement |
| Keyboard, assistive technology, or accessibility review | [Accessibility Blueprint](skills/accessibility-blueprint/SKILL.md) | UI Consistency for component patterns, Localization for localized user journeys |
| Capture a website's layout and interactions for later use | [Web Reference Blueprint](skills/web-reference-blueprint/SKILL.md) | Design Direction when observations need user approval as product rules; Documentation for reference navigation |
| A lasting correction, decision, or finding emerges during work | [Context Memory Blueprint](skills/context-memory-blueprint/SKILL.md) | Documentation for authoritative records, Project Roadmap for next actions, Git Operations for keeping private notes local |

For a real project, record the chosen skills and exact project-document links in its `AGENTS.md`, `CLAUDE.md`, or documented client entry point. Put decisions, evidence, unresolved questions, and the next action in the task record.

### Routing smoke checks

- **Read-only slow-query review:** start with SQL Query and the relevant schema section. Use the runbook only if target/access details are needed; do not run a load test or edit records.
- **Backfill with an outbox and cached data:** start with SQL Query; bring in Event Architecture and Redis to verify how bypassed effects are reconciled before authorizing execution. Link the resulting checks from the change record, not a copy of every contract.
- **New session after choosing a database host:** start at the project instructions, follow the exact environment entry in the runbook, and find the schema purpose and pending access/restore checks without reading the full collection. An endpoint is not permission to connect.
