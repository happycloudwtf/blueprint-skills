# Combining Blueprint Skills

Use the smallest useful set; links do not install or load another skill.

Follow established placement for routine edits; use Codebase when a structural decision is needed. Use Product Structure for a family with a shared contract, rather than a single unrelated entity. Use Project Roadmap for an explicit planning need or existing planned work, not to create a roadmap for a self-contained request.

| Situation | Start with | Add when needed |
| --- | --- | --- |
| New cross-layer feature | [Feature Blueprint](https://github.com/happycloudwtf/feature-blueprint/blob/main/SKILL.md) | Codebase, Product Structure, API, Data Model, UI, Security, Observability, Documentation |
| Provider or webhook integration | [Integration Blueprint](https://github.com/happycloudwtf/integration-blueprint/blob/main/SKILL.md) | Configuration for deploy values, Event Architecture for delivery, Observability for signals, Security for trust |
| Async business process | [Workflow Blueprint](https://github.com/happycloudwtf/workflow-blueprint/blob/main/SKILL.md) | Event Architecture for transport, API/Data Model for boundaries, Observability for recovery signals |
| Production settings or flag | [Configuration Blueprint](https://github.com/happycloudwtf/configuration-blueprint/blob/main/SKILL.md) | Security for secret policy, Observability for safe telemetry and flag-health signals |
| Logs, metrics, traces, probes or alerts | [Observability Blueprint](https://github.com/happycloudwtf/observability-blueprint/blob/main/SKILL.md) | API for error semantics, Security for audit/data access, Integration for provider boundaries, Documentation for runbooks |
| Project planning and task sequencing | [Project Roadmap Blueprint](https://github.com/happycloudwtf/project-roadmap-blueprint/blob/main/SKILL.md) | Feature for implementation slices, Codebase for boundaries, Documentation for authoritative project records, plus only the domain skills affected by the item |
| Commits, pushes, tags, or releases | [Git Operations Blueprint](https://github.com/happycloudwtf/git-operations-blueprint/blob/main/SKILL.md) | Feature for verification, Project Roadmap for release sequencing, Documentation for release notes, Security for credential policy |
| Test strategy or regression coverage | [Testing & Quality Blueprint](https://github.com/happycloudwtf/testing-quality-blueprint/blob/main/SKILL.md) | Feature for acceptance criteria, API Contract for consumer guarantees, CI/CD to run the checks |
| PR checks, builds, or artifact promotion | [CI/CD Blueprint](https://github.com/happycloudwtf/ci-cd-blueprint/blob/main/SKILL.md) | Testing & Quality for test selection, Git Operations for tags, Deployment for rollout and recovery |
| Rollout, migration sequencing, or rollback | [Deployment Blueprint](https://github.com/happycloudwtf/deployment-blueprint/blob/main/SKILL.md) | CI/CD for promotion gates, Data Model for schema compatibility, Observability for health signals |
| Slow responses, resource pressure, or capacity limits | [Performance Blueprint](https://github.com/happycloudwtf/performance-blueprint/blob/main/SKILL.md) | Observability for measurement, Testing & Quality for regression checks |
| New locale, translation workflow, or RTL layout | [Localization Blueprint](https://github.com/happycloudwtf/localization-blueprint/blob/main/SKILL.md) | UI Consistency for reusable patterns, Accessibility for language and keyboard checks |
| Find the authoritative code or assess change impact | [Search & Discovery Blueprint](https://github.com/happycloudwtf/search-discovery-blueprint/blob/main/SKILL.md) | Codebase for intended boundaries, Documentation for fixing navigation gaps |
| Orient in an unfamiliar repository or trace cross-file relationships | [Graphify](https://github.com/Graphify-Labs/graphify/blob/v8/skills/graphify/SKILL.md) | Search & Discovery for source-of-truth verification, Codebase for intended boundaries, Documentation for maintained navigation |
| Improve structure without changing behavior | [Refactoring Blueprint](https://github.com/happycloudwtf/refactoring-blueprint/blob/main/SKILL.md) | Search & Discovery for callers, Testing & Quality for characterization, Codebase for placement |
| Keyboard, assistive technology, or accessibility review | [Accessibility Blueprint](https://github.com/happycloudwtf/accessibility-blueprint/blob/main/SKILL.md) | UI Consistency for component patterns, Localization for localized user journeys |
| Capture a website's layout and interactions for later use | [Web Reference Blueprint](https://github.com/happycloudwtf/web-reference-blueprint/blob/main/SKILL.md) | UI Consistency for adapting patterns, Accessibility for interaction checks, Documentation for reference navigation |
| A lasting correction, decision, or finding emerges during work | [Context Memory Blueprint](https://github.com/happycloudwtf/context-memory-blueprint/blob/main/SKILL.md) | Documentation for authoritative records, Project Roadmap for next actions, Git Operations for keeping private notes local |

For a real project, record the chosen skills and exact project-document links in its `AGENTS.md`, `CLAUDE.md`, or documented client entry point. Put decisions, evidence, unresolved questions, and the next action in the task record.
