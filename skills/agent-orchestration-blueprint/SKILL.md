---
name: agent-orchestration-blueprint
description: Plans and coordinates bounded work across AI agents, parallel tasks, or human-agent contributors. Use when explicit delegation can reduce elapsed time or provide independent review, especially across separable file or research boundaries. Do not use for small sequential tasks, require a specific model/platform, or create extra agents without measurable benefit.
license: MIT
---

# Agent Orchestration Blueprint

Coordinate multiple contributors only when the work benefits from independent execution. Keep one accountable orchestrator responsible for scope, integration, verification, and the final result. Apply the same principles when contributors are humans, agents, scripts, or a mixture.

## Scope and related skills

This skill owns decomposition, ownership, dependency scheduling, overlap control, context and cost proportionality, integration, and final verification. It does not replace project management, implementation planning, or code review.

The optional project-scoped [Blueprint Agent Collection](https://github.com/happycloudwtf/blueprint-skills/tree/main/agents) provides portable OpenCode and Codex role configurations. Use those files to assign authority and skill routing; this skill remains the method for deciding whether to delegate, dividing work, scheduling dependencies, controlling overlap, and verifying integration. The collection is optional and does not change global client configuration.

- Use [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) when decomposition must define product scope, acceptance criteria, implementation slices, and release boundaries.
- Use [Project Roadmap Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-roadmap-blueprint/SKILL.md) for project-wide prioritization and durable task state; orchestration is for executing a bounded task.
- Use [Project Automation Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/project-automation-blueprint/SKILL.md) when a recurring coordination process should become a documented reusable command.
- Use [Testing & Quality Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/testing-quality-blueprint/SKILL.md) to select the verification strategy; orchestration ensures integrated work actually runs it.

Companions are optional. Do not spawn agents merely because the platform supports them.

## Workflow

### 1. Decide whether delegation pays off

Estimate the coordination overhead and compare it with the work that can truly proceed independently. Prefer a single contributor when the task is small, tightly coupled, exploratory, has a shared mutable artifact, or depends on frequent decisions. Delegate only if parallel elapsed time, independent expertise, or an isolated review is likely to outweigh setup, synchronization, token, and integration costs.

### 2. Decompose around outcomes and ownership

1. Preserve the user's overall goal, constraints, acceptance checks, and authorization boundary.
2. Split work into bounded deliverables with explicit inputs, expected output, done criteria, and evidence.
3. Give each mutable file or artifact one primary writer. Identify shared interfaces and integration points before work begins.
4. Separate independent research from file editing. Avoid two contributors editing the same files or making coupled design decisions in parallel.
5. Build a dependency graph. Run independent tasks concurrently; serialize tasks whose outputs, assumptions, or file changes depend on one another.
6. Limit contributor count to available independent work and review capacity. Keep orchestration and integration with one accountable owner.

Read [the task brief](assets/delegation-brief-template.md) when handing off a multi-part assignment.

### 3. Allocate context and control cost

Give each contributor only the relevant task statement, constraints, files, interfaces, and acceptance checks. Do not broadcast the full conversation or duplicate large documents when a precise excerpt or link suffices. Set a result format and expected size. Avoid asking multiple agents the same broad question unless independent comparison is the goal.

Track which work is active, blocked, complete, or awaiting review. If a dependency changes or assumptions diverge, pause affected tasks and update the brief before more work accumulates. Do not expand scope simply to keep agents busy.

### 4. Integrate results at boundaries

Review each contribution against its exact acceptance criteria and inspect changes, not only summaries. Resolve overlapping edits deliberately, verify interfaces and assumptions across deliverables, and reconcile conflicting recommendations. Treat unverified claims from agents as hypotheses until checked against repository sources, tests, or other suitable evidence.

Integrate in dependency order. Run the smallest relevant checks after each integration boundary, then run the required end-to-end or repository checks. The orchestrator retains responsibility for unresolved conflicts, omitted work, and final correctness.

### 5. Close the work cleanly

Confirm all assigned outcomes, dependencies, checks, and review comments are resolved or explicitly reported as open. Ensure no delegated change exceeds the user's authorization. Report the integrated result, contributor deliverables, checks and results, known gaps, and next action. Capture durable decisions in the project's existing task record rather than preserving transient coordination chatter.

## Error handling

- If no genuinely independent tasks exist, stop decomposition and complete the work sequentially.
- If ownership overlaps, assign one writer or split by stable interface before parallel execution continues.
- If a task is blocked by a missing decision, return that decision request; do not let multiple contributors guess independently.
- If contributor results conflict or lack evidence, keep the disagreement visible and verify the source of truth before merging.
- If token or review cost exceeds the expected benefit, reduce the contributor count or consolidate remaining work.


## Completion evidence

- Record ownership, dependency order, integration checks and unresolved disagreements.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.


## Optional deterministic helper

Before genuinely parallel work, run the ownership/dependency check on an explicitly scoped assignment manifest when Python is available. Resolve write/write and relevant read/write conflicts or serialize the tasks; passing the check does not enforce OS file permissions. See [`check_ownership.py` input, command and limits](scripts/README.md). Run only within the authorized scope; if the helper or input is unavailable, state the limitation and use the relevant manual checks.
