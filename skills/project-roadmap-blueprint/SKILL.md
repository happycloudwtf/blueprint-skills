---
name: project-roadmap-blueprint
description: Create and maintain a living project roadmap for AI-assisted software work. Use for explicit roadmap or backlog requests, project-wide prioritization, dependencies, milestones, task lifecycle, and recovery of planned work. Reuse an existing planning source and keep its status aligned with evidence. Do not create a roadmap or change unrelated task states merely to complete a small, self-contained request.
---

# Project Roadmap Blueprint

Treat the roadmap as the project's navigational source of truth for planned work. Keep it useful for both people and AI: every meaningful item has a location, a state, a reason, a next action, and enough context to resume without relying on chat history.

This skill is the primary planning and coordination layer. It does not replace specialized skills: route structure questions to Codebase, implementation slices to Feature, contracts to API Contract, and so on. Companion links are navigation, not automatic dependencies.

When roadmap planning depends on reconciling a large documentation corpus or agreeing a project-level requirements baseline, use [Project Specification Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/project-specification-blueprint) first. Keep approval and priority decisions in the roadmap's existing source of truth.

When planning reveals the same bounded maintenance action is recurring, consult [Project Automation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-automation-blueprint/SKILL.md) to assess a reusable command. Keep prioritization and task state here; do not add automation work unless its value and owner justify it.

## 1. Establish the roadmap before planning changes

Inspect the repository and existing planning material before creating or changing a roadmap:

- identify the project purpose, deployables, users, current milestone, active work, and known constraints;
- find the existing roadmap, plan, issue tracker conventions, task record, `PROJECT.md`, `AGENTS.md`, `CLAUDE.md`, README, decisions, and release notes;
- identify completed, active, blocked, deferred, cancelled, and unknown work from evidence, not assumptions;
- check the current branch, diff, tests, and recent relevant history when available;
- preserve an established source of truth instead of creating a competing roadmap file.

If the request needs a roadmap and none exists, create the smallest useful one in the project's established documentation location. Prefer a root `ROADMAP.md` when no equivalent exists and project conventions allow it. Do not create a roadmap for a self-contained request or just to duplicate an issue tracker; keep one authoritative status source.

## 2. Use a navigable hierarchy

Organize the roadmap from broad intent to executable work. Adapt names to the project, but keep the levels distinguishable:

- **Section** — a major product, system, or lifecycle area, such as Platform, User Experience, Operations, or Quality.
- **Category** — a coherent capability or outcome within a section.
- **Subcategory** — a smaller domain or workstream when a category needs further navigation.
- **Milestone** — a time-bounded or outcome-bounded checkpoint that groups related deliverables.
- **Task** — an independently actionable, verifiable unit of work.
- **Subtask** — a necessary step that is too small or dependent to stand alone as a task.

Do not add hierarchy for appearance. Skip empty levels, avoid deeply nested trees, and split an item when it has different owners, dependencies, acceptance evidence, or reasons to change. A task must not hide an unrelated bundle of work merely because it sits under one heading.

Use stable identifiers for roadmap items, for example `PLAT-012` or `OBS-004`. Do not recycle identifiers after deletion or cancellation. Keep titles outcome-oriented and specific enough to distinguish neighboring work.

A portable item may use this shape:

```markdown
- [ ] `API-012` **Define versioned error responses**
  - status: `planned`
  - priority: `high`
  - category: API / Contracts
  - depends-on: `DATA-004`
  - owner: `unassigned`
  - acceptance: callers can distinguish validation, authorization, and transient failures
  - next: inspect current handlers and client consumers
  - links: `docs/api-errors.md`, `api-contract-blueprint/SKILL.md`
```

The exact syntax may follow an existing tracker or project convention. Preserve machine-readable status and IDs if the roadmap is consumed by scripts or other tools.

## 3. Decide where new work belongs

When the user says “добавь в план”, “add this to the roadmap”, or gives an equivalent request:

1. restate the requested outcome briefly;
2. inspect the existing hierarchy for the best section, category, subcategory, milestone, and related item;
3. search for duplicates, completed equivalents, open blockers, and linked implementation or documentation;
4. create a new item only if the work is genuinely new;
5. otherwise update the existing item, split it, add a subtask, or record the request as a follow-up;
6. choose a stable ID, state, priority, dependencies, and a concrete next action;
7. explain the placement and any assumption when the location is not obvious.

Infer placement from the item's primary outcome and change boundary, not from the words used in the request. If it spans several areas, create one outcome task and link specialized subtasks rather than duplicating the same work in multiple categories. Ask only when ambiguity could cause expensive or irreversible planning; otherwise make a documented, reversible assumption.

Do not silently turn an idea into an active commitment. Use `idea`, `candidate`, or `planned` when scope or priority is not yet accepted.

## 4. Manage lifecycle and ordering

Use a small, explicit state vocabulary and define transitions consistently:

- `idea` — captured, not yet evaluated;
- `planned` — accepted into the roadmap but not started;
- `ready` — sufficiently specified and unblocked for execution;
- `in-progress` — actively being worked on;
- `blocked` — cannot proceed; name the blocker and the unblocking action;
- `in-review` — implementation or documentation awaits review/verification;
- `done` — acceptance evidence exists and linked docs/state are updated;
- `deferred` — intentionally postponed with a reason or revisit condition;
- `cancelled` — intentionally not to be done, with the decision recorded.

