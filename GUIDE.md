# Combining Blueprint Skills

Use the smallest useful set; links do not install or load another skill.

| Situation | Start with | Add when needed |
| --- | --- | --- |
| New cross-layer feature | [Feature Blueprint](https://github.com/happycloudwtf/feature-blueprint/blob/main/SKILL.md) | Codebase, Product Structure, API, Data Model, UI, Security, Observability, Documentation |
| Provider or webhook integration | [Integration Blueprint](https://github.com/happycloudwtf/integration-blueprint/blob/main/SKILL.md) | Configuration for deploy values, Event Architecture for delivery, Observability for signals, Security for trust |
| Async business process | [Workflow Blueprint](https://github.com/happycloudwtf/workflow-blueprint/blob/main/SKILL.md) | Event Architecture for transport, API/Data Model for boundaries, Observability for recovery signals |
| Production settings or flag | [Configuration Blueprint](https://github.com/happycloudwtf/configuration-blueprint/blob/main/SKILL.md) | Security for secret policy, Observability for safe telemetry and flag-health signals |
| Logs, metrics, traces, probes or alerts | [Observability Blueprint](https://github.com/happycloudwtf/observability-blueprint/blob/main/SKILL.md) | API for error semantics, Security for audit/data access, Integration for provider boundaries, Documentation for runbooks |
| Project planning and task sequencing | [Project Roadmap Blueprint](https://github.com/happycloudwtf/project-roadmap-blueprint/blob/main/SKILL.md) | Feature for implementation slices, Codebase for boundaries, Documentation for authoritative project records, plus only the domain skills affected by the item |
| Commits, pushes, tags, or releases | [Git Operations Blueprint](https://github.com/happycloudwtf/git-operations-blueprint/blob/main/SKILL.md) | Feature for verification, Project Roadmap for release sequencing, Documentation for release notes, Security for credential policy |

For a real project, record the chosen skills and exact project-document links in its `AGENTS.md`, `CLAUDE.md`, or documented client entry point. Put decisions, evidence, unresolved questions, and the next action in the task record.
