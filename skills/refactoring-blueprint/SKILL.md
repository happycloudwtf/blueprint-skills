---
name: refactoring-blueprint
description: Plan, execute, and verify behavior-preserving refactoring of code, modules, dependencies, schemas, or interfaces. Use when reducing duplication, clarifying responsibilities, improving names, extracting or moving code, replacing an implementation, paying down technical debt, or making a migration safer. Do not treat a behavior change or measured performance improvement as proven by refactoring alone; combine with the relevant feature or performance work. Preserve observable contracts and verify small steps.
license: MIT
---

# Refactoring Blueprint

Refactor internal structure to make software easier to understand and cheaper to change while preserving agreed observable behavior. A refactor is not a feature, bug fix, performance optimization, formatting sweep, or architectural rewrite merely because it touches structure.

## Scope and boundaries

Inspect repository instructions, public APIs, callers, tests, schemas, persistence, events, configuration, generated files, deployment, and documentation before editing. Identify the behavior and compatibility surface that must remain stable: outputs, errors, side effects, ordering, timing assumptions, permissions, retries, serialization, and operational signals.

Use [Codebase Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/codebase-blueprint/SKILL.md) for architecture and placement; [Feature Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/feature-blueprint/SKILL.md) when behavior or capability changes; [API Contract Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/api-contract-blueprint/SKILL.md) for public interfaces; and [Data Model Blueprint](https://github.com/happycloudwtf/blueprint-skills/blob/main/skills/data-model-blueprint/SKILL.md) for persistence or migrations. This skill owns the behavior-preserving transformation and its proof, not permission to change a contract. If a desired outcome is a feature, compatibility break, data migration, or measurable optimization, hand it to the relevant companion.

## Workflow

1. **Name the refactoring goal.** State the structural smell, affected boundary, invariant behavior, non-goals, and stop condition. Separate observed facts, assumptions, and open decisions. Refactor only within the requested scope.
2. **Map the dependency surface.** Find callers, imports, extension points, serialization, reflection/dynamic access, tests, fixtures, generated artifacts, runtime configuration, and docs. Treat unknown consumers as risk. Establish a focused baseline before changing code.
3. **Choose a seam and a sequence.** Prefer small, compiling, reviewable steps: characterize behavior where missing, introduce an abstraction or adapter, move one responsibility, migrate callers, remove the obsolete path. For large replacements, use coexistence and gradual switching only when the project can observe and recover it. Do not add an abstraction without a consumer or a removal plan.
4. **Transform without semantic drift.** Keep each step mechanically understandable. Preserve error categories, transaction boundaries, ordering, idempotency, authorization, logging/metrics meaning, and public names unless explicitly in scope. Avoid mixing formatting, dependency upgrades, unrelated cleanup, and behavior changes.
5. **Verify after each seam.** Run focused tests, type/build checks, contract tests, static checks, and representative manual checks. Compare outputs and side effects where possible. Test failure, retry, cancellation, concurrency, permission, and mixed-version paths when affected. Distinguish `pass`, `fail`, and `not run`.
6. **Remove and document.** Delete dead compatibility code only after all consumers have migrated and evidence supports removal. Update authoritative docs, maps, schemas, and runbooks when structure or contract ownership changed. Stop when the goal is met, risk rises, or further cleanup becomes a new task.

## Compatibility and migration

For public or durable boundaries, additive migration is safer than an atomic rename. Support old and new forms only for a named transition, instrument or search for remaining consumers, define the removal criterion, and do not claim completion while unknown consumers remain. Use branch-by-abstraction when multiple implementations must coexist: one stable seam, equivalent behavior checks, gradual migration, then deletion of the old implementation. Do not hide a semantic change behind a refactor label or feature flag.

A refactoring report should include:

```markdown
## Goal and invariants
## Scope and dependency evidence
## Transformation sequence
## Verification (step, environment, result, evidence)
## Compatibility, remaining risks, and removal condition
## Exact changed paths and next action
```

For review-only work, do not edit; report findings with location, preserved-behavior risk, and the smallest safe next step. See [manual scenarios](references/manual-scenarios.md).


## Completion evidence

- Record invariants, small transformations and behavioral comparison evidence.
- Report the relevant check as PASS only with observed evidence, FAIL when it disproves the expectation, BLOCKED with the missing prerequisite, or N/A with the reason. Unrun checks are not passes; hand off unresolved decisions to the responsible role or companion skill.
