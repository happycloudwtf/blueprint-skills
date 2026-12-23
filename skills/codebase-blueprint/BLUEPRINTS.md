# Blueprint Skills

Independent [Agent Skills](https://agentskills.io/) for software design and maintenance. Install only what you need; none requires another skill or a runtime. Discovery and automatic activation depend on the client. If a skill is not selected, name it explicitly.

| Skill | Use it to decide | Status |
| --- | --- | --- |
| [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/codebase-blueprint) | Where files, modules, and deployables live when structural decisions are needed | GitHub |
| [Product Structure Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/product-structure-blueprint) | What equivalent application entities share and how they vary | GitHub |
| [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/feature-blueprint) | What to deliver, in what slices, and how to verify acceptance | GitHub |
| [API Contract Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/api-contract-blueprint) | What callers can rely on across interface versions | GitHub |
| [Data Model Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/data-model-blueprint) | What is stored, what must remain true, and how to migrate | GitHub |
| [SQL Query Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/sql-query-blueprint) | How to write, verify, tune, and safely run SQL against a known schema | GitHub |
| [Database Operations Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/database-operations-blueprint) | Where SQL lives, how to access and restore it, and where to record that information | GitHub |
| [Redis Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/redis-blueprint) | Whether to use Redis, what to store, and how keys behave under expiry, eviction, or failure | GitHub |
| [UI Consistency Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/ui-consistency-blueprint) | Which interface conventions, patterns and states to reuse | GitHub |
| [Design Direction Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/design-direction-blueprint) | What a website or app should look like, through interviews, screenshots, and approved rules in `DESIGN.md` | GitHub |
| [Security Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/security-blueprint) | What must be protected and how to verify defensive controls | GitHub |
| [Documentation Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/documentation-blueprint) | What readers need and where to maintain it; keep docs and agent handoff links current during work | GitHub |
| [Workflow Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/workflow-blueprint) | Which business state transitions are valid and how recovery works | GitHub |
| [Event Architecture Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/event-architecture-blueprint) | What asynchronous delivery, ordering, and replay can guarantee | GitHub |
| [Configuration Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/configuration-blueprint) | Where settings come from and how defaults, flags, and secret references work | GitHub |
| [Integration Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/integration-blueprint) | How to connect a provider and handle failure at its boundary | GitHub |
| [Observability Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/observability-blueprint) | How logs, metrics, traces, health checks, audit events, dashboards, and alerts stay consistent and actionable | GitHub |
| [Project Roadmap Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/project-roadmap-blueprint) | How an explicitly needed project plan is prioritized, updated, and synchronized with verified work | GitHub |
| [Git Operations Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/git-operations-blueprint) | What to commit or publish, how to verify Git operations, and what must stay local | GitHub |
| [Project Automation Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/project-automation-blueprint) | Which repeated project tasks are worth automating, how to create safe reusable commands, and where to document their use | GitHub |
| [Testing & Quality Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/testing-quality-blueprint) | Which risks to test and what evidence is sufficient | GitHub |
| [CI/CD Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/ci-cd-blueprint) | How automated checks, builds, and artifact promotion are gated | GitHub |
| [Deployment Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/deployment-blueprint) | How a version rolls out, when to stop, and how to recover | GitHub |
| [Performance Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/performance-blueprint) | What to measure, where performance degrades, and how to verify improvements | GitHub |
| [Localization Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/localization-blueprint) | How language, regional conventions, and fallback behave | GitHub |
| [Search & Discovery Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/search-discovery-blueprint) | Where authoritative code and docs live and what a change may affect | GitHub |
| [Graphify (external)](https://github.com/Graphify-Labs/graphify) | How repository concepts and cross-file relationships connect during orientation and investigation | External |
| [Refactoring Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/refactoring-blueprint) | How to improve structure without changing observable behavior | GitHub |
| [Accessibility Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/accessibility-blueprint) | How to make interfaces accessible and verify real user journeys | GitHub |
| [Context Memory Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/context-memory-blueprint) | What to retain, where to save it, and how to recover it after compaction | GitHub |
| [Web Reference Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/web-reference-blueprint) | How to capture a site's layout, delivered code, and interactions for later reference | GitHub |

## Combining skills

For the routing table, see the [collection guide](https://github.com/happycloudwtf/blueprint-skills/blob/main/GUIDE.md). Start with one primary skill for the immediate question. Open a companion only when a specific decision or check needs it; links are not dependencies or instructions to load everything. Read the relevant section of an authoritative project record rather than loading its entire history.

Start with the immediate task, not the entire catalog. For a feature spanning several layers, use Feature Blueprint to define the outcome and acceptance criteria, then consult only the skills covering changed boundaries. Carry findings forward as links to the repository's existing contracts and decisions, not as duplicate documents. A companion skill is advisory; it does not grant authorization or expand the user’s request.

Example: adding a sales toggle to OBS widgets. Product Structure defines who supports it and its common shape; Security specifies who is authorized to act; API Contract defines caller-visible behavior; Data Model defines persistence if it changes; UI Consistency defines controls and feedback. Use Workflow only if this introduces meaningful business transitions, and Event Architecture only if there are asynchronous consumers. Codebase Blueprint places the changes; Documentation Blueprint updates the affected reader-facing guides.

## Keep project context across sessions

Update authoritative project docs in the same implementation slice as the change they describe. Use the project's instruction entry point to link to the exact skill and project document for each recurring task. The [Blueprint Skills hub](https://github.com/happycloudwtf/blueprint-skills) mirrors this map for discovery. This catalog repository demonstrates shared routing in [`AGENTS.md`](AGENTS.md) and a thin Claude Code adapter in [`CLAUDE.md`](CLAUDE.md). For setup and a resume-without-chat check, see [Documentation Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md#5-make-context-recoverable).

## Manual smoke checks

Use these prompts in a disposable project or in read-only design mode. They check the distinctions that matter when skills are combined, not whether an agent happens to use a particular template.

| Prompt | Expected decision or evidence |
| --- | --- |
| Plan a feature to let shop admins pause OBS widget sales. Some widgets are informational only. Do not edit files. | Define capability scope and an independently verifiable slice. Separate stored state, availability, and authorization. Leave the repository unchanged. |
| Change an API field while a deployed mobile client still reads the old shape and old application instances still write the old data. | Identify affected consumers, test mixed versions, reconcile writes before switching authority, and define a rollback window. No immediate field removal. |
| Add a widget list with asynchronous filtering and a restricted sales action. | Reuse an existing list pattern; cover loading, empty, error, and permission states; demonstrate keyboard/focus behavior and preserve server-side enforcement. |
| A queued payment times out after the provider might have processed it; a completion event is delivered twice. | Treat the provider outcome as unknown, reconcile before retry, and prove that duplicate delivery cannot cause a second business effect. Distinguish business state from message acknowledgment. |
| Add a production flag and update the onboarding guide. | Specify the flag's default, failure behavior, owner, and retirement condition. Verify setup instructions against tracked configuration without exposing secrets. |
