# Blueprint Skills Catalog

The collection contains 47 independent, portable [Agent Skills](https://agentskills.io/specification). Each skill is packaged in `skills/<skill-name>/` with its own `SKILL.md` and supporting files. Select one primary skill for a task; use companion skills only at their specific decision boundaries. Links between skills are navigation, not installation or runtime dependencies.

| Skill | Use it to decide | Instructions |
| --- | --- | --- |
| [Codebase Blueprint](skills/codebase-blueprint) | Where files, modules, and deployables live when structural decisions are needed | [SKILL.md](skills/codebase-blueprint/SKILL.md) |
| [Product Structure Blueprint](skills/product-structure-blueprint) | What equivalent application entities share and how they vary | [SKILL.md](skills/product-structure-blueprint/SKILL.md) |
| [Feature Blueprint](skills/feature-blueprint) | What to deliver, in what slices, and how to verify acceptance | [SKILL.md](skills/feature-blueprint/SKILL.md) |
| [API Contract Blueprint](skills/api-contract-blueprint) | What callers can rely on across interface versions | [SKILL.md](skills/api-contract-blueprint/SKILL.md) |
| [Data Model Blueprint](skills/data-model-blueprint) | What is stored, what must remain true, and how to migrate | [SKILL.md](skills/data-model-blueprint/SKILL.md) |
| [SQL Query Blueprint](skills/sql-query-blueprint) | How to write, verify, tune, and safely run SQL against a known schema | [SKILL.md](skills/sql-query-blueprint/SKILL.md) |
| [Database Operations Blueprint](skills/database-operations-blueprint) | Where SQL lives, how to access and restore it, and where to record that information | [SKILL.md](skills/database-operations-blueprint/SKILL.md) |
| [Redis Blueprint](skills/redis-blueprint) | Whether to use Redis, what to store, and how keys behave under expiry, eviction, or failure | [SKILL.md](skills/redis-blueprint/SKILL.md) |
| [UI Consistency Blueprint](skills/ui-consistency-blueprint) | Which interface conventions, patterns and states to reuse | [SKILL.md](skills/ui-consistency-blueprint/SKILL.md) |
| [Design Direction Blueprint](skills/design-direction-blueprint) | What a website or app should look like, through interviews, screenshots, and approved rules in `DESIGN.md` | [SKILL.md](skills/design-direction-blueprint/SKILL.md) |
| [Security Blueprint](skills/security-blueprint) | What must be protected and how to verify defensive controls | [SKILL.md](skills/security-blueprint/SKILL.md) |
| [Documentation Blueprint](skills/documentation-blueprint) | What readers need and where to maintain it; keep docs and agent handoff links current during work | [SKILL.md](skills/documentation-blueprint/SKILL.md) |
| [Workflow Blueprint](skills/workflow-blueprint) | Which business state transitions are valid and how recovery works | [SKILL.md](skills/workflow-blueprint/SKILL.md) |
| [Event Architecture Blueprint](skills/event-architecture-blueprint) | What asynchronous delivery, ordering, and replay can guarantee | [SKILL.md](skills/event-architecture-blueprint/SKILL.md) |
| [Configuration Blueprint](skills/configuration-blueprint) | Where settings come from and how defaults, flags, and secret references work | [SKILL.md](skills/configuration-blueprint/SKILL.md) |
| [Integration Blueprint](skills/integration-blueprint) | How to connect a provider and handle failure at its boundary | [SKILL.md](skills/integration-blueprint/SKILL.md) |
| [Observability Blueprint](skills/observability-blueprint) | How logs, metrics, traces, health checks, audit events, dashboards, and alerts stay consistent and actionable | [SKILL.md](skills/observability-blueprint/SKILL.md) |
| [Project Roadmap Blueprint](skills/project-roadmap-blueprint) | How an explicitly needed project plan is prioritized, updated, and synchronized with verified work | [SKILL.md](skills/project-roadmap-blueprint/SKILL.md) |
| [Git Operations Blueprint](skills/git-operations-blueprint) | What to commit or publish, how to verify Git operations, and what must stay local | [SKILL.md](skills/git-operations-blueprint/SKILL.md) |
| [Project Automation Blueprint](skills/project-automation-blueprint) | Which repeated project tasks are worth automating, how to create safe reusable commands, and where to document their use | [SKILL.md](skills/project-automation-blueprint/SKILL.md) |
| [Testing & Quality Blueprint](skills/testing-quality-blueprint) | Which risks to test and what evidence is sufficient | [SKILL.md](skills/testing-quality-blueprint/SKILL.md) |
| [CI/CD Blueprint](skills/ci-cd-blueprint) | How automated checks, builds, and artifact promotion are gated | [SKILL.md](skills/ci-cd-blueprint/SKILL.md) |
| [Deployment Blueprint](skills/deployment-blueprint) | How a version rolls out, when to stop, and how to recover | [SKILL.md](skills/deployment-blueprint/SKILL.md) |
| [Performance Blueprint](skills/performance-blueprint) | What to measure, where performance degrades, and how to verify improvements | [SKILL.md](skills/performance-blueprint/SKILL.md) |
| [Localization Blueprint](skills/localization-blueprint) | How language, regional conventions, and fallback behave | [SKILL.md](skills/localization-blueprint/SKILL.md) |
| [Search & Discovery Blueprint](skills/search-discovery-blueprint) | Where authoritative code and docs live and what a change may affect | [SKILL.md](skills/search-discovery-blueprint/SKILL.md) |
| [Refactoring Blueprint](skills/refactoring-blueprint) | How to improve structure without changing observable behavior | [SKILL.md](skills/refactoring-blueprint/SKILL.md) |
| [Accessibility Blueprint](skills/accessibility-blueprint) | How to make interfaces accessible and verify real user journeys | [SKILL.md](skills/accessibility-blueprint/SKILL.md) |
| [Context Memory Blueprint](skills/context-memory-blueprint) | What to retain, where to save it, and how to recover it after compaction | [SKILL.md](skills/context-memory-blueprint/SKILL.md) |
| [Web Reference Blueprint](skills/web-reference-blueprint) | How to capture a site's layout, delivered code, and interactions for later reference | [SKILL.md](skills/web-reference-blueprint/SKILL.md) |
| [Project Specification Blueprint](skills/project-specification-blueprint) | How to synthesize project evidence and agreed needs into an implementation-ready, traceable specification | [SKILL.md](skills/project-specification-blueprint/SKILL.md) |
| [Legacy Analysis Blueprint](skills/legacy-analysis-blueprint) | How to reconstruct verified AS-IS behavior, dependencies, and migration-relevant evidence | [SKILL.md](skills/legacy-analysis-blueprint/SKILL.md) |
| [Debugging Blueprint](skills/debugging-blueprint) | How to reproduce and diagnose a specific failure with controlled hypotheses | [SKILL.md](skills/debugging-blueprint/SKILL.md) |
| [Agent Orchestration Blueprint](skills/agent-orchestration-blueprint) | How to delegate bounded independent work and verify integrated results | [SKILL.md](skills/agent-orchestration-blueprint/SKILL.md) |
| [Synthetic Data Blueprint](skills/synthetic-data-blueprint) | How to generate safe, deterministic, relational synthetic records for tests and demos | [SKILL.md](skills/synthetic-data-blueprint/SKILL.md) |
| [UX Research Blueprint](skills/ux-research-blueprint) | How to research user needs, workflow friction, and evidence-backed usability improvements | [SKILL.md](skills/ux-research-blueprint/SKILL.md) |
| [Skill Validation Blueprint](skills/skill-validation-blueprint) | How to assess skill activation, method completeness, portability and behavioral evidence without duplicating validators | [SKILL.md](skills/skill-validation-blueprint/SKILL.md) |
| [Domain Modeling Blueprint](skills/domain-modeling-blueprint) | What business terms, concepts, invariants and context boundaries mean before technical representation | [SKILL.md](skills/domain-modeling-blueprint/SKILL.md) |
| [Data Pipeline Blueprint](skills/data-pipeline-blueprint) | How imports/exports/ETL handle validation, checkpoints, retries, partial failure and reconciliation | [SKILL.md](skills/data-pipeline-blueprint/SKILL.md) |
| [Privacy Governance Blueprint](skills/privacy-governance-blueprint) | Why sensitive data is processed, minimized, accessed, retained, de-identified and deleted | [SKILL.md](skills/privacy-governance-blueprint/SKILL.md) |
| [Cost Optimization Blueprint](skills/cost-optimization-blueprint) | How to measure cost per completed outcome and compare optimizations against quality guardrails | [SKILL.md](skills/cost-optimization-blueprint/SKILL.md) |
| [Dependency Management Blueprint](skills/dependency-management-blueprint) | How to inventory dependency graphs and verify version, API, ABI, plugin and service compatibility | [SKILL.md](skills/dependency-management-blueprint/SKILL.md) |
| [Runtime Lifecycle Blueprint](skills/runtime-lifecycle-blueprint) | How to manage initialization, async work, cancellation, reload, reconnect and runtime cleanup | [SKILL.md](skills/runtime-lifecycle-blueprint/SKILL.md) |
| [State Integrity Blueprint](skills/state-integrity-blueprint) | How to preserve approved mutable-state invariants under races, retries, duplicates and partial failure | [SKILL.md](skills/state-integrity-blueprint/SKILL.md) |
| [Incident Recovery Blueprint](skills/incident-recovery-blueprint) | How to contain incidents and restore verified services/data under approved RPO/RTO | [SKILL.md](skills/incident-recovery-blueprint/SKILL.md) |
| [Asset Pipeline Blueprint](skills/asset-pipeline-blueprint) | How to inventory, build, validate, cache and verify client delivery of application resources | [SKILL.md](skills/asset-pipeline-blueprint/SKILL.md) |
| [Obsidian Integration Blueprint](skills/obsidian-integration-blueprint) | How to connect canonical project documents with optional official Obsidian skills, derived views, and authorized pinned setup | [SKILL.md](skills/obsidian-integration-blueprint/SKILL.md) |

## Combining skills

Start with the immediate task, not the entire catalog. For a feature spanning several layers, use Feature Blueprint to define the outcome and acceptance criteria, then consult only the skills covering changed boundaries. Carry findings forward as links to the repository's existing contracts and decisions, not as duplicate documents. A companion skill is advisory; it does not grant authorization or expand the user's request.

See the [collection guide](GUIDE.md) for routing suggestions, examples, and manual smoke checks. For project work, link the selected skill and the exact project records from the project's instruction entry point.

For project-scoped OpenCode and Codex role configurations, see the separate [Blueprint Agent Collection](agents/README.md). Agents route work to skills; they do not replace or bundle skill methods.

For large or new-project specification work, start with Project Specification, then consult Documentation for source authority, Feature for implementation slices, Codebase for structure, Project Roadmap for approved sequencing, and only the domain skills affected by the requirements.

For a legacy-system specification, first establish verified AS-IS behavior with Legacy Analysis; use UX Research for actual user workflows, Project Specification to reconcile evidence with approved needs, then Feature and domain skills for implementation. Debugging handles one concrete failure, Synthetic Data supplies safe fixtures, and Agent Orchestration coordinates only work that can genuinely proceed independently.
