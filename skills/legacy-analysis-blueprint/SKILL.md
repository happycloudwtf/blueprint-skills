---
name: legacy-analysis-blueprint
description: Analyzes existing or legacy systems to reconstruct verified current behavior, module and scenario maps, hidden dependencies, defects, and code-documentation gaps. Use before modernization, migration, replacement, or changes where behavior is poorly understood. Do not use to implement changes, infer runtime behavior from source alone, or treat historical behavior as an approved requirement.
license: MIT
---

# Legacy Analysis Blueprint

Build an evidence-backed AS-IS model of an existing system without changing it. Treat source code, documentation, tests, configuration, runtime observations, and stakeholder accounts as different kinds of evidence. Label what each can and cannot prove.

## Scope and related skills

This skill owns read-only reconstruction of present and historical system behavior, module relationships, critical scenarios, dependencies, defects, and evidence gaps.

- Use [Search & Discovery Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/search-discovery-blueprint/SKILL.md) for targeted symbol, source-of-truth, and impact tracing; this skill assembles those findings into an AS-IS model.
- Use [Project Specification Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-specification-blueprint/SKILL.md) when verified AS-IS evidence must be reconciled with new requirements and turned into a specification.
- Use [Debugging Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/debugging-blueprint/SKILL.md) when the assignment is to reproduce and isolate a specific failure rather than map system behavior broadly.
- Use [UX Research Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ux-research-blueprint/SKILL.md) when actual user tasks, workarounds, frequency, or friction must be observed with users.
- Use [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md) for proposed target structure; do not present that target design as an AS-IS finding.

Each companion is optional. Search & Discovery locates evidence; Legacy Analysis interprets it within a bounded system map.

## Workflow

### 1. Set a read-only boundary

1. Confirm the systems, repositories, revisions, environments, capabilities, and time period in scope.
2. Record access limits and whether runtime observation is permitted. Prefer a disposable or read-only environment.
3. Do not edit code, configuration, data, jobs, or production state. Do not run commands that mutate the target. Ask before any observation that could create side effects or load.
4. State the questions the analysis must answer and what evidence would be sufficient.

### 2. Inventory evidence and coverage

Inspect project instructions, entry points, manifests, architecture maps, documentation indexes, deployment units, tests, migrations, event and API schemas, jobs, and ownership records. Search the authorized revision for routes, identifiers, state transitions, external systems, scheduled work, feature flags, and legacy names. Record examined locations and skipped or inaccessible areas.

Classify each claim as source-declared, test-observed, configuration-derived, runtime-observed, user-reported, historical, inferred, conflicting, or unknown. A passing test proves only the tested setup and assertion. Source inspection proves a possible path, not that it is active in a deployed environment. A document proves its own stated intent and status, not current execution.

### 3. Trace modules and dependencies

Map deployables, modules, data stores, APIs, queues, batch jobs, external providers, operators, and user entry points. Trace important dependencies in both directions: inputs and upstream authorities, then outputs, consumers, side effects, and recovery paths. Separate static references from runtime/configuration-dependent links. Include cross-cutting dependencies such as shared tables, scheduled exports, permissions, reports, and operational procedures when evidence supports them.

For each dependency, record evidence, environment or condition, owner if known, and confidence. Mark unresolved dynamic dispatch, external consumers, manual steps, and uninspected deployments as unknown; do not turn a missing search result into proof of absence.

### 4. Reconstruct representative scenarios

For each in-scope critical task, trace trigger → actor/permission → modules → state and data changes → side effects → observable outcome → error/recovery. Include boundary and failure scenarios that alter migration or replacement risk. Separate documented intent, implemented path, tested path, and observed use. If user workarounds or task frequency matter, collect them through UX Research rather than inferring them from code.

### 5. Reconcile defects and contradictions

Compare documents, code, tests, configuration, and permitted observations. Record each mismatch with both claims, source locations, scope/version, impact, and the evidence needed to resolve it. Classify confirmed defects separately from risky behavior, stale documentation, suspected defects, and open questions. Do not silently fix a defect or normalize an inconsistency during analysis.

### 6. Deliver the AS-IS package and verify it

Use the [AS-IS report outline](assets/as-is-report-template.md) when a persisted report is requested. Include:

- system boundary and explicit analysis scope/revision;
- module/deployable/dependency map with evidence and unknown edges;
- representative scenarios and current state/side-effect behavior;
- confirmed defects, code-documentation drift, historical behavior, and open questions;
- coverage limits, evidence types, and next investigation steps.

Check that every material claim has a precise citation, that inference is visibly labeled, that the map does not imply unverified deployment, and that no target design or approved requirement is smuggled into the AS-IS report. State that the target system was not modified and identify any checks not performed.

## Error handling

- If repository or runtime access is unavailable, narrow the report to provided evidence and label runtime behavior unverified.
- If the revision or deployment environment is unknown, do not combine findings into a single current-state claim; list the ambiguity.
- If references point to unavailable systems, record the dependency and the missing evidence rather than guessing its contract.
- If a safe read-only observation cannot distinguish competing behaviors, request an authorized sandbox, owner confirmation, or additional artifact.


For an Obsidian Canvas representation of recovered behavior, use [Obsidian Integration](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/obsidian-integration-blueprint/SKILL.md); map verified sources and label unconfirmed relationships without duplicating module records.

## Completion evidence

- Provide observed/inferred classifications, route-to-evidence map, gaps and parity checks.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