Opening a task means creating or moving it into an actionable state with an owner or next actor, scope, acceptance evidence, and known dependencies. Closing a task requires checking the acceptance condition, relevant tests or other evidence, changed documentation, and remaining follow-up. Never mark work `done` because code was written alone. Reopen `done` when evidence is invalid, the acceptance condition changed, or follow-up reveals incomplete behavior; preserve the history and reason.

Order work using user impact, risk, dependencies, enablement value, and readiness. Identify the first next action explicitly. Prefer a thin vertical slice that can be verified end to end over a long list of disconnected foundations. Do not invent dates, estimates, owners, or commitments without evidence; mark unknowns.

For each active item, maintain:

- why it matters and the intended outcome;
- current state and last meaningful update;
- acceptance criteria or completion evidence;
- dependencies, blockers, and affected consumers;
- exact relevant files, contracts, decisions, or skill links;
- the next smallest action;
- follow-up work that is deliberately out of scope.

## 5. Keep roadmap and implementation synchronized

During work, update the roadmap in the same slice as meaningful progress:

1. before implementation, move the selected item to `ready` or `in-progress`, refine scope, and record the next action;
2. when scope changes, split or revise the item and record why rather than hiding the change in prose;
3. when blocked, use `blocked`, name the missing decision/dependency, and add the unblocking action;
4. after implementation, update status, evidence, links, and remaining work;
5. close only after required acceptance criteria have passing evidence or are explicitly waived by their authorized owner. If evidence is missing, keep the item `in-review` or `blocked` and name the missing check and owner. Record optional limitations separately; recording a limitation does not satisfy a required criterion.

Link to exact project files and relevant specialized `SKILL.md` documents. Keep decisions, commands/results, unresolved questions, and the next action in the project's existing issue, plan, PR, or roadmap record. Do not paste transient chat summaries into the roadmap. Keep the roadmap navigational; put detailed requirements, architecture, API, data, security, and operational contracts in their authoritative documents.

## 6. Choose the next action and recover context

At the beginning of a session or after context loss:

1. read the project instruction entry point;
2. read the roadmap and the active item's linked documents;
3. verify the current repository state against the recorded status;
4. select the highest-priority unblocked `ready` or `in-progress` item;
5. state the first concrete action before making changes.

When several items compete, explain the ordering briefly and do not start unrelated work without updating the selected item. If the roadmap conflicts with the repository, repository evidence wins: reconcile the roadmap immediately and record the correction.

At handoff, leave one unambiguous next action, not merely “continue work”. A good next action names the target, boundary, and verification, such as “inspect the existing webhook retry adapter, then add the timeout contract test before changing delivery code.”

## 7. Coordinate specialized skills

Consult only the skills needed by the selected roadmap item:

- [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md) — placement, boundaries, and decomposition;
- [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) — outcome, slices, acceptance, and implementation verification;
- [Documentation Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/documentation-blueprint/SKILL.md) — authoritative docs and recoverable handoffs;
- [Product Structure](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/product-structure-blueprint/SKILL.md) — product capabilities and domain groupings;
- [API Contract](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/api-contract-blueprint/SKILL.md) — caller-visible interfaces and compatibility;
- [Data Model](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) — ownership, invariants, and migrations;
- [UI Consistency](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ui-consistency-blueprint/SKILL.md) — interface patterns and states;
- [Security](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/security-blueprint/SKILL.md) — trust boundaries, permissions, and controls;
- [Workflow](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/workflow-blueprint/SKILL.md) — business transitions and recovery;
- [Event Architecture](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/event-architecture-blueprint/SKILL.md) — asynchronous delivery and replay;
- [Configuration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/configuration-blueprint/SKILL.md) — settings, flags, and secret references;
- [Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/integration-blueprint/SKILL.md) — provider boundaries and failure behavior;
- [Observability](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/observability-blueprint/SKILL.md) — logs, metrics, traces, health, audit, dashboards, and alerts.

The roadmap skill coordinates these skills but does not automatically install, invoke, or override them.

## Roadmap review checklist

Before creating or changing a roadmap item, verify:

- [ ] The item has one clear outcome and a stable ID.
- [ ] It is in the correct section/category/subcategory without duplicated work.
- [ ] State, priority, owner/next actor, and next action are explicit.
- [ ] Dependencies, blockers, affected consumers, and assumptions are recorded.
- [ ] Acceptance evidence is specific enough to close the item honestly.
- [ ] The order reflects impact, risk, dependencies, and readiness.
- [ ] The roadmap remains consistent with repository evidence and authoritative docs.
- [ ] Closed items link to verification and documentation evidence.
- [ ] Deferred, cancelled, and reopened work retains a reason and history.
- [ ] The change does not create a second competing source of truth.

Report the selected item, placement, state transition, reason, dependencies, exact changed paths, evidence, and next action. Do not claim completion for unverified work.


For an Obsidian Bases view of existing task records, use [Obsidian Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/obsidian-integration-blueprint/SKILL.md); derive the view from canonical task properties instead of creating a second roadmap.

## Completion evidence

- Link current status, dependencies, verification and next action without inventing approvals.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.


## Optional deterministic helper

For an existing machine-readable task manifest, check task IDs, dependencies, cycles, and declared completion evidence before relying on its status. Use the existing roadmap as the authority; do not create a second canonical plan merely for the checker. See [`check_roadmap.py` input, command and limits](scripts/README.md). Run only within the authorized scope; if the helper or input is unavailable, state the limitation and use the relevant manual checks.
