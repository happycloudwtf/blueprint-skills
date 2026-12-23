---
name: feature-blueprint
description: >-
  Plan, implement, verify, or review a new feature or meaningful change to existing behavior.
  Use when asked to scope a capability, assess its impact, compare approaches, split delivery
  into vertical slices, define acceptance criteria, or prepare rollout and rollback. Work
  across languages and product types; use a lightweight pass for small, reversible changes.
license: MIT
---

# Feature Blueprint

Deliver an observable improvement without breaking behavior people or systems already rely on. Use one feature record to connect the outcome, decisions, slices, checks, and release plan. Follow local repository instructions and use its existing conventions and artifacts.

## Choose the depth and stop point

For a legacy system whose current behavior or user workflows are not yet verified, use [Legacy Analysis Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/legacy-analysis-blueprint/SKILL.md) for the technical AS-IS baseline and [UX Research Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/ux-research-blueprint/SKILL.md) for direct user evidence. Return here once the desired outcome can be scoped and accepted.

When implementation spans independent areas with clear file ownership, use [Agent Orchestration Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/agent-orchestration-blueprint/SKILL.md) to coordinate contributors. Keep acceptance and integration responsibility in this feature record.

For a project-wide specification or a large evidence set whose current behavior and requirements have not yet been reconciled, start with [Project Specification Blueprint](https://github.com/happycloudwtf/blueprint-skills/tree/main/skills/project-specification-blueprint). Use this skill after the baseline is understood to define feature scope, vertical slices, acceptance evidence, and release/recovery planning.

- **Plan only:** Inspect and propose; do not edit implementation or execute rollout or rollback. For review, report evidence-backed findings and what would block acceptance or release.
- **Small and reversible:** State the outcome, expected behavior, affected area, and a focused regression check. If implementation is requested, make and verify the change; no separate design document needed.
- **Cross-boundary or high-risk:** Use the full workflow for public contracts, shared or durable data, authorization, multiple owners, or hard-to-reverse effects. Surface required decisions and approvals before crossing those boundaries. A request to implement is not permission to deploy, mutate production data, or notify external parties.

## 1. Discover the outcome and current behavior

Identify the actor (person, client, or system), the job they need to complete, the current friction, and the observable result that would help. Inspect relevant entry points, callers, tests, contracts, docs, and similar features before designing. Trace one representative path from trigger to outcome, including state changes and side effects. Name the source of each important claim (path, test, spec, or stakeholder input).

Separate **observed facts**, **assumptions**, and **open decisions**. Note conflicts between code, docs, and expected behavior. Ask only questions that change scope, compatibility, permissions, or recovery. For a low-risk uncertainty, state a reversible assumption and proceed within the requested mode. If an unresolved choice could lose data or break a supported consumer, stop that part and identify the decision owner.

## 2. Map impact and coordinate specialists

For each affected surface, record current behavior, proposed change, consumers or owners, compatibility risk, and the evidence needed to clear it. Check direct and indirect callers, old and new versions running together, failure and retry paths, and persisted or externally visible effects. Mark a high-risk surface unknown rather than assuming it is unaffected.

Consult only relevant sibling skills when available. They own the detail for their surface; this skill keeps the cross-surface decisions, dependencies, and acceptance criteria in one place. If a sibling is absent, apply the same check using repository standards; do not install anything as part of this workflow.

| Changed surface | Companion skill and handoff |
| --- | --- |
| Modules or dependency boundaries | `codebase-blueprint`: placement and responsibility |
| Repeated entities or capabilities | `product-structure-blueprint`: canonical shape and invariants |
| Public requests, responses, errors, or versioning | `api-contract-blueprint`: consumer-visible compatibility |
| Persistence, lifecycle, or migration | `data-model-blueprint`: integrity, backfill, and mixed-version safety |
| New or changed SQL service, consequential query, or Redis state | [Database Operations](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/database-operations-blueprint/SKILL.md) for target, access and recovery; [SQL Query](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/sql-query-blueprint/SKILL.md) for SQL correctness and execution evidence; [Redis](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/redis-blueprint/SKILL.md) for keys, invalidation and outages. Link the affected project records from the feature slice. |
| Events, queues, or asynchronous consumers | `event-architecture-blueprint`: schema, ordering, retries, and duplicates |
| External systems or providers | `integration-blueprint`: failure handling and ownership |
| User interface or interaction | `ui-consistency-blueprint`: existing patterns, states, and accessibility |
| New or unresolved visual direction | [Design Direction Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/design-direction-blueprint/SKILL.md): interview and approved rules; link acceptance criteria to the relevant design record section without duplicating it |
| Multi-step process or human handoff | `workflow-blueprint`: transitions, ownership, and recovery |
| Flags, defaults, or environment settings | `configuration-blueprint`: precedence and safe defaults |
| Permissions, trust boundaries, or sensitive data | `security-blueprint`: access, privacy, and misuse resistance |
| Health signals or troubleshooting | `observability-blueprint`: signals, thresholds, and alerts |
| User, developer, or operator guidance | `documentation-blueprint`: docs, examples, and runbooks |
| A repeated operator or maintenance task should become a reusable command | [Project Automation](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-automation-blueprint/SKILL.md): assess whether to automate, define the command contract, verify safeguards, and link it from existing project docs |

## 3. Define requirements and compare approaches

Define in-scope behavior, explicit non-goals, constraints, and invariants. Preserve existing behavior unless a change or deprecation is explicitly agreed. Capture measurable nonfunctional requirements where relevant (e.g., latency budget, accessibility, data retention, or throughput); do not invent targets. Distinguish product success after release from acceptance of the implementation.

For meaningful choices, compare the smallest viable change or reuse against a credible alternative; include deferring or doing nothing when that could be the right call. Compare outcome coverage, consistency with the codebase, compatibility, delivery and operating costs, and reversibility. Recommend one option, explain what it trades away, and note what evidence would change the recommendation. Use a time-boxed investigation if a key uncertainty cannot be resolved from existing evidence; state its question and decision rule.

## 4. Define acceptance criteria and slice vertically

Write observable, independently checkable criteria before implementation. Use `Given <state and actor>, when <action>, then <observable result>` or an equivalent testable statement. Specify relevant negative behavior and unchanged state as well as success. Cover permissions, boundaries, failures, retries, and compatibility only where they matter. Avoid implementation details unless they are actual constraints.

- Give each criterion a stable ID on multi-slice work (e.g., `AC-1`), and map it to a slice and check.
- If selecting checks is non-trivial, use [Testing & Quality](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md) and file `criterion → check → result/evidence or gap` in the existing feature record. For routine changes, use the repository's focused checks without loading another skill.
- Start with the narrowest end-to-end behavior through all layers it needs. Each slice should be independently reviewable and verifiable, with existing behavior still working. A slice may be merged but kept unavailable until dependencies, checks, or approvals are ready.
- Order slices by dependencies and risk. Allow an enabling step (e.g., additive schema change) where necessary; name the slice it unblocks, its independent safety check, and when transitional code is removed. Do not count layer-by-layer scaffolding as delivered capability.

## 5. Implement and verify one slice at a time

1. Confirm prerequisites and capture a baseline for behavior likely to regress using the repository's existing checks.
2. Reuse local patterns and change only what the slice needs. Keep contracts, tests, configuration, and docs aligned. Avoid unrelated cleanup and new dependencies without a clear need.
3. Run focused automated or manual checks first, then relevant integration, contract, end-to-end, or broader regression checks. For affected boundaries, verify the failure path, state invariants, and compatibility as well as the happy path. Record environment, command or steps, result, and criterion ID. Distinguish `pass`, `fail`, and `not run`; explain missing evidence and who needs to obtain it. Do not label an implementation accepted based on planned checks.
4. Before closing the slice, update affected authoritative docs in the same change and save verification evidence and the next step in the feature record. Do not defer relevant updates to a final documentation pass. If no documentation claim changed, leave docs untouched.
5. Review the diff against scope and impact. If evidence changes scope, risk, or compatibility, update the plan and resolve the decision before proceeding with affected slices.

## 6. Plan release, rollback, and ownership

Separate **implemented**, **verified**, **ready to release**, and **released**. For a routine change, record how to revert it and recheck behavior. For larger changes, specify deployment and activation order, cohort or exposure, required sign-offs, and what to measure, where, over which window, and who decides to proceed, pause, or back out. If a threshold is not known, assign it to an owner before rollout rather than fabricating one.

Define rollback before release: trigger, operator, action order, and checks that confirm recovery. Distinguish disabling future behavior from undoing existing writes, queued work, events, or external effects. For durable changes, prove compatibility with the last supported version before relying on binary rollback; use additive changes, idempotent backfills, and delayed cleanup where appropriate. If reversal is unsafe, describe containment and a tested recovery or forward-fix path, and call out any remaining irreversible effects. Verify recovery in an appropriate non-production environment when practical. Assign owners for monitoring, cleanup, and follow-ups.

## Context-compaction-safe handoff

Keep the feature record in the repository's existing issue, plan, or pull request—not only in chat. At each meaningful checkpoint record exact relative paths, relevant skill links, decisions and reasons, completed and verified slices, commands and results, unresolved questions, approvals, and one concrete next action. Before handing off or expecting context compaction, update it and link the authoritative documents. On resume, read the project instruction entry point (`AGENTS.md`, `CLAUDE.md`, or the client’s documented equivalent), then the feature record and only the linked contracts/docs needed for the next action. Treat summaries as pointers; confirm important facts against the current files and diff.

## Feature record and handoff

Use the existing issue, plan, or pull request when available. For multi-slice implementation without a task record, keep a short repository-local plan at a path consistent with project conventions and give its exact path in the handoff. For small completed changes or read-only requests, a Markdown response and the existing sources may suffice; do not write files in read-only mode. Keep only applicable sections.

```markdown
## Outcome and scope
Actor, current behavior and evidence, desired outcome, non-goals.
## Impacts and decisions
Affected areas/owners, constraints, options and rationale, assumptions and unresolved questions.
## Slices and acceptance
Slice → behavior; dependencies; criteria IDs and expected results.
## Verification
Criterion → check, environment, result, evidence or gap.
## Release and recovery
Sequence, exposure, go/no-go signals, rollback trigger/action/recovery check, owners.
## Status and next action
What is implemented, verified, or released; blockers, approvals, and follow-ups.
```


## Completion evidence

- Link outcome, approved scope, acceptance criteria, observed checks and release conditions.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
